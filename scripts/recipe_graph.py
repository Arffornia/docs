#!/usr/bin/env python3
"""Recipe graph and milestone completability (spec 017, initiative #28). Stdlib only.

  python3 scripts/recipe_graph.py compact <dump-dir> -o graph.json [--recipes overrides.jsonl] [--equivalents file.json]
  python3 scripts/recipe_graph.py check <graph.json> <model.json> [--json out.json] [--markdown out.md]

`compact` reads the output of `/arffornia dump recipes` (recipes.jsonl, items.jsonl, tags.json)
and keeps, per recipe, its input slots (item, fluid or chemical alternatives), its outputs and the
machine that runs it, plus the items that are blocks, the processing time of the recipes that
state one, and the codec JSON of every `minecraft:crafting` recipe (the body the milestone lock wraps). `check` replays a progression model (progression.py convert) on that graph: for every
milestone it checks that a player can make the items it asks to deliver with the milestones done
before it (ADR 0017: delivery is the only way to complete one), and reports what blocks it, plus
unlocks the player cannot make right after. The rules are in
docs/specs/017-progression-model/completability.md.
Exit code 1 when a milestone is unreachable.
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import sys
from collections.abc import Iterator
from dataclasses import dataclass, field, asdict

ITEM, FLUID, CHEMICAL = 0, 1, 2
# The Crafter Block is retired (owner decision 2026-12-09): an unlock whose recipe still needs it is an error.
CRAFTER = "arffornia:crafter_block"
CRAFTER_MACHINES = frozenset({None, "", "arffornia:crafter", CRAFTER})
CRAFTING = frozenset({"minecraft:crafting", "minecraft:crafting_2x2"})
EQUIVALENTS_FORMAT = "arffornia.staged-equivalents/1"
INVENTORY = "minecraft:crafting_2x2"
SELF_DELIVERY = "the milestone asks to deliver an item it unlocks itself"

# Recipe type -> the machine a player needs. None: no machine (hand, in-world, any tank).
# Types missing here fall back to a name match and are listed as "guessed" in the report.
MACHINES: dict[str, str | tuple[str, ...] | None] = {
    "minecraft:crafting": "minecraft:crafting_table", INVENTORY: None, "minecraft:smelting": "minecraft:furnace",
    "minecraft:blasting": "minecraft:blast_furnace", "minecraft:smoking": "minecraft:smoker",
    "minecraft:campfire_cooking": "minecraft:campfire", "minecraft:stonecutting": "minecraft:stonecutter",
    "minecraft:smithing": "minecraft:smithing_table",
    "mekanism:enriching": "mekanism:enrichment_chamber", "mekanism:crushing": "mekanism:crusher",
    "mekanism:injecting": "mekanism:chemical_injection_chamber", "mekanism:painting": "mekanism:painting_machine",
    "mekanism:sawing": "mekanism:precision_sawmill", "mekanism:pigment_extracting": "mekanism:pigment_extractor",
    "mekanism:combining": "mekanism:combiner", "mekanism:purifying": "mekanism:purification_chamber",
    "mekanism:compressing": "mekanism:osmium_compressor", "mekanism:metallurgic_infusing": "mekanism:metallurgic_infuser",
    "mekanism:oxidizing": "mekanism:chemical_oxidizer", "mekanism:dissolution": "mekanism:chemical_dissolution_chamber",
    "mekanism:chemical_infusing": "mekanism:chemical_infuser", "mekanism:separating": "mekanism:electrolytic_separator",
    "mekanism:reaction": "mekanism:pressurized_reaction_chamber", "mekanism:crystallizing": "mekanism:chemical_crystallizer",
    "mekanism:washing": "mekanism:chemical_washer", "mekanism:centrifuging": "mekanism:isotopic_centrifuge",
    "mekanism:activating": "mekanism:solar_neutron_activator", "mekanism:rotary": "mekanism:rotary_condensentrator",
    "mekanism:evaporating": "mekanism:thermal_evaporation_controller",
    "mekanism:nucleosynthesizing": "mekanism:antiprotonic_nucleosynthesizer", "mekanism:pigment_mixing": "mekanism:pigment_mixer",
    "mekanism:chemical_conversion": None,
    "create:cutting": "create:mechanical_saw", "create:milling": "create:millstone", "create:crushing": "create:crushing_wheel",
    "create:mixing": "create:mechanical_mixer", "create:pressing": "create:mechanical_press",
    "create:compacting": "create:mechanical_press", "create:deploying": "create:deployer", "create:filling": "create:spout",
    "create:emptying": "create:item_drain", "create:sandpaper_polishing": "create:sand_paper",
    "create:splashing": "create:encased_fan", "create:haunting": "create:encased_fan",
    "create:mechanical_crafting": "create:mechanical_crafter",
    # `compact` adds the machine of each step.
    "create:sequenced_assembly": None,
    "create:item_application": None,
    "ae2:inscriber": "ae2:inscriber", "ae2:charger": "ae2:charger", "ae2:transform": None,
    "ae2:entropy": "ae2:entropy_manipulator", "ae2:matter_cannon": "ae2:matter_cannon",
    "enderio:alloy_smelting": ("enderio:alloy_smelter", "enderio:primitive_alloy_smelter"), "enderio:sag_milling": "enderio:sag_mill",
    "enderio:slicing": "enderio:slice_and_splice", "enderio:soul_binding": "enderio:soul_binder",
    "enderio:painting": "enderio:painting_machine", "enderio:vat_fermenting": "enderio:vat",
    "enderio:enchanting": "enderio:enchanter", "enderio:tank": "enderio:fluid_tank",
    "farmersdelight:cooking": "farmersdelight:cooking_pot", "farmersdelight:cutting": "farmersdelight:cutting_board",
    "integrateddynamics:squeezer": "integrateddynamics:squeezer",
    "integrateddynamics:mechanical_squeezer": "integrateddynamics:mechanical_squeezer",
    "industrialforegoing:fluid_extractor": "industrialforegoing:fluid_extractor",
    "industrialforegoing:laser_drill_ore": "industrialforegoing:ore_laser_base",
    "industrialforegoing:laser_drill_fluid": "industrialforegoing:fluid_laser_base",
    "industrialforegoing:crusher": "industrialforegoing:material_stonework_factory",
    "mysticalagriculture:infusion": "mysticalagriculture:infusion_altar",
    "mysticalagriculture:awakening": "mysticalagriculture:awakening_altar",
    "pneumaticcraft:pressure_chamber": "pneumaticcraft:pressure_chamber_valve",
    "pneumaticcraft:thermo_plant": "pneumaticcraft:thermopneumatic_processing_plant",
    "pneumaticcraft:explosion_crafting": None,
    "powah:energizing": "powah:energizing_orb",
    "immersiveengineering:metal_press": "immersiveengineering:metal_press",
    "immersiveengineering:blast_furnace": "immersiveengineering:blast_furnace",
    "evilcraft:blood_infuser": "evilcraft:blood_infuser",
    "apothic_enchanting:infusion": "minecraft:enchanting_table",
    "ars_nouveau:crush": "ars_nouveau:glyph_crush", "ars_nouveau:glyph": "ars_nouveau:scribes_table",
    "ars_nouveau:enchanting_apparatus": "ars_nouveau:enchanting_apparatus",
    "framedblocks:frame": "framedblocks:framing_saw",
    "occultism:crushing": "occultism:golden_sacrificial_bowl", "occultism:miner": "occultism:dimensional_mineshaft",
    "occultism:ritual": "occultism:golden_sacrificial_bowl",
    "railcraft:crushing": "railcraft:crusher",
    "mob_grinding_utils:solidify": "mob_grinding_utils:xpsolidifier",
    "occultism:spirit_fire": None, "occultism:spirit_trade": "occultism:golden_sacrificial_bowl",
    "stellaris:rocket_station": "stellaris:rocket_station",
    "cataclysm:weapon_fusion": "cataclysm:mechanical_fusion_anvil",
    "statues:loot_recipe": None,
    # Types whose machine has another name than the type. Evidence: the class of each mod's jar that reads the type.
    "advanced_ae:reaction": "advanced_ae:reaction_chamber", "oritech:grinder": "oritech:fragment_forge_block",
    "oritech:particle_collision": "oritech:accelerator_controller", "railcraft:coking": "railcraft:coke_oven_bricks",
    "createaddition:charging": "createaddition:tesla_coil", "ars_elemental:armor_upgrade": "ars_nouveau:enchanting_apparatus",
    "create_dragons_plus:freezing": "create:encased_fan", "create_dragons_plus:ending": "create:encased_fan",
    "bigreactors:fluidizer": "bigreactors:fluidizercontroller", "extendedae:crystal_fixer": "extendedae:crystal_fixer",
    "stellaris:water_seperator": "stellaris:water_separator",
    # The xycraft multiblocks have no item of their own: each is built from machine bases.
    **{f"xycraft_machines:{t}": "xycraft_machines:machine_base" for t in (
        "refinery", "crusher", "blender", "cry_chamber", "ark_melter", "centrifuge", "squasher")},
}

# Spec 029: the machine catalogue maps an `arffornia:machine` recipe to its controller (docs#155).
CATALOGUE = pathlib.Path(__file__).resolve().parent.parent / "docs/specs/017-progression-model/machines.json"
CATALOGUE_FORMAT = "arffornia.machine-catalogue/1"
ARFFORNIA_MACHINE = "arffornia:machine"
SOURCES = CATALOGUE.with_name("world-sources.json")
ROUTES = CATALOGUE.with_name("recipe-routes.json")
# The members of the fluid and chemical tags the recipes use, copied from the jars: a dump holds item tags only.
FLUID_TAGS = CATALOGUE.with_name("fluid-tags.json")
ROUTES_FORMAT = "arffornia.recipe-routes/1"
SOURCES_FORMAT = "arffornia.world-sources/1"
NEUTRAL_NAMESPACES = frozenset({"minecraft", "arffornia", "c", "neoforge"})
DRIVE_PREFIX = "drive:"
DEFAULT_RPM = 32
# Drive pseudo-items (spec 029): a recipe with `drive` needs one. Per drive: its sources (any one of them) and the
# blocks it also needs (all of them).
DRIVE_SOURCES: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "firebox": (("arffornia:firebox",), ()),
    "fe": (("mekanismgenerators:heat_generator", "mekanismgenerators:solar_generator", "createaddition:alternator",
            "immersiveengineering:thermoelectric_generator", "immersiveengineering:dynamo",
            "powah:furnator_starter", "powah:solar_panel_starter", "oritech:basic_generator_block",
            "industrialforegoing:pitiful_generator", "ae2:vibration_chamber", "thermal:dynamo_stirling",
            "enderio:stirling_generator", "justdirethings:generatort1"),
           ("arffornia:energy_input_port",)),
    "rotation": (("create:water_wheel", "create:large_water_wheel", "create:windmill_bearing", "create:steam_engine",
                  "create:hand_crank"), ("arffornia:kinetic_input_port",)),
    "source": (("ars_nouveau:volcanic_sourcelink", "ars_nouveau:agronomic_sourcelink", "ars_nouveau:mycelial_sourcelink",
                "ars_nouveau:vitalic_sourcelink", "ars_nouveau:alchemical_sourcelink"), ("ars_nouveau:source_jar",)),
}
# RPM above the default comes from gearing, not from the source.
GEARING = ("create:cogwheel", "create:large_cogwheel")
DRIVE_MODS = {"rotation": ("create",), "source": ("ars_nouveau",)}
DRIVE_TYPE = "arffornia:drive"

# Items that exist in the world (mined, grown, dropped) even when a recipe also makes them.
WORLD_TAGS = (
    "c:ores", "c:raw_materials", "minecraft:logs", "minecraft:leaves", "minecraft:saplings", "minecraft:flowers",
    "c:crops", "c:seeds", "c:mushrooms", "c:stones", "c:cobblestones", "c:sands", "c:gravels", "c:obsidians",
    "c:netherracks", "c:end_stones", "c:eggs", "c:strings", "c:bones", "c:feathers", "c:gunpowders",
    "c:ender_pearls", "c:rods/blaze", "minecraft:wool",
)
# In these tags an item of a mod counts only with an entry in world-sources.json: some ores generate nowhere or on
# another planet, and some crops and seeds are only crafted.
PROVEN_TAGS = frozenset({"c:ores", "c:raw_materials", "c:crops", "c:seeds"})
WORLD_ITEMS = (
    "minecraft:diamond", "minecraft:emerald", "minecraft:lapis_lazuli", "minecraft:redstone", "minecraft:coal",
    "minecraft:quartz", "minecraft:amethyst_shard", "minecraft:glowstone_dust", "minecraft:flint",
    "minecraft:clay_ball", "minecraft:leather", "minecraft:honeycomb", "minecraft:ink_sac", "minecraft:ghast_tear",
    "minecraft:slime_ball", "minecraft:nether_wart", "minecraft:prismarine_shard", "minecraft:prismarine_crystals",
    "minecraft:dirt", "minecraft:clay", "minecraft:ice", "minecraft:snowball", "minecraft:sugar_cane",
    "minecraft:bamboo", "minecraft:kelp", "minecraft:cactus", "minecraft:vine", "minecraft:ancient_debris",
    "minecraft:copper_ingot", "minecraft:iron_nugget", "minecraft:gold_nugget", "minecraft:rotten_flesh",
    "minecraft:spider_eye", "minecraft:magma_cream", "minecraft:shulker_shell", "minecraft:nether_star",
    "minecraft:dragon_breath", "minecraft:echo_shard", "minecraft:water_bucket", "minecraft:lava_bucket",
    "minecraft:milk_bucket", "minecraft:powder_snow_bucket",
    # ae2 19.2.10: MeteoritePlacer puts budding quartz in meteorites, which grows the clusters.
    "ae2:quartz_cluster", "ae2:sky_stone_block", "ae2:silicon_press", "ae2:logic_processor_press", "ae2:calculation_processor_press",
    "ae2:engineering_processor_press", "mysticalagriculture:prosperity_shard", "mysticalagriculture:inferium_essence",
    "enderio:grains_of_infinity",
    # ars_nouveau 5.8.3: worldgen patch_berry.json, and the shards Starbuncle.class gives when a wild one is tamed.
    "ars_nouveau:sourceberry_bush", "ars_nouveau:starbuncle_shards",
)
# Sources that are not recipes: a block mined for its drop, a machine fed with anything (`#` names a tag).
EXTRA_SOURCES = (
    (("justdirethings:raw_celestigem_ore",), "justdirethings:celestigem"),
    (("justdirethings:raw_blazegold_ore",), "justdirethings:raw_blazegold"),
    (("justdirethings:raw_ferricore_ore",), "justdirethings:raw_ferricore"),
    (("justdirethings:raw_eclipsealloy_ore",), "justdirethings:raw_eclipsealloy"),
    (("justdirethings:raw_coal_t1_ore",), "justdirethings:coal_t1"),
    (("justdirethings:raw_coal_t2_ore",), "justdirethings:coal_t2"),
    (("justdirethings:raw_coal_t3_ore",), "justdirethings:coal_t3"),
    (("justdirethings:raw_coal_t4_ore",), "justdirethings:coal_t4"),
    (("justdirethings:time_crystal_budding_block",), "justdirethings:time_crystal"),
    (("ae2:condenser",), "ae2:matter_ball"),
    # ae2 19.2.10 CondenserBlockEntity.getStorage: 8 per byte, and a singularity costs 256,000, so the 64k component.
    (("ae2:condenser", "ae2:cell_component_64k"), "ae2:singularity"),
    # ae2 19.2.10 loot_table/blocks/quartz_cluster.json.
    (("ae2:quartz_cluster",), "ae2:certus_quartz_crystal"),
    # ExtremeReactors2 2.4.22, erguide reactor/reactants: a running reactor ejects its waste as cyanite ingots.
    # ReactorGameData takes c:ingots/uranium as fuel; Almost Unified leaves no yellorium ingot in the pack.
    (("bigreactors:basic_reactorcasing", "bigreactors:basic_reactorcontroller", "bigreactors:basic_reactorfuelrod",
      "bigreactors:basic_reactorcontrolrod", "bigreactors:basic_reactorsolidaccessport",
      "bigreactors:basic_reactorpowertapfe_passive", "#c:ingots/uranium"), "bigreactors:cyanite_ingot"),
    # Recipes the dump holds without their inputs or output, and conversions no recipe type covers.
    (("advanced_ae:reaction_chamber", "advanced_ae:quantum_infused_dust"), "advanced_ae:quantum_infusion_source"),
    (("occultism:book_of_binding_afrit", "occultism:dictionary_of_spirits"), "occultism:book_of_binding_bound_afrit"),
    (("cb_microblock:stone_saw", "minecraft:stone"), "cb_microblock:microblock"),
    (("powah:aerial_pearl",), "powah:player_aerial_pearl"),
    (("industrialforegoing:latex_processing_unit", "industrialforegoing:latex"), "industrialforegoing:dryrubber"),
    (("industrialforegoing:mob_slaughter_factory",), "industrialforegoing:pink_slime"),
    (("mekanismgenerators:fission_reactor_casing", "mekanismgenerators:fission_reactor_port",
      "mekanismgenerators:fission_fuel_assembly", "mekanismgenerators:control_rod_assembly", "mekanism:fissile_fuel"),
     "mekanism:nuclear_waste"),
    (("industrialforegoing:mob_slaughter_factory",), "industrialforegoing:meat"),
    (("pneumaticcraft:amadron_tablet", "minecraft:emerald"), "pneumaticcraft:pcb_blueprint"),
    (("mob_grinding_utils:absorption_hopper", "mob_grinding_utils:tank", "minecraft:bucket"), "mob_grinding_utils:fluid_xp_bucket"),
    (("immersiveengineering:coke_oven", "minecraft:coal"), "immersiveengineering:creosote"),
    (("railcraft:coke_oven_bricks", "minecraft:coal", "minecraft:bucket"), "railcraft:creosote_bucket"),
    (("integrateddynamics:menril_leaves",), "integrateddynamics:menril_berries"),
    (("minecraft:glass_bottle",), "minecraft:honey_bottle"),
    (("ars_nouveau:magebloom_crop",), "ars_nouveau:magebloom"),
    # ars_nouveau 5.8.3: RitualWildenSummoning calls the Chimera with these three items, WildenChimera drops the tribute.
    (("ars_nouveau:ritual_brazier", "ars_nouveau:ritual_wilden_summon", "ars_nouveau:wilden_horn", "ars_nouveau:wilden_wing",
      "ars_nouveau:wilden_spike"), "ars_nouveau:wilden_tribute"),
    # occultism 1.180.0: IesniumOreNaturalBlock is tier TWO and gives netherrack to any other tool.
    (("occultism:infused_pickaxe",), "occultism:iesnium_ore"),
    (("occultism:iesnium_ore",), "occultism:raw_iesnium"),
    # farmingforblockheads 21.1.8 market_presets/seeds.json: one emerald.
    (("farmingforblockheads:market", "minecraft:emerald"), "ars_nouveau:magebloom_crop"),
    # ExtendedAE 2.2.12 guide entro_budding.md: the seed turns a fluix block into the budding block.
    (("extendedae:entro_seed", "ae2:fluix_block"), "extendedae:entro_shard"),
    # industrialforegoing 3.6.33 SewageComposterTile.onFinish, fed by SewerTile.
    (("industrialforegoing:sewer", "industrialforegoing:sewage_composter"), "industrialforegoing:fertilizer"),
    # stellaris 1.3.13 PumpjackBlockEntity takes oil from the ground of its chunk.
    (("stellaris:pumpjack",), "stellaris:oil"),
    # stellaris 1.3.13 biome_modifier/add_moon_ores.json: only on the Moon, which has no oxygen.
    (("stellaris:rocket", "stellaris:rocket_launch_pad", "stellaris:fuel", "stellaris:space_suit_helmet",
      "stellaris:space_suit_chestplate", "stellaris:space_suit_leggings", "stellaris:space_suit_boots"), "stellaris:moon_desh_ore"),
    (("stellaris:moon_desh_ore",), "stellaris:raw_desh_ingot"),
    (("pneumaticcraft:empty_pcb", "pneumaticcraft:uv_light_box", "pneumaticcraft:etching_acid_bucket"),
     "pneumaticcraft:unassembled_pcb"),
)
# Immersive Engineering 12.4.2 multiblocks: the item has no recipe, a player builds the blocks of
# data/immersiveengineering/structure/multiblocks/*.nbt and hits them with the hammer.
_ENGINEERING = ("rs_engineering", "steel_scaffolding_standard")
IE_MULTIBLOCKS = {
    "alloy_smelter": ("alloybrick",), "blast_furnace": ("blastbrick",), "coke_oven": ("cokebrick",),
    "arc_furnace": (*_ENGINEERING, "blastbrick_reinforced", "heavy_engineering", "light_engineering", "sheetmetal_steel",
                    "slab_sheetmetal_steel", "storage_steel"),
    "bottling_machine": (*_ENGINEERING, "conveyor_basic", "fluid_pump", "light_engineering", "sheetmetal_iron"),
    "crusher": (*_ENGINEERING, "light_engineering", "steel_fence"),
    "fermenter": (*_ENGINEERING, "fluid_pipe", "light_engineering", "sheetmetal_iron"),
    "metal_press": (*_ENGINEERING, "conveyor_basic", "heavy_engineering"),
    "mixer": (*_ENGINEERING, "fluid_pipe", "light_engineering", "sheetmetal_iron", "steel_fence"),
    "refinery": (*_ENGINEERING, "fluid_pipe", "heavy_engineering", "light_engineering", "sheetmetal_iron"),
    "sawmill": (*_ENGINEERING, "conveyor_basic", "heavy_engineering", "light_engineering", "sheetmetal_iron"),
    "squeezer": (*_ENGINEERING, "fluid_pipe", "light_engineering", "steel_fence", "wooden_barrel"),
}
EXTRA_SOURCES += tuple((tuple(f"immersiveengineering:{x}" for x in ("hammer", *blocks)), f"immersiveengineering:{machine}")
                       for machine, blocks in IE_MULTIBLOCKS.items())
# Recipe JSON keys that hold a processing time in ticks, by mod: Create, vanilla, Oritech, IE, ID, XyCraft...
DURATION_KEYS = ("processing_time", "processingTime", "cookingtime", "cooking_time", "time", "duration", "ticks")
WORLD_FLUIDS = ("minecraft:water", "minecraft:lava")
# Items the pack retired (kubejs/startup_scripts/01_globals.js): stripped of their tags, their recipes give a twin.
HIDDEN_TAG = "c:hidden_from_recipe_viewers"
# Blocks a machine does not run without, any one of them. Powah 6.2.4: only EnergizingRodTile fills the orb.
COMPANIONS = {"powah:energizing": tuple(f"powah:energizing_rod_{tier}" for tier in (
    "starter", "basic", "hardened", "blazing", "niotic", "spirited", "nitro"))}
# Recipe types whose top-level `fluid` is what they make; everywhere else it is an input.
FLUID_RESULT_TYPES = frozenset({"immersiveengineering:squeezer", "immersiveengineering:fermenter",
                                "irons_spellbooks:alchemist_cauldron_fill"})
# Mekanism 10.7.14 states a `per_tick_usage` chemical for one tick: 200 ticks an operation without upgrade
# (TileEntityAdvancedElectricMachine), 100 in the dissolution chamber (TileEntityChemicalDissolutionChamber).
TICKS_OF_CHEMICAL = {"mekanism:dissolution": 100}
# What a Create recipe burns, by `heat_requirement`.
BLAZE_FUEL = {"superheated": "create:blaze_cake"}
NEVER_WORLD = re.compile(r"creative|spawn_egg|command_block|barrier|structure_block|structure_void|jigsaw"
                         r"|debug_stick|knowledge_book|^minecraft:light$|^drive:|^enderio:vat$")


def read_overrides(path: pathlib.Path | None) -> dict[str, dict]:
    """Recipe lines in the dump's format, by id: each replaces the dump's recipe of its id or is added."""
    if path is None:
        return {}
    return {r["id"]: r for r in (json.loads(line) for line in path.open(encoding="utf-8") if line.strip())}


def mod_recipes(dump: pathlib.Path, pack: dict[str, list[str]]) -> Iterator[dict]:
    """The recipes the mods ship, without the website recipe pack the dump's server had loaded: the model is checked
    against the pack it will generate, not against the last one. `pack` collects the ids the pack wrote and banned.

    - A lock the pack wrote (`from_pack` with `staged_gate`) reads as its inner recipe: the website wrapped the body
      of an earlier dump, as the game loads it. Its gate is the pack's, so it is dropped; the mod's own lock under it,
      if any, comes back from `pack_original`. When the inner recipe is of another type than that original, it is a
      staged equivalent (a crafting recipe over a machine one), and the original stands in.
    - Any other row the pack wrote gives way to `pack_original`, or to nothing when the pack added it (the model's own
      unlock recipes stand for those).
    - A recipe the pack banned (`banned.jsonl`) comes back from `pack_original`; the model's `recipes_to_ban` bans it
      again. `pack_original` is the file the pack replaced as its mod ships it, before load-time rewrites (Almost
      Unified), so a banned recipe may read with its mod's own tags.
    A dump from before Arffornia_Mods#231 has none of these fields and reads as is."""
    with (dump / "recipes.jsonl").open(encoding="utf-8") as lines:
        for line in lines:
            if line.strip():
                r = json.loads(line)
                if r.get("from_pack"):
                    pack["written"].append(r["id"])
                    original = r.get("pack_original")
                    if r.get("staged_gate") and (original is None or original.get("type") == r.get("type")):
                        r = {k: v for k, v in r.items() if k not in ("from_pack", "staged_gate")}
                        if original and original.get("staged_gate"):
                            r["staged_gate"] = original["staged_gate"]
                    elif original is None:
                        continue
                    else:
                        r = original
                yield r
    banned = dump / "banned.jsonl"
    if banned.exists():
        with banned.open(encoding="utf-8") as lines:
            for line in lines:
                if line.strip():
                    r = json.loads(line)
                    pack["banned"].append(r["id"])
                    if r.get("pack_original"):
                        yield r["pack_original"]


def read_recipes(dump: pathlib.Path, overrides: dict[str, dict], replaced: list[str],
                 shadowed: dict[str, dict] | None = None, pack: dict[str, list[str]] | None = None) -> Iterator[dict]:
    """`shadowed` collects the dump's lines that an override replaced, by id. A recipe the mod ships inside its own
    `arffornia:staged` lock (a stage 1 keystone, spec 028) reads as its inner recipe, its gate in `staged_gate`:
    that is the body the generator wraps again with the milestone's gate, and a lock inside a lock does not load."""
    extra = dict(overrides)
    for r in mod_recipes(dump, pack if pack is not None else {"written": [], "banned": []}):
        # A mod that registers its recipe type without a name (Advanced AE) dumps as "null".
        if r["type"] == "null":
            r = {**r, "type": r["serializer"]}
        inner = (r.get("json") or {}).get("recipe")
        if r["serializer"] == "arffornia:staged" and isinstance(inner, dict):
            r = {**r, "serializer": inner.get("type", r["serializer"]), "json": inner, "staged_gate": r["json"].get("gate")}
        if r["id"] in extra:
            replaced.append(r["id"])
            if shadowed is not None:
                shadowed[r["id"]] = r.get("pack_original") or r
        yield extra.pop(r["id"], r)
    yield from extra.values()


def read_equivalents(path: pathlib.Path | None, tags: dict) -> dict[str, dict]:
    """Curated crafting-table recipes written at an original's id, so the milestone lock can wrap an item whose
    original is not a crafting recipe. Returned as dump lines, by id."""
    if path is None:
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("format") != EQUIVALENTS_FORMAT:
        raise ValueError(f"{path}: format must be {EQUIVALENTS_FORMAT}")

    def members(ingredient) -> list[str]:
        options = ingredient if isinstance(ingredient, list) else [ingredient]
        return [x for o in options for x in (tags.get(o["tag"], []) if "tag" in o else [o["item"]])]

    rows = {}
    for id_, entry in raw["recipes"].items():
        inner = entry["recipe"]
        if inner.get("type") == "minecraft:crafting_shaped":
            ingredients = [members(inner["key"][c]) for line in inner["pattern"] for c in line if c != " "]
        elif inner.get("type") == "minecraft:crafting_shapeless":
            ingredients = [members(i) for i in inner["ingredients"]]
        else:
            raise ValueError(f"{path}: {id_}: the inner recipe must be minecraft:crafting_shaped or _shapeless")
        rows[id_] = {"id": id_, "type": "minecraft:crafting", "serializer": inner["type"], "ingredients": ingredients,
                     "result": {"item": inner["result"]["id"], "count": inner["result"].get("count", 1)}, "json": inner}
    return rows


def load_catalogue(path: pathlib.Path | None = CATALOGUE) -> dict:
    if path is None:
        return {"machines": {}, "decided_inputs": []}
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("format") != CATALOGUE_FORMAT:
        raise ValueError(f"{path}: format must be {CATALOGUE_FORMAT}")
    return raw


def load_entries(path: pathlib.Path, format_: str, key: str) -> dict:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("format") != format_:
        raise ValueError(f"{path}: format must be {format_}")
    return raw[key]


def assembly_steps(j: dict) -> list[dict]:
    """The steps of a Create sequenced assembly, [] for any other recipe."""
    return j.get("sequence") or [] if j.get("type") == "create:sequenced_assembly" else []


def grid_inputs(j: dict) -> int:
    """How many inputs a crafting recipe asks. The dump lists an empty cell and an ingredient nothing matches the same
    way; a recipe with one of the latter never runs."""
    if isinstance(j.get("pattern"), list):
        return sum(1 for line in j["pattern"] for c in line if c != " ")
    return len(j["ingredients"]) if isinstance(j.get("ingredients"), list) else 0


def step_machines(j: dict) -> list[str]:
    types = {s["type"] for s in assembly_steps(j)}
    if types - MACHINES.keys():
        raise ValueError(f"assembly steps with no entry in MACHINES: {', '.join(sorted(types - MACHINES.keys()))}")
    return sorted({MACHINES[t] for t in types} - {None})


def makes_its_fluid(j: dict) -> bool:
    return j.get("type") in FLUID_RESULT_TYPES or (j.get("type") == "enderio:tank" and j.get("mode") == "empty")


def drive_id(drive: dict | None) -> str | None:
    """`drive:<type>`, or `drive:rotation@<rpm>` when a rotation recipe asks more than the default RPM."""
    if not isinstance(drive, dict) or not drive.get("type"):
        return None
    rpm = drive.get("min_rpm", DEFAULT_RPM) if drive["type"] == "rotation" else DEFAULT_RPM
    return f"{DRIVE_PREFIX}{drive['type']}" + (f"@{rpm}" if rpm > DEFAULT_RPM else "")


def drive_type(drive: str | None) -> str | None:
    return drive[len(DRIVE_PREFIX):].split("@")[0] if drive else None


def _ingredient_key(entry: dict) -> str | None:
    ing = entry.get("ingredient", entry)
    if isinstance(ing, list):
        ing = ing[0] if ing else {}
    if ing.get("type") == "neoforge:difference":
        ing = ing.get("base") or {}
    if isinstance(ing.get("tag"), str):
        return "#" + ing["tag"].lstrip("#")
    return ing.get("item") or ing.get("id")


def route_entry(j: dict) -> dict:
    """The spec 029 fields of an `arffornia:machine` recipe in the canonical snapshot forms. A recipe without `route`
    is a base recipe."""
    route = j.get("route") if isinstance(j.get("route"), dict) else {}
    inputs = []
    for e in j.get("ingredients") or []:
        if isinstance(e, dict):
            inputs.append({"item": _ingredient_key(e), "count": e.get("count", 1), **({"role": e["role"]} if e.get("role") else {})})
    for e in j.get("fluid_ingredients") or []:
        if isinstance(e, dict):
            key = "#" + e["tag"].lstrip("#") if isinstance(e.get("tag"), str) else e.get("fluid")
            inputs.append({"fluid": key, "amount": e.get("amount", 1000), **({"role": e["role"]} if e.get("role") else {})})
    results = [{"item": r.get("id") or r.get("item"), "count": r.get("count", 1),
                **({"chance": r["chance"]} if isinstance(r.get("chance"), (int, float)) else {})}
               for r in j.get("results") or [] if isinstance(r, dict)]
    results += [{"fluid": r.get("fluid") or r.get("id"), "amount": r.get("amount", 1000),
                 **({"chance": r["chance"]} if isinstance(r.get("chance"), (int, float)) else {})}
                for r in j.get("fluid_results") or [] if isinstance(r, dict)]
    return {"machine": j.get("machine"), "kind": route.get("kind", "base"), "base": route.get("base"),
            "gain": route.get("gain"), "why": route.get("why"), "drive": drive_id(j.get("drive")),
            "process": j.get("process"), "stage": j.get("stage"), "time": j.get("time", 200),
            "energy": j.get("energy", 0), "inputs": inputs, "results": results}


def input_mods(key: str, tags: dict, fluid_names: dict[str, set[str]]) -> list[str]:
    """Non-neutral mods an input comes from. A tag with a vanilla or Arffornia member is neutral; a fluid tag reads
    the namespaces of the fluids of its name."""
    if key is None:
        return []
    if key.startswith(DRIVE_PREFIX):
        return list(DRIVE_MODS.get(drive_type(key), ()))
    if key.startswith("#"):
        members = tags.get(key[1:])
        namespaces = ({m.split(":")[0] for m in members} if members
                      else fluid_names.get(key.rsplit("/", 1)[-1].split(":")[-1], set()))
        if not namespaces or namespaces & NEUTRAL_NAMESPACES:
            return []
        return sorted(namespaces)
    ns = key.split(":")[0]
    return [] if ns in NEUTRAL_NAMESPACES else [ns]


def compact(dump: pathlib.Path, overrides: pathlib.Path | None = None, equivalents: pathlib.Path | None = None,
            catalogue: dict | None = None, shipped_routes: dict[str, dict] | None = None) -> dict:
    """`staged_gates` are kept only from a dump that says what the website pack changed (`pack` in summary.json,
    Arffornia_Mods#231): in an older dump taken with the pack loaded, the website's locks cannot be told from the
    mod's own."""
    summary = dump / "summary.json"
    try:
        tells_pack = summary.exists() and "pack" in json.loads(summary.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, TypeError) as e:
        raise SystemExit(f"{summary}: not a dump summary ({e})")
    catalogue = load_catalogue() if catalogue is None else catalogue
    machine_catalogue = catalogue.get("machines", {})
    replacements = read_overrides(overrides)
    replaced: list[str] = []
    tags = json.loads((dump / "tags.json").read_text(encoding="utf-8"))
    staged = read_equivalents(equivalents, tags)
    both = sorted(set(staged) & set(replacements))
    if both:
        raise ValueError(f"recipes both overridden and given a staged equivalent: {', '.join(both)}")
    replacements.update(staged)
    items = [json.loads(line) for line in (dump / "items.jsonl").open(encoding="utf-8")]
    item_ids = {i["id"] for i in items if i["id"] != "minecraft:air"}
    entries: list[list] = []
    index: dict[tuple[int, str], int] = {}

    def add(id_: str, kind: int) -> int:
        if (kind, id_) not in index:
            index[(kind, id_)] = len(entries)
            entries.append([id_, kind])
        return index[(kind, id_)]

    for i in items:
        if i["id"] != "minecraft:air":
            add(i["id"], ITEM)

    alts_tab: list[list[int]] = []
    alts_idx: dict[tuple, int] = {}

    def alts(lst):
        key = tuple(dict.fromkeys(lst))
        if not key:
            return None
        if key not in alts_idx:
            alts_idx[key] = len(alts_tab)
            alts_tab.append(list(key))
        return alts_idx[key]

    def known(lst):
        return [index[(ITEM, x)] for x in lst if isinstance(x, str) and (ITEM, x) in index]

    def itemset(d):
        if isinstance(d.get("tag"), str):
            return known(tags.get(d["tag"].lstrip("#"), []))
        if isinstance(d.get("item"), str):
            return [add(d["item"], ITEM)] if d["item"] in item_ids else []
        if isinstance(d.get("id"), str) and d["id"] in item_ids:
            return [add(d["id"], ITEM)]
        if isinstance(d.get("items"), (list, str)):
            return known(d["items"] if isinstance(d["items"], list) else [d["items"]])
        if isinstance(d.get("Name"), str) and d["Name"] in item_ids:
            return [add(d["Name"], ITEM)]
        return []

    def stack(d):
        if d.get("type") == "neoforge:difference" and isinstance(d.get("base"), dict):
            return stack(d["base"])
        if isinstance(d.get("fluid_tag"), str):
            return (FLUID, [add("#" + d["fluid_tag"].lstrip("#"), FLUID)], d.get("amount", 1000), None)
        if isinstance(d.get("tag"), str) and "amount" in d and not tags.get(d["tag"].lstrip("#")):
            return (FLUID, [add("#" + d["tag"].lstrip("#"), FLUID)], d["amount"], None)
        if isinstance(d.get("children"), list):
            return (ITEM, [x for c in d["children"] if isinstance(c, dict) for x in (stack(c) or (0, []))[1]], 1, None)
        if isinstance(d.get("tag"), dict):
            return stack(d["tag"])
        if isinstance(d.get("item"), dict):
            s = stack(d["item"])
            return s and (s[0], s[1], d.get("count", s[2]), d.get("chance", s[3]))
        if isinstance(d.get("ingredient"), (dict, list)):
            inner = d["ingredient"]
            if "amount" in d and isinstance(inner, dict) and isinstance(inner.get("tag"), str):
                return stack({**inner, "amount": d["amount"]})
            s = slot(inner)
            return s and (s[0], s[1], d.get("count", s[2]), d.get("chance", s[3]))
        if isinstance(d.get("output"), dict) and "chance" in d:
            s = stack(d["output"])
            return s and (s[0], s[1], s[2], d["chance"])
        chance = d.get("chance") if isinstance(d.get("chance"), (int, float)) else None
        for key, kind in (("fluid", FLUID), ("chemical", CHEMICAL), ("gas", CHEMICAL), ("infuse_type", CHEMICAL),
                          ("pigment", CHEMICAL), ("slurry", CHEMICAL)):
            value = d.get(key)
            if isinstance(value, str):
                if value == "minecraft:empty" or not d.get("amount", 1):
                    return None
                return (kind, [add(value, kind)], d.get("amount", 1000), chance)
        if d.get("type") == "fluid_stack" or ("amount" in d and "count" not in d and isinstance(d.get("id"), str)):
            if isinstance(d.get("id"), str):
                return (FLUID, [add(d["id"], FLUID)], d.get("amount", 1000), chance)
        ids = itemset(d)
        if ids or "tag" in d or "item" in d or "id" in d or "items" in d:
            count = d.get("count", d.get("amount", 1))
            return (ITEM, ids, count if isinstance(count, int) else 1, chance)
        return None

    def slot(x):
        if isinstance(x, dict):
            return stack(x)
        if isinstance(x, list) and x and all(isinstance(e, dict) for e in x):
            parts = [p for p in (stack(e) for e in x) if p]
            return parts and (parts[0][0], [i for p in parts for i in p[1]], parts[0][2], parts[0][3])
        return None

    out_key = re.compile(r"result|output|secondar|product|byproduct", re.I)
    in_key = re.compile(r"input|ingredient|source|additive|catalyst|reagent|base|addition|template|key|fuel|tool"
                        r"|enhancer|evaporant|solute|pedestal|activation_item|item_to_use|mold|soil|^container$", re.I)
    skip_key = re.compile(r"^(type|sequence|ritual_dummy|target|category|conditions|neoforge:conditions|components|entity.*|pattern"
                          r"|route|drive|subtracted)$")

    def walk(node, role, out, depth=0):
        if depth > 6:
            return
        if isinstance(node, dict):
            if role and isinstance(node.get("item"), dict) and isinstance(node.get("fluid"), dict):
                # PneumaticCraft `inputs`: two ingredients, not one.
                walk(node["item"], role, out, depth + 1)
                walk(node["fluid"], role, out, depth + 1)
                return
            if (role and any(k in node for k in ("item", "tag", "fluid", "fluid_tag", "chemical", "gas", "children", "ingredient",
                                                 "infuse_type", "pigment", "slurry", "Name", "items"))) or (role == "out" and "id" in node) \
                    or (role == "in" and isinstance(node.get("id"), str) and ("amount" in node or node["id"] in item_ids)):
                s = stack(node)
                if s and (s[1] or role == "in"):
                    out[role].append(s)
                return
            for k, v in node.items():
                if skip_key.match(k):
                    continue
                if k == "secondary_output" and isinstance(v, dict) and "secondary_chance" in node:
                    v = {**v, "chance": node["secondary_chance"]}
                if k in ("catalyst", "mold", "enhancer") and isinstance(v, str) and v in item_ids:
                    # A mold stays in the press: needed, never used up.
                    out["in"].append((ITEM, [add(v, ITEM)], 0 if k == "mold" else 1, None))
                    continue
                if depth == 0 and k == "fluid" and isinstance(v, (dict, str)):
                    fluid = v if isinstance(v, dict) else {"fluid": v}
                    if isinstance(fluid.get("tag"), str):
                        fluid = {"fluid_tag": fluid["tag"], "amount": fluid.get("amount", 1000)}
                    elif isinstance(fluid.get("id"), str):
                        fluid = {"fluid": fluid["id"], "amount": fluid.get("amount", 1000)}
                    walk(fluid, "out" if makes_its_fluid(node) else "in", out, depth + 1)
                    continue
                walk(v, "out" if out_key.search(k) else ("in" if in_key.search(k) else role), out, depth + 1)
        elif isinstance(node, list) and role:
            for e in node:
                if isinstance(e, list):
                    s = slot(e)
                    if s:
                        out[role].append(s)
                else:
                    walk(e, role, out, depth + 1)

    def enc(s):
        a = alts(s[1])
        if a is None:
            return None
        r = [a, s[2] if isinstance(s[2], int) else 1, s[0]]
        if isinstance(s[3], (int, float)) and s[3] < 1:
            r.append(round(s[3], 3))
        return r

    skip_type = re.compile(r"almostunified:client_recipe_tracker|crafting_special|crafting_decorated_pot|crafting_shulkerbox|crafting_transmute")
    grid = {"minecraft:crafting_shaped", "minecraft:crafting_shapeless"}
    types: list[str] = []
    type_idx: dict[str, int] = {}
    recipes, skipped = [], []
    durations: dict[str, int] = {}
    chemical_ticks: dict[str, int] = {}
    crafting_json: dict[str, dict] = {}
    staged_gates: dict[str, str] = {}
    shadowed: dict[str, dict] = {}
    pack: dict[str, list[str]] = {"written": [], "banned": []}
    machine_types: set[str] = set()
    routes: dict[str, dict] = {}

    def encode(r: dict) -> list | None:
        j = r.get("json") or {}
        if r["serializer"] in grid or (r["type"].startswith("minecraft:") and r["ingredients"]) or not j:
            ins = [(ITEM, known(s), 1, None) for s in r["ingredients"]]
            outs = []
            if sum(1 for s in ins if s[1]) < grid_inputs(j):
                return None
        else:
            o = {"in": [], "out": []}
            walk(j, None, o)
            ins, outs = o["in"], o["out"]
            if any(not s[1] for s in ins):
                return None
            if not [s for s in ins if s[1]] and r["ingredients"]:
                ins = [(ITEM, known(s), 1, None) for s in r["ingredients"]]
        if not outs and r.get("result"):
            res_id = r["result"].get("item") or r["result"].get("id")
            outs = [(ITEM, [add(res_id, ITEM)] if res_id in item_ids else [], r["result"].get("count", 1), None)]
        goo_tier = j.get("tierRequirement")
        if r["type"].startswith("justdirethings:goospread") and f"justdirethings:gooblock_tier{goo_tier}" in item_ids:
            ins.append((ITEM, [add(f"justdirethings:gooblock_tier{goo_tier}", ITEM)], 1, None))
        ins += [(ITEM, [add(x, ITEM)], 1, None) for x in step_machines(j) if x in item_ids]
        half_made = (j.get("transitional_item") or {}).get("id")
        steps = [slot(i) for step in assembly_steps(j) for i in step.get("ingredients") or []]
        if any(not s or not s[1] for s in steps):
            return None
        loops = j.get("loops", 1)
        ins += [(s[0], s[1], s[2] * loops, s[3]) for s in steps if half_made not in {entries[x][0] for x in s[1]}]
        if r["type"] == "theurgy:reformation":
            # ReformationRecipe.matches: the target pedestal already holds the sulfur the recipe makes more of.
            target = slot(j["target"])
            if not target or not target[1]:
                return None
            ins.append((*target[:2], 0, None))
        companions = known(COMPANIONS.get(r["type"], ()))
        if companions:
            ins += [(ITEM, companions, 0, None)]
        fuel = BLAZE_FUEL.get(j.get("heat_requirement"))
        if fuel in item_ids:
            ins += [(ITEM, [add(fuel, ITEM)], 1, None)]
        machine_recipe = r["serializer"] == ARFFORNIA_MACHINE and isinstance(j.get("machine"), str)
        drive = drive_id(j.get("drive")) if machine_recipe else None
        if drive:
            ins = [*ins, (ITEM, [add(drive, ITEM)], 1, None)]
        in_e = [e for e in (enc(s) for s in ins) if e]
        out_e = [e for e in (enc(s) for s in outs) if e]
        if not out_e or not in_e:
            return None
        rtype = j["machine"] if machine_recipe else INVENTORY if _fits_inventory(r) else r["type"]
        if machine_recipe:
            machine_types.add(rtype)
        if rtype not in type_idx:
            type_idx[rtype] = len(types)
            types.append(rtype)
        return [type_idx[rtype], in_e, out_e, r["id"]]

    for r in read_recipes(dump, replacements, replaced, shadowed, pack):
        if skip_type.search(r["serializer"]) or skip_type.search(r["type"]):
            skipped.append(r["id"])
            continue
        row = encode(r)
        if row is None:
            skipped.append(r["id"])
            continue
        recipes.append(row)
        j = r.get("json") or {}
        if r["id"] in (shipped_routes or {}) and "route" not in j:
            j = {**j, "route": shipped_routes[r["id"]]}
        if r["serializer"] == ARFFORNIA_MACHINE and isinstance(j.get("machine"), str):
            routes[r["id"]] = route_entry(j)
        elif isinstance(j.get("route"), dict):
            # A route on a recipe no Arffornia machine runs: `alt_handcraft` when it is an alternative.
            routes[r["id"]] = {**route_entry(j), "machine": None, "type": r["type"]}
        if tells_pack and r.get("staged_gate"):
            staged_gates[r["id"]] = r["staged_gate"]
        if r["type"] == "minecraft:crafting" and j:
            crafting_json[r["id"]] = j
        ticks = next((j[k] for k in DURATION_KEYS if isinstance(j.get(k), int) and j[k] > 0), None)
        if ticks:
            durations[r["id"]] = ticks
        if j.get("per_tick_usage"):
            chemical_ticks[r["id"]] = TICKS_OF_CHEMICAL.get(r["type"], 200)
    originals = [row for row in (encode(shadowed[i]) for i in sorted(staged) if i in shadowed) if row]
    recipes += drive_rows(add, alts, item_ids, type_idx, types,
                          {e[0] for e in entries if e[0].startswith(DRIVE_PREFIX)})
    fluid_names: dict[str, set[str]] = collections.defaultdict(set)
    for id_, kind in entries:
        if kind != ITEM and not id_.startswith("#"):
            fluid_names[id_.rsplit("/", 1)[-1].split(":")[-1]].add(id_.split(":")[0])
    for entry in routes.values():
        keys = [i.get("item") or i.get("fluid") for i in entry["inputs"]] + [entry["drive"]]
        entry["mods"] = sorted({m for k in keys for m in input_mods(k, tags, fluid_names)})

    type_rows = []
    unmapped: list[str] = []
    sorted_items = sorted(item_ids)
    for t in types:
        if t in machine_catalogue:
            machine, source = machine_catalogue[t]["controller"], "catalogue"
        elif t in machine_types:
            machine, source = None, "unmapped"
            unmapped.append(t)
        elif t == DRIVE_TYPE:
            machine, source = None, "table"
        elif t in MACHINES:
            machine, source = MACHINES[t], "table"
        else:
            ns, _, path = t.partition(":")
            stem = path.split("/")[-1].replace("_", "")[:5]
            machine = next((i for i in sorted_items if i.startswith(ns + ":") and stem in i.split(":")[1].replace("_", "")), None)
            source = "guess" if machine else "none"
        machines = [m for m in ((machine,) if isinstance(machine, str) else machine or ()) if m in item_ids]
        if machine and not machines:
            source = "missing"
        type_rows.append([t, [index[(ITEM, m)] for m in machines], source])
    blocks = sorted(i["id"] for i in items if str(i.get("name_key", "")).startswith("block.") and i["id"] in item_ids)
    missing = sorted(set(staged) - set(replaced))
    if missing:
        raise ValueError(f"staged equivalents for recipes not in the dump: {', '.join(missing)}")
    return {"entries": entries, "alts": alts_tab, "types": type_rows, "recipes": recipes, "tags": tags,
            "blocks": blocks, "durations": durations,
            # The recipes whose chemical amount is for one tick, and how many ticks they run.
            "chemical_ticks": chemical_ticks, "skipped_recipes": sorted(skipped),
            "overrides": {"replaced": sorted(set(replaced) - set(staged)),
                          "added": sorted(set(replacements) - set(replaced))},
            "crafting_json": crafting_json, "equivalents": sorted(staged),
            # The mod's own `arffornia:staged` locks, by recipe id: they hold in game unless the website pack
            # replaces or bans the id.
            "staged_gates": staged_gates,
            "pack": {k: sorted(v) for k, v in pack.items()},
            # The originals the equivalents replace: the completability check puts one back when no unlock wraps it.
            "equivalent_originals": originals,
            # Spec 029: the route fields of every `arffornia:machine` recipe, by recipe id, and the machines of those
            # recipes the catalogue does not list (`machine_unmapped`).
            "routes": routes, "unmapped_machines": sorted(unmapped)}


def drive_rows(add, alts, item_ids: set[str], type_idx: dict[str, int], types: list[str], used: set[str]) -> list[list]:
    """One recipe per way to get each drive pseudo-item: a source of the drive plus the drive's port. A drive above
    the default RPM also needs the gearing."""
    if DRIVE_TYPE not in type_idx:
        type_idx[DRIVE_TYPE] = len(types)
        types.append(DRIVE_TYPE)
    t = type_idx[DRIVE_TYPE]
    rows = []
    for name, (sources, needs) in DRIVE_SOURCES.items():
        if any(x not in item_ids for x in needs):
            continue
        drive = add(DRIVE_PREFIX + name, ITEM)
        for source in sources:
            if source in item_ids:
                ins = [[alts([add(x, ITEM)]), 1, ITEM] for x in (source, *needs)]
                rows.append([t, ins, [[alts([drive]), 1, ITEM]], f"{DRIVE_TYPE}/{name}/{source}"])
    for drive in sorted(used):
        if "@" in drive and all(x in item_ids for x in GEARING):
            base = add(drive.split("@")[0], ITEM)
            ins = [[alts([base]), 1, ITEM]] + [[alts([add(x, ITEM)]), 1, ITEM] for x in GEARING]
            rows.append([t, ins, [[alts([add(drive, ITEM)]), 1, ITEM]], f"{DRIVE_TYPE}/{drive[len(DRIVE_PREFIX):]}"])
    return rows


def _fits_inventory(recipe: dict) -> bool:
    if recipe["type"] != "minecraft:crafting":
        return False
    pattern = (recipe.get("json") or {}).get("pattern")
    if recipe["serializer"] == "minecraft:crafting_shaped" and isinstance(pattern, list):
        return len(pattern) <= 2 and max(map(len, pattern), default=0) <= 2
    if recipe["serializer"] == "minecraft:crafting_shapeless":
        return sum(1 for s in recipe["ingredients"] if s) <= 4
    return False


@dataclass
class Blocker:
    item: str
    reason: str
    unlocked_by: list[str] = field(default_factory=list)


@dataclass
class MilestoneResult:
    key: str
    graph: str
    stage: int
    status: str  # ok | needs_link | unreachable | nothing_to_deliver
    blockers: dict[str, list[Blocker]] = field(default_factory=dict)
    proposed_links: list[str] = field(default_factory=list)
    links_verified: bool = False


class Pack:
    def __init__(self, graph: dict, model: dict, unwrapped_equivalents: bool = True, mod_locks: bool = False,
                 base_only: bool = False):
        """`unwrapped_equivalents=False`: a staged equivalent no unlock wraps gives way to the original it replaced,
        which the game then keeps (the completability check). The generator keeps the equivalents to find its
        keystones.

        `mod_locks=True`: a recipe the mod ships in its own `arffornia:staged` lock (`staged_gate` of the dump) that
        the model neither wraps nor bans keeps that lock, as in game: it crafts once the gate's milestone is done
        (the completability check). The generator leaves it out on purpose: it proposes the gates itself, and the
        website pack built from its draft writes its own lock or ban at those ids. With `mod_locks`, an Arffornia
        machine recipe's `stage` holds too: a milestone gate waits for that milestone, `arffornia:stage/<n>` for the
        `stage:<n>` token (`stage_tokens`).

        `base_only=True` (spec 029): the alternative recipes are left out, to prove nothing depends on them.

        The graph's `sources` (world-sources.json) are the only things taken from the world besides `WORLD_TAGS`,
        `WORLD_ITEMS` and `WORLD_FLUIDS`. A graph without them (unit tests, an old file) assumes that whatever no
        recipe makes is found in the world."""
        self.ids = [e[0] for e in graph["entries"]]
        self.index = {(e[1], e[0]): i for i, e in enumerate(graph["entries"])}
        self.milestones = {m["key"]: m for m in model["milestones"]}
        self.everything = frozenset(self.milestones) | stage_tokens(max((m["stage"] for m in model["milestones"]), default=1))
        self.unknown_items: set[str] = set()
        self.ancestors: dict[str, frozenset[str]] = ancestors(model)
        canon, members, self.unresolved_fluid_tags = merge_fluids(graph["entries"])
        alts = [[y for x in alternatives for y in members.get(x, (canon[x],))] for alternatives in graph["alts"]]
        tags = graph.get("tags", {})

        self.gated: dict[int, list[str]] = collections.defaultdict(list)
        banned: set[str] = set()
        # Original recipe id -> the milestone whose `arffornia:staged` wrapper locks it at that id.
        self.wrapped: dict[str, str] = {}
        self.wrapped_twice: list[dict] = []
        for stage in model.get("stages", []):
            for asked in stage.get("module") or []:
                self._item(asked["item"])
        for m in model["milestones"]:
            if (m.get("validation") or {}).get("type") == "deliver":
                for delivered in m["validation"]["items"]:
                    self._item(delivered["item"])
            for unlock in m["unlocks"]:
                self.gated[self._item(unlock["item"])].append(m["key"])
                banned.update(unlock.get("recipes_to_ban") or [])
                for wrapper in unlock.get("recipes") or []:
                    if wrapper["id"] in self.wrapped:
                        self.wrapped_twice.append({"milestone": m["key"], "item": unlock["item"], "recipe": wrapper["id"],
                                                   "reason": "wrapped_twice"})
                    self.wrapped.setdefault(wrapper["id"], m["key"])

        self.slots: list[list[tuple[int, ...]]] = []
        self.outputs: list[list[int]] = []
        self.recipe_ids: list[str] = []
        self.owner: list[str | None] = []
        produced: set[int] = set()
        base_made: set[int] = set()
        machines = [row[1] for row in graph["types"]]
        self.guessed_machines = sorted(row[0] for row in graph["types"] if row[2] == "guess")
        self.machineless_types = sorted(row[0] for row in graph["types"] if row[2] in ("none", "missing"))
        self.unused_equivalents = sorted(set(graph.get("equivalents", [])) - set(self.wrapped))
        skipped = set() if unwrapped_equivalents else set(self.unused_equivalents)
        routes = graph.get("routes", {})
        if base_only:
            skipped |= {rid for rid, route in routes.items() if route.get("kind") == "alternative"}
        rows = [row for row in graph["recipes"] if row[3] not in skipped]
        # An alternative dropped by --base-only still makes its item, so that item is never a world resource.
        dropped_alternatives = [row for row in graph["recipes"] if base_only and row[3] in skipped
                                and (routes.get(row[3]) or {}).get("kind") == "alternative"]
        self.alternative_outputs = {i for row in dropped_alternatives for o in row[2] for i in alts[o[0]]}
        produced.update(self.alternative_outputs)
        rows += [row for row in graph.get("equivalent_originals", []) if row[3] in skipped]
        # Recipe id -> the milestone the mod's own lock waits for, where the model leaves that lock in place.
        self.mod_locked: dict[str, str] = {}
        for type_idx, inputs, outputs, recipe_id in rows:
            outs = [i for o in outputs for i in alts[o[0]]]
            produced.update(outs)
            base_made.update(outs)
            if graph["types"][type_idx][2] in ("missing", "unmapped"):
                continue
            if recipe_id in banned and recipe_id not in self.wrapped:
                continue
            slots = [tuple(alts[s[0]]) for s in inputs]
            if machines[type_idx]:
                slots.append(tuple(machines[type_idx]))
            owner = self.wrapped.get(recipe_id)
            gate = graph.get("staged_gates", {}).get(recipe_id)
            if mod_locks and owner is None and gate:
                owner = self.mod_locked[recipe_id] = gate_milestone(recipe_id, gate)
            machine_stage = (routes.get(recipe_id) or {}).get("stage")
            if mod_locks and owner is None and machine_stage:
                owner = self.mod_locked[recipe_id] = machine_gate(recipe_id, machine_stage)
            self._add_recipe(slots, outs, recipe_id, owner)
        for i, id_ in list(enumerate(self.ids)):
            essence = (ITEM, id_[:-len("_seeds")] + "_essence")
            if id_.startswith("mysticalagriculture:") and id_.endswith("_seeds") and essence in self.index:
                self._add_recipe([(i,)], [self.index[essence]], f"grow:{id_}", None)
                produced.add(self.index[essence])
        for (kind, fluid), i in list(self.index.items()):
            bucket = self.index.get((ITEM, f"{fluid}_bucket"))
            if kind == FLUID and bucket is not None and fluid not in WORLD_FLUIDS:
                self._add_recipe([(self._item("minecraft:bucket"),), (canon[i],)], [bucket], f"fill:{fluid}", None)
                produced.add(bucket)
        for made_from, product in EXTRA_SOURCES:
            made, *used = [self._ingredient(x, tags) if x[0] == "#" else self._any_kind(x, canon) for x in (product, *made_from)]
            if made and all(used):
                self._add_recipe(used, list(made), f"source:{made_from[0]}", None)
                produced.update(made)

        # A legacy Crafter recipe is still modelled, so the rest of the report reads as before; it is reported as
        # `crafter_retired` on its own.
        self.crafter_unlocks: list[dict] = []
        for m in model["milestones"]:
            for unlock in m["unlocks"]:
                recipe = unlock.get("recipe")
                if not recipe:
                    continue
                machine = recipe.get("machine")
                if machine in CRAFTER_MACHINES:
                    self.crafter_unlocks.append({"milestone": m["key"], "item": unlock["item"]})
                    machine = CRAFTER
                slots = [self._ingredient(i["item"], tags) for i in recipe.get("ingredients") or [] if i]
                outs = [self._item(r["item"]) for r in recipe.get("result") or []] or [self._item(unlock["item"])]
                produced.update(outs)
                base_made.update(outs)
                self._add_recipe(slots + [(self._item(machine),)], outs, recipe.get("type", ""), m["key"])

        world = {i for i, id_ in enumerate(self.ids) if (id_ in graph["sources"] if "sources" in graph else i not in produced)}
        world |= {self.index[(ITEM, x)] for x in tagged_world_items(graph) if (ITEM, x) in self.index}
        world -= {self.index[(ITEM, x)] for x in tags.get(HIDDEN_TAG, []) if (ITEM, x) in self.index}
        world |= {self.index[(ITEM, x)] for x in WORLD_ITEMS if (ITEM, x) in self.index}
        world |= {canon[self.index[(FLUID, x)]] for x in WORLD_FLUIDS if (FLUID, x) in self.index}
        self.world = sorted(i for i in world if i not in self.gated and not NEVER_WORLD.search(self.ids[i])
                            and self.ids[i] not in self.unknown_items)

        self.uses: list[list[tuple[int, int]]] = [[] for _ in self.ids]
        self.producers: list[list[int]] = [[] for _ in self.ids]
        self.slot_base: list[int] = []
        n = 0
        for r, slots in enumerate(self.slots):
            self.slot_base.append(n)
            for s, alternatives in enumerate(slots):
                for x in set(alternatives):
                    self.uses[x].append((r, n + s))
            n += len(slots)
            for x in set(self.outputs[r]):
                self.producers[x].append(r)
        self.n_slots = n
        self.banned_outputs = {x for x in range(len(self.ids)) if x in produced and not self.producers[x]}
        self.alternative_only_outputs = self.alternative_outputs - base_made
        self.owned: dict[str, list[int]] = collections.defaultdict(list)
        for r, owner in enumerate(self.owner):
            if owner is not None and self.slots[r]:
                self.owned[owner].append(r)
        self._cache: dict[frozenset, bytearray] = {}
        self._base: tuple[bytearray, list[int], bytearray] | None = None

    def _any_kind(self, id_: str, canon: list[int]) -> tuple[int, ...]:
        """The chemical or fluid of that id, else the item; empty when the dump has none."""
        return next(((canon[self.index[(kind, id_)]],) for kind in (CHEMICAL, FLUID, ITEM) if (kind, id_) in self.index), ())

    def _item(self, id_: str) -> int:
        if (ITEM, id_) not in self.index:
            self.index[(ITEM, id_)] = len(self.ids)
            self.ids.append(id_)
            self.unknown_items.add(id_)
        return self.index[(ITEM, id_)]

    def _ingredient(self, id_: str, tags: dict) -> tuple[int, ...]:
        if id_.startswith("#"):
            members = tuple(self.index[(ITEM, x)] for x in tags.get(id_[1:], []) if (ITEM, x) in self.index)
            return members or (self._item(id_),)
        return (self._item(id_),)

    def _add_recipe(self, slots, outputs, recipe_id, owner):
        self.slots.append([s for s in slots if s])
        self.outputs.append(outputs)
        self.recipe_ids.append(recipe_id)
        self.owner.append(owner)

    def reach(self, done: frozenset[str]) -> bytearray:
        """Everything a player can hold when exactly the milestones in `done` are done."""
        if done in self._cache:
            return self._cache[done]
        if self._base is None:
            self._base = self._close(bytearray(self.n_slots), [len(s) for s in self.slots], bytearray(len(self.ids)),
                                     list(self.world), frozenset())
        satisfied, missing, avail = bytearray(self._base[0]), list(self._base[1]), bytearray(self._base[2])
        queue = [x for k in done for r in self.owned.get(k, ()) if missing[r] == 0 for x in self.outputs[r]]
        avail = self._close(satisfied, missing, avail, queue, done)[2]
        self._cache[done] = avail
        return avail

    def _close(self, satisfied: bytearray, missing: list[int], avail: bytearray, queue: list[int],
               done: frozenset[str]) -> tuple[bytearray, list[int], bytearray]:
        """Closes `avail` under the recipes enabled by `done`. Slots are counted for every recipe, enabled or
        not, so that the closure with no milestone done can be reused as the start of every other one."""
        owner = self.owner
        while queue:
            x = queue.pop()
            if avail[x]:
                continue
            avail[x] = 1
            for r, s in self.uses[x]:
                if satisfied[s]:
                    continue
                satisfied[s] = 1
                missing[r] -= 1
                if missing[r] == 0 and (owner[r] is None or owner[r] in done):
                    queue.extend(self.outputs[r])
        return satisfied, missing, avail

    def blockers(self, item: int, avail: bytearray, done: frozenset[str]) -> list[int]:
        """A small set of items whose absence explains why `item` is out of reach (greedy, depth-limited)."""
        memo: dict[int, frozenset[int]] = {}

        def explain(x: int, stack: frozenset[int], depth: int) -> frozenset[int] | None:
            if avail[x]:
                return frozenset()
            if x in memo:
                return memo[x]
            if x in stack or depth > 8:
                return None
            if x in self.gated and not any(k in done for k in self.gated[x]):
                memo[x] = frozenset([x])
                return memo[x]
            best: frozenset[int] | None = None
            cut = False
            for r in self.producers[x][:40]:
                if self.owner[r] is not None and self.owner[r] not in done:
                    continue
                need: frozenset[int] = frozenset()
                for alternatives in self.slots[r]:
                    if any(avail[a] for a in alternatives):
                        continue
                    options = [o for o in (explain(a, stack | {x}, depth + 1) for a in alternatives[:8]) if o is not None]
                    if not options:
                        need, cut = None, True
                        break
                    need = need | min(options, key=len)
                    if best is not None and len(need) >= len(best):
                        break
                if need is not None and (best is None or len(need) < len(best)):
                    best = need
            if best is None:
                if cut:
                    return None
                best = frozenset([x])
            memo[x] = best
            return best

        return sorted(explain(item, frozenset(), 0) or [item])

    def describe(self, x: int, done: frozenset[str]) -> Blocker:
        if x in self.gated:
            unlockers = sorted(self.gated[x], key=lambda k: (self.milestones[k]["stage"], k))
            if not self.reach(self.everything)[x]:
                return Blocker(self.ids[x], "never craftable: its recipe loops back on itself or lacks a source")
            if any(k in done for k in unlockers):
                return Blocker(self.ids[x], "unlocked, but no recipe of it is in reach")
            return Blocker(self.ids[x], "gated", unlockers)
        if self.ids[x] in self.unknown_items:
            return Blocker(self.ids[x], "not in the pack")
        if x in self.alternative_only_outputs and not self.producers[x]:
            return Blocker(self.ids[x], "made only by an alternative recipe, left out by --base-only")
        if x in self.banned_outputs:
            return Blocker(self.ids[x], "no recipe left (all banned)")
        if not self.producers[x]:
            return Blocker(self.ids[x], "no recipe and not a world resource")
        return Blocker(self.ids[x], "no reachable recipe")

    def leak_recipe(self, x: int) -> str:
        avail = self.reach(stage_tokens(1))
        return next((self.recipe_ids[r] for r in self.producers[x]
                     if self.owner[r] in (None, *stage_tokens(1)) and all(any(avail[a] for a in alt) for alt in self.slots[r])), "")


def merge_fluids(entries: list[list]) -> tuple[list[int], dict[int, tuple[int, ...]], list[str]]:
    """Fluids and chemicals are one node per id. Returns the canonical entry of each entry, the fluids of the pack each
    fluid tag stands for, and the tags that have none."""
    tagged = json.loads(FLUID_TAGS.read_text(encoding="utf-8"))
    canon = list(range(len(entries)))
    first: dict[str, int] = {}
    for i, (id_, kind) in enumerate(entries):
        if kind != ITEM and not id_.startswith("#"):
            canon[i] = first.setdefault(id_, i)
    members, unresolved = {}, []
    for i, (id_, _) in enumerate(entries):
        if id_.startswith("#"):
            found = tuple(first[x] for x in tagged.get(id_[1:], ()) if x in first)
            if found:
                members[i], canon[i] = found, found[0]
            else:
                unresolved.append(id_)
    return canon, members, unresolved


def tagged_world_items(graph: dict) -> set[str]:
    """The members of WORLD_TAGS a player finds in the world."""
    tags, sources = graph.get("tags", {}), graph.get("sources")
    return {x for t in WORLD_TAGS for x in tags.get(t, [])
            if t not in PROVEN_TAGS or sources is None or x.startswith("minecraft:") or x in sources}


def load_graph(path: pathlib.Path) -> dict:
    graph = json.loads(path.read_text(encoding="utf-8"))
    if "sources" not in graph:
        raise SystemExit(f"{path}: no `sources`, so every item without a recipe would count as found; run compact again")
    return graph


def gate_milestone(recipe_id: str, gate: str) -> str:
    """The milestone key of an `arffornia:milestone/<key>` gate. The mod ships no other form; a stage gate or a legacy
    row id cannot be replayed on a model keyed by milestone, so it stops the check instead of reading as unlocked."""
    prefix = "arffornia:milestone/"
    key = gate[len(prefix):] if gate.startswith(prefix) else ""
    if not key or key.isdigit():
        raise ValueError(f"{recipe_id}: staged gate {gate!r} is not arffornia:milestone/<key>")
    return key


def machine_gate(recipe_id: str, gate: str) -> str:
    """The owner of a machine recipe's `stage`: a milestone key, or the `stage:<n>` token of `arffornia:stage/<n>`."""
    prefix = "arffornia:stage/"
    if gate.startswith(prefix) and gate[len(prefix):].isdigit():
        return f"stage:{int(gate[len(prefix):])}"
    return gate_milestone(recipe_id, gate)


def stage_tokens(stage: int) -> frozenset[str]:
    """The `stage:<n>` tokens of the stages open while a player works at `stage` (the mod opens every stage up to the
    current one, and stage 1 always)."""
    return frozenset(f"stage:{n}" for n in range(1, max(1, stage) + 1))


def ancestors(model: dict, skip: frozenset[tuple[str, str]] = frozenset()) -> dict[str, frozenset[str]]:
    """Transitive prerequisites of every milestone, ignoring the (child, parent) links in `skip`."""
    by_key = {m["key"]: m for m in model["milestones"]}
    memo: dict[str, frozenset[str]] = {}

    def visit(key: str, path: frozenset[str]) -> frozenset[str]:
        if key in memo:
            return memo[key]
        result: set[str] = set()
        for parent in by_key[key]["requires"]:
            if parent in path or parent == key:
                raise ValueError(f"cycle through {key} and {parent}; run progression.py lint first")
            if parent in by_key and (key, parent) not in skip:
                result |= {parent} | visit(parent, path | {key})
        memo[key] = frozenset(result)
        return memo[key]

    return {k: visit(k, frozenset()) for k in by_key}


def _missing(pack: Pack, items: list[int], done: frozenset[str]) -> dict[str, list[Blocker]]:
    avail = pack.reach(done)
    return {pack.ids[x]: [pack.describe(b, done) for b in pack.blockers(x, avail, done)] for x in items if not avail[x]}


def _deliveries(pack: Pack, milestone: dict) -> list[int]:
    validation = milestone.get("validation") or {}
    if validation.get("type") != "deliver":
        return []
    return [pack._item(i["item"]) for i in validation["items"]]


def _blocked(pack: Pack, milestone: dict, done: frozenset[str]) -> dict[str, list[Blocker]]:
    """ADR 0017: a milestone completes only by delivering its required items, made before it is done."""
    key = milestone["key"]
    deliver = _deliveries(pack, milestone)
    blocked = _missing(pack, deliver, done - {key})
    for x in deliver:
        if pack.ids[x] in blocked and key in pack.gated.get(x, []):
            blocked[pack.ids[x]] = [Blocker(pack.ids[x], SELF_DELIVERY)]
    return blocked


def _unusable(pack: Pack, milestone: dict, done: frozenset[str]) -> dict[str, list[Blocker]]:
    """Unlocks the player cannot make right after completing the milestone: the reward is useless."""
    return _missing(pack, [pack._item(u["item"]) for u in milestone["unlocks"]], done | {milestone["key"]})


def check_milestone(pack: Pack, milestone: dict, strict: frozenset[str], relaxed: frozenset[str]) -> MilestoneResult:
    """`strict`: the milestone's own prerequisites. `relaxed`: every milestone a player may have done by then."""
    key, stage = milestone["key"], milestone["stage"]
    result = MilestoneResult(key, milestone["graph"], stage, "ok")
    if not _deliveries(pack, milestone):
        result.status = "nothing_to_deliver"
        return result
    strict_blockers = _blocked(pack, milestone, strict)
    if not strict_blockers:
        return result
    relaxed_blockers = _blocked(pack, milestone, relaxed)
    if relaxed_blockers:
        result.status, result.blockers = "unreachable", relaxed_blockers
        return result
    result.status, result.blockers = "needs_link", strict_blockers
    result.proposed_links, result.links_verified = propose_links(pack, milestone, strict, relaxed, strict_blockers)
    return result


def propose_links(pack: Pack, milestone: dict, strict: frozenset[str], relaxed: frozenset[str],
                  blockers: dict[str, list[Blocker]]) -> tuple[list[str], bool]:
    """Greedily adds milestones of `relaxed` until the strict check passes."""
    key, links, done = milestone["key"], [], strict
    for _ in range(8):
        if not blockers:
            return sorted(links), True
        named = sorted({k for found in blockers.values() for b in found for k in b.unlocked_by
                        if k in relaxed and k not in done and k != key},
                       key=lambda k: (pack.milestones[k]["stage"], k))
        options = named or sorted(relaxed - done, key=lambda k: (-pack.milestones[k]["stage"], k))
        best, best_blockers = None, blockers
        for candidate in options:
            trial = _blocked(pack, milestone, done | {candidate} | pack.ancestors[candidate])
            if len(trial) < len(best_blockers):
                best, best_blockers = candidate, trial
                if named:
                    break
        if best is None:
            return sorted(links), False
        links.append(best)
        done, blockers = done | {best} | pack.ancestors[best], best_blockers
    return sorted(links), not blockers


def check_modules(pack: Pack, model: dict) -> list[dict]:
    """Spec 026 rule N7: the Noyau module of stage N is makeable once the milestones of stages up to N are done
    (`not_completable` otherwise) and not with those of the earlier stages only (`too_early`). Stage 1 is only checked
    for `not_completable`: with no earlier stage, `too_early` would ask it to be unmakeable from a fresh world, which
    rule N3 contradicts (owner decision pending)."""
    rows = []
    for stage in sorted(model.get("stages", []), key=lambda s: s["number"]):
        n = stage["number"]
        before = frozenset(m["key"] for m in model["milestones"] if m["stage"] < n) | stage_tokens(n - 1)
        upto = frozenset(m["key"] for m in model["milestones"] if m["stage"] <= n) | stage_tokens(n)
        for asked in stage.get("module") or []:
            x = pack._item(asked["item"])
            if not pack.reach(upto)[x]:
                status, missing = "not_completable", _missing(pack, [x], upto)[asked["item"]]
            elif n > 1 and pack.reach(before)[x]:
                status, missing = "too_early", []
            else:
                status, missing = "ok", []
            rows.append({"stage": n, "item": asked["item"], "status": status, "missing": [asdict(b) for b in missing]})
    return rows


def unwrapped_originals(pack: Pack, graph: dict, model: dict) -> list[dict]:
    """A wrapper must sit on a recipe of the dump (`not_in_dump`), and a `crafting` unlock must wrap or ban every
    recipe that makes its item: a copy of the original left in place still crafts with no lock, or with the mod's own
    lock of another milestone (`left_active`)."""
    in_dump = {row[3] for row in graph["recipes"]} | set(graph.get("skipped_recipes", []))
    from_dump = {row[3] for row in graph["recipes"]}
    rows = list(pack.wrapped_twice)
    for m in model["milestones"]:
        for unlock in m["unlocks"]:
            wrapped = [w["id"] for w in unlock.get("recipes") or []]
            rows += [{"milestone": m["key"], "item": unlock["item"], "recipe": rid, "reason": "not_in_dump"}
                     for rid in wrapped if rid not in in_dump]
            if unlock.get("gate_mode") != "crafting":
                continue
            x = pack.index.get((ITEM, unlock["item"]))
            active = sorted({pack.recipe_ids[r] for r in (pack.producers[x] if x is not None else ())
                             if pack.recipe_ids[r] in from_dump and (pack.owner[r] is None or (
                                 pack.recipe_ids[r] in pack.mod_locked and pack.owner[r] != m["key"]))})
            rows += [{"milestone": m["key"], "item": unlock["item"], "recipe": rid, "reason": "left_active"}
                     for rid in active]
    return rows


def check(graph: dict, model: dict, base_only: bool = False) -> dict:
    """`base_only`: the same check with the alternative recipes left out (spec 029)."""
    pack = Pack(graph, model, unwrapped_equivalents=False, mod_locks=True, base_only=base_only)
    alternatives = {rid for rid, r in graph.get("routes", {}).items() if r.get("kind") == "alternative"}
    anc = pack.ancestors
    descendants: dict[str, set[str]] = collections.defaultdict(set)
    for child, parents in anc.items():
        for parent in parents:
            descendants[parent].add(child)
    by_stage: dict[int, set[str]] = collections.defaultdict(set)
    for m in model["milestones"]:
        by_stage[m["stage"]].add(m["key"])

    def open_at(stage: int, key: str) -> frozenset[str]:
        """Milestones a player may have done when working on `key` at `stage`, and the stage tokens."""
        return frozenset(k for s, keys in by_stage.items() if s <= stage for k in keys
                         if k != key and k not in descendants[key]) | stage_tokens(stage)

    def run(m: dict, prerequisites: frozenset[str]) -> MilestoneResult:
        prerequisites = prerequisites | stage_tokens(m["stage"])
        return check_milestone(pack, m, prerequisites, open_at(m["stage"], m["key"]) | prerequisites)

    results = {m["key"]: run(m, anc[m["key"]])
               for m in sorted(model["milestones"], key=lambda m: (m["stage"], m["graph"], m["key"]))}

    all_done, none_done = pack.reach(pack.everything), pack.reach(stage_tokens(1))
    gated = sorted(pack.gated)
    leaks = [{"item": pack.ids[x], "recipe": pack.leak_recipe(x), "unlocked_by": pack.gated[x]}
             for x in gated if none_done[x]]
    never = [{"item": pack.ids[x], "unlocked_by": pack.gated[x]} for x in gated if not all_done[x]]
    never_ids = {n["item"] for n in never}
    unusable = []
    for m in sorted(model["milestones"], key=lambda m: (m["stage"], m["graph"], m["key"])):
        missing = _unusable(pack, m, open_at(m["stage"], m["key"]) | anc[m["key"]])
        unusable += [{"milestone": m["key"], "stage": m["stage"], "item": item, "missing": [asdict(b) for b in found]}
                     for item, found in sorted(missing.items()) if item not in never_ids]

    backward = []
    for m in model["milestones"]:
        later = [p for p in m["requires"] if p in pack.milestones and pack.milestones[p]["stage"] > m["stage"]]
        if not later:
            continue
        skipped = ancestors(model, frozenset((m["key"], p) for p in later))[m["key"]]
        without = {**run(m, skipped).blockers, **_unusable(pack, m, skipped)}
        blocking = {k for found in without.values() for b in found for k in b.unlocked_by}
        for parent in later:
            parent_row = pack.milestones[parent]
            if parent not in blocking:
                own = (anc[parent] - {m["key"]}) | stage_tokens(parent_row["stage"])
                needs = {**_blocked(pack, parent_row, own), **_unusable(pack, parent_row, own)}
                unlockers = {k for found in needs.values() for b in found for k in b.unlocked_by}
                reverse = bool(unlockers & ({m["key"]} | skipped))
                fix = (f"reverse it: `{parent}` requires `{m['key']}`" if reverse else "drop the link")
                action = {"action": "reverse_requires" if reverse else "remove_requires", "milestone": m["key"],
                          "requires": parent}
            else:
                movable = all(pack.milestones[k]["stage"] <= m["stage"] for k in anc[parent])
                moved = run({**parent_row, "stage": m["stage"]}, anc[parent]) if movable else None
                target, stage = ((parent, m["stage"]) if moved and moved.status != "unreachable"
                                 else (m["key"], parent_row["stage"]))
                fix = f"move `{target}` to stage {stage}"
                action = {"action": "move_stage", "milestone": target, "stage": stage}
            backward.append({"milestone": m["key"], "stage": m["stage"], "requires": parent,
                             "requires_stage": parent_row["stage"], "needed": parent in blocking, "fix": fix,
                             "fix_action": action})

    modules = check_modules(pack, model)
    unwrapped = unwrapped_originals(pack, graph, model)
    rows = list(results.values())
    return {
        "summary": {
            "milestones": len(rows),
            "ok": sum(r.status == "ok" for r in rows),
            "needs_link": sum(r.status == "needs_link" for r in rows),
            "unreachable": sum(r.status == "unreachable" for r in rows),
            "nothing_to_deliver": sum(r.status == "nothing_to_deliver" for r in rows),
            "unusable_unlocks": len(unusable),
            "gated_items": len(gated),
            "leaks": len(leaks),
            "never_craftable": len(never),
            "world_items": len(pack.world),
            "items": len(pack.ids),
            "reachable_with_everything_done": sum(all_done),
            "unknown_items": len(pack.unknown_items),
            "unwrapped_originals": len(unwrapped),
            "crafter_retired": len(pack.crafter_unlocks),
        },
        "milestones": [asdict(r) for r in rows],
        "backward_links": backward,
        "unusable_unlocks": unusable,
        "leaks": leaks,
        "never_craftable": never,
        "modules": modules,
        "unwrapped_originals": unwrapped,
        "crafter_retired": pack.crafter_unlocks,
        "unused_equivalents": pack.unused_equivalents,
        "mod_locks": [{"recipe": r, "milestone": k, "in_model": k in pack.milestones or k.startswith("stage:")} for r, k in sorted(pack.mod_locked.items())],
        "unknown_items": sorted(pack.unknown_items),
        "unresolved_fluid_tags": sorted(pack.unresolved_fluid_tags),
        "guessed_machines": pack.guessed_machines,
        "types_without_machine": pack.machineless_types,
        "unmapped_machines": graph.get("unmapped_machines", []),
        "base_only": base_only,
        "alternatives": {"known": len(alternatives), "kept": sorted(alternatives & set(pack.recipe_ids))},
    }


def markdown(report: dict) -> str:
    s = report["summary"]
    lines = ["Base recipes only: the alternative recipes are left out (spec 029).", ""] if report.get("base_only") else []
    lines += [
        "| | Count |", "|---|---|",
        f"| Milestones checked | {s['milestones']} |",
        f"| Completable with their own prerequisites | {s['ok']} |",
        f"| Completable, but through a milestone that is not a prerequisite | {s['needs_link']} |",
        f"| Not completable with the stages open at that point | {s['unreachable']} |",
        f"| Nothing to deliver, so never completed | {s['nothing_to_deliver']} |",
        f"| Unlocks the player cannot make right after the milestone | {s['unusable_unlocks']} |",
        f"| Gated items (unlocks) | {s['gated_items']} |",
        f"| Gated items a player can make with no milestone done (leaks) | {s['leaks']} |",
        f"| Gated items never craftable, even with every milestone done | {s['never_craftable']} |",
        f"| Wrapped originals missing from the dump, or originals left unwrapped | {s['unwrapped_originals']} |",
        f"| Unlocks whose recipe needs the retired Crafter | {s['crafter_retired']} |",
        "",
    ]
    if report["backward_links"]:
        lines += ["### Links to a later stage", "", "| Milestone (stage) | Requires (stage) | Needed by the recipes | Fix |",
                  "|---|---|---|---|"]
        for b in report["backward_links"]:
            lines.append(f"| `{b['milestone']}` ({b['stage']}) | `{b['requires']}` ({b['requires_stage']}) | "
                         f"{'yes' if b['needed'] else 'no'} | {b['fix']} |")
        lines.append("")
    rows = [m for m in report["milestones"] if m["status"] == "unreachable"]
    if rows:
        lines += ["### Not completable", "", "| Stage | Milestone | Item | Missing |", "|---|---|---|---|"]
        for m in rows:
            for item, blockers in sorted(m["blockers"].items()):
                lines.append(f"| {m['stage']} | `{m['key']}` | `{item}` | {_blockers(blockers)} |")
        lines.append("")
    rows = [m for m in report["milestones"] if m["status"] == "needs_link"]
    if rows:
        lines += ["### Missing links", "", "| Stage | Milestone | Should also require |", "|---|---|---|"]
        for m in rows:
            links = ", ".join(f"`{k}`" for k in m["proposed_links"]) or "none found"
            lines.append(f"| {m['stage']} | `{m['key']}` | {links}{'' if m['links_verified'] else ' (not enough)'} |")
        lines.append("")
    if report["unusable_unlocks"]:
        lines += ["### Unlocks not usable at their stage", "", "| Stage | Milestone | Unlock | Missing |", "|---|---|---|---|"]
        lines += [f"| {u['stage']} | `{u['milestone']}` | `{u['item']}` | {_blockers(u['missing'])} |"
                  for u in report["unusable_unlocks"]]
        lines.append("")
    if report["never_craftable"]:
        lines += ["### Never craftable", "", "| Item | Unlocked by |", "|---|---|"]
        lines += [f"| `{n['item']}` | {', '.join(f'`{k}`' for k in n['unlocked_by'])} |" for n in report["never_craftable"]]
        lines.append("")
    if report["modules"]:
        status = {"ok": "ok", "too_early": "too early: no keystone of its stage needed",
                  "not_completable": "not completable with its stage open"}
        lines += ["### Noyau modules", "", "| Stage | Item | Status | Missing |", "|---|---|---|---|"]
        lines += [f"| {m['stage']} | `{m['item']}` | {status[m['status']]} | {_blockers(m['missing']) if m['missing'] else ''} |"
                  for m in report["modules"]]
        lines.append("")
    if report["unwrapped_originals"]:
        why = {"not_in_dump": "wrapped, but not in the dump", "left_active": "makes the item with no lock, or with the mod's lock of another milestone",
               "wrapped_twice": "already wrapped by another milestone"}
        lines += ["### Unwrapped originals", "", "| Milestone | Item | Recipe | Problem |", "|---|---|---|---|"]
        lines += [f"| `{u['milestone']}` | `{u['item']}` | `{u['recipe']}` | {why[u['reason']]} |"
                  for u in report["unwrapped_originals"]]
        lines.append("")
    if report["mod_locks"]:
        lines += ["Recipes the mod ships locked that no unlock wraps or bans (they keep the mod's lock): "
                  + ", ".join(f"`{r['recipe']}` ({r['milestone']}{'' if r['in_model'] else ', not in the model: never unlocks'})"
                              for r in report["mod_locks"]), ""]
    if report["unused_equivalents"]:
        lines += ["Staged equivalents no unlock wraps (left out: the game keeps their original): "
                  + ", ".join(f"`{r}`" for r in report["unused_equivalents"]), ""]
    if report["crafter_retired"]:
        lines += ["### Unlocks that need the retired Crafter", "", "| Milestone | Item |", "|---|---|"]
        lines += [f"| `{u['milestone']}` | `{u['item']}` |" for u in report["crafter_retired"]]
        lines.append("")
    if report.get("unmapped_machines"):
        lines += ["Arffornia machines missing from the catalogue (`machine_unmapped`): "
                  + ", ".join(f"`{m}`" for m in report["unmapped_machines"]), ""]
    if report["leaks"]:
        lines += ["### Leaks", "", "| Item | Recipe still active |", "|---|---|"]
        lines += [f"| `{n['item']}` | `{n['recipe']}` |" for n in report["leaks"]]
        lines.append("")
    return "\n".join(lines)


def _blockers(blockers: list[dict]) -> str:
    parts = []
    for b in blockers:
        if b["unlocked_by"]:
            parts.append(f"`{b['item']}` ({', '.join(b['unlocked_by'])})")
        else:
            parts.append(f"`{b['item']}` ({b['reason']})")
    return "<br>".join(parts)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    compact_cmd = sub.add_parser("compact")
    compact_cmd.add_argument("dump", type=pathlib.Path)
    compact_cmd.add_argument("-o", "--output", type=pathlib.Path, required=True)
    compact_cmd.add_argument("--recipes", type=pathlib.Path,
                             help="recipes.jsonl lines that replace the dump's recipe of the same id, or add one")
    compact_cmd.add_argument("--equivalents", type=pathlib.Path,
                             help=f"staged equivalents ({EQUIVALENTS_FORMAT}): crafting recipes written at an original's id")
    compact_cmd.add_argument("--catalogue", type=pathlib.Path, default=CATALOGUE,
                             help=f"machine catalogue ({CATALOGUE_FORMAT}), default {CATALOGUE.name} of spec 017")
    check_cmd = sub.add_parser("check")
    check_cmd.add_argument("--base-only", action="store_true",
                           help="leave the alternative recipes out (spec 029): every milestone must pass without them")
    check_cmd.add_argument("graph", type=pathlib.Path)
    check_cmd.add_argument("model", type=pathlib.Path)
    check_cmd.add_argument("--json", type=pathlib.Path)
    check_cmd.add_argument("--markdown", type=pathlib.Path)
    compact_cmd.add_argument("--sources", type=pathlib.Path, default=SOURCES,
                             help=f"world sources ({SOURCES_FORMAT}), default {SOURCES.name} of spec 017")
    compact_cmd.add_argument("--routes", type=pathlib.Path, default=ROUTES,
                             help=f"routes of the mod's recipes ({ROUTES_FORMAT}), which a dump does not hold, default {ROUTES.name}")
    args = parser.parse_args(argv)

    if args.command == "compact":
        graph = compact(args.dump, args.recipes, args.equivalents, load_catalogue(args.catalogue),
                        load_entries(args.routes, ROUTES_FORMAT, "routes"))
        graph["sources"] = sorted(load_entries(args.sources, SOURCES_FORMAT, "sources"))
        args.output.write_text(json.dumps(graph, separators=(",", ":")), encoding="utf-8")
        print(f"{len(graph['recipes'])} recipes, {len(graph['types'])} types, {len(graph['entries'])} entries")
        for how, ids in graph["overrides"].items():
            if ids:
                print(f"recipes {how} from {args.recipes}: {', '.join(ids)}")
        if graph["equivalents"]:
            print(f"staged equivalents from {args.equivalents}: {', '.join(graph['equivalents'])}")
        if graph["unmapped_machines"]:
            print(f"machine_unmapped: {', '.join(graph['unmapped_machines'])} not in {args.catalogue}")
        if graph["pack"]["written"] or graph["pack"]["banned"]:
            print(f"website recipe pack undone: {len(graph['pack']['written'])} recipes it wrote, "
                  f"{len(graph['pack']['banned'])} it banned")
        return 0

    report = check(load_graph(args.graph), json.loads(args.model.read_text(encoding="utf-8")),
                   base_only=args.base_only)
    if args.json:
        args.json.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    text = markdown(report)
    if args.markdown:
        args.markdown.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if report["summary"]["unreachable"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
