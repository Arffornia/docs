import json
import pathlib
import tempfile
import unittest

import recipe_graph as rg


PACK_ITEMS = ("mod:ore", "mod:ingot", "mod:machine", "mod:product", "mod:seed", "mod:fruit", "mod:crystal", "mod:gem",
              "mod:gear", "mod:controller", "mod:board")


def graph(recipes, machines=None, tags=None):
    """recipes: (type, [input ids], [output ids], recipe id). machines: type -> machine item id."""
    machines = machines or {}
    entries, index, alts, types, rows = [], {}, [], [], []

    def entry(id_):
        if id_ not in index:
            index[id_] = len(entries)
            entries.append([id_, rg.ITEM])
        return index[id_]

    def alt(ids):
        alts.append([entry(i) for i in ids])
        return len(alts) - 1

    for item in PACK_ITEMS:
        entry(item)
    type_idx = {}
    for rtype, inputs, outputs, rid in recipes:
        if rtype not in type_idx:
            type_idx[rtype] = len(types)
            types.append([rtype, [entry(machines[rtype])] if rtype in machines else [], "table"])
        rows.append([type_idx[rtype], [[alt(i if isinstance(i, list) else [i]), 1, rg.ITEM] for i in inputs],
                     [[alt([o]), 1, rg.ITEM] for o in outputs], rid])
    return {"entries": entries, "alts": alts, "types": types, "recipes": rows, "tags": tags or {}}


def milestone(key, stage, unlocks=(), requires=(), deliver=()):
    return {
        "key": key, "graph": key.split("/")[0], "stage": stage, "requires": list(requires),
        "validation": {"type": "deliver", "items": [{"item": i, "count": 1} for i in deliver]} if deliver else None,
        "unlocks": [{"item": item, "recipes_to_ban": list(ban),
                     "recipe": {"type": "arffornia:x", "ingredients": [{"item": i, "count": 1} for i in ingredients],
                                "result": [{"item": item, "count": 1}]}}
                    for item, ingredients, ban in unlocks],
    }


def staged(key, stage, item, recipe_ids, deliver=()):
    """A milestone whose unlock keeps the item's original recipes, each wrapped by the `arffornia:staged` lock."""
    m = milestone(key, stage, deliver=deliver)
    m["unlocks"] = [{"item": item, "gate_mode": "crafting", "recipes_to_ban": [], "recipe": None,
                     "recipes": [{"id": rid, "body": {"type": "arffornia:staged", "gate": f"arffornia:milestone/{key}",
                                                      "recipe": {"type": "minecraft:crafting_shapeless"}}}
                                 for rid in recipe_ids]}]
    return m


def model(*milestones):
    return {"milestones": list(milestones)}


CRAFTER = ("minecraft:crafting", ["mod:plank"], [rg.CRAFTER], "arffornia:crafter_block")
PRODUCT = ("minecraft:crafting", ["mod:machine"], ["mod:product"], "product")


def statuses(report):
    return {m["key"]: m["status"] for m in report["milestones"]}


class ReachTest(unittest.TestCase):
    def test_a_resource_seed_with_a_recipe_is_not_found_in_the_world(self):
        # Arrange: the seed is infused from the crystal, and the crystal only comes from the seed's essence.
        seed, essence = "mysticalagriculture:fluix_seeds", "mysticalagriculture:fluix_essence"
        g = graph([("mysticalagriculture:infusion", ["mod:crystal"], [seed], "seed"),
                   ("minecraft:crafting", [essence], ["mod:crystal"], "crystal")], tags={"c:seeds": [seed]})

        # Act
        report = rg.check({**g, "sources": []}, model(milestone("mod/a", 1, deliver=["mod:crystal"])))

        # Assert
        self.assertEqual({"mod/a": "unreachable"}, statuses(report))

    def test_a_tagged_ore_raw_material_crop_or_seed_of_a_mod_is_found_only_when_listed(self):
        for tag in ("c:ores", "c:raw_materials", "c:crops", "c:seeds"):
            for item, sources, expected in (("other:thing", [], "unreachable"), ("other:thing", ["other:thing"], "ok"),
                                            ("minecraft:thing", [], "ok")):
                with self.subTest(tag=tag, item=item, sources=sources):
                    # Arrange
                    g = graph([("minecraft:crafting", [item], ["mod:product"], "product")], tags={tag: [item]})

                    # Act
                    report = rg.check({**g, "sources": sources}, model(milestone("mod/a", 1, deliver=["mod:product"])))

                    # Assert
                    self.assertEqual({"mod/a": expected}, statuses(report))

    def shipped(self, recipes, **kwargs):
        """The graph of these recipes with the world sources the checker ships."""
        return {**graph(recipes, **kwargs), "sources": sorted(rg.load_entries(rg.SOURCES, rg.SOURCES_FORMAT, "sources"))}

    def test_items_no_world_generation_places_are_not_shipped_as_found(self):
        for item, tag in (("ars_nouveau:magebloom", "c:crops"), ("ars_nouveau:magebloom_crop", "c:seeds"),
                          ("stellaris:mars_plutonium_ore", "c:ores"), ("stellaris:moon_desh_ore", "c:ores"),
                          ("extendedae:entro_shard", "c:gems"), ("mysticalagriculture:ruby_seeds", "c:seeds")):
            with self.subTest(item):
                # Arrange
                g = self.shipped([("minecraft:crafting", [item], ["mod:product"], "product")], tags={tag: [item]})

                # Act
                report = rg.check(g, model(milestone("mod/a", 1, deliver=["mod:product"])))

                # Assert
                self.assertEqual({"mod/a": "unreachable"}, statuses(report))

    def test_a_product_no_recipe_type_covers_needs_every_part_of_its_source(self):
        rocket = ["stellaris:rocket", "stellaris:rocket_launch_pad", "stellaris:fuel", "stellaris:space_suit_helmet",
                  "stellaris:space_suit_chestplate", "stellaris:space_suit_leggings", "stellaris:space_suit_boots"]
        for product, parts in {
            "stellaris:moon_desh_ore": rocket,
            "occultism:iesnium_ore": ["occultism:infused_pickaxe"],
            "occultism:raw_iesnium": ["occultism:iesnium_ore"],
            "extendedae:entro_shard": ["extendedae:entro_seed", "ae2:fluix_block"],
            "ars_nouveau:magebloom": ["ars_nouveau:magebloom_crop"],
            "ars_nouveau:magebloom_crop": ["farmingforblockheads:market", "minecraft:emerald"],
            "ars_nouveau:wilden_tribute": ["ars_nouveau:ritual_brazier", "ars_nouveau:ritual_wilden_summon",
                                           "ars_nouveau:wilden_horn", "ars_nouveau:wilden_wing", "ars_nouveau:wilden_spike"],
            "industrialforegoing:fertilizer": ["industrialforegoing:sewer", "industrialforegoing:sewage_composter"],
            "industrialforegoing:dryrubber": ["industrialforegoing:latex_processing_unit", "industrialforegoing:latex"],
            "immersiveengineering:creosote": ["immersiveengineering:coke_oven", "minecraft:coal"],
            "mekanism:nuclear_waste": ["mekanismgenerators:fission_reactor_casing", "mekanismgenerators:fission_reactor_port",
                                       "mekanismgenerators:fission_fuel_assembly", "mekanismgenerators:control_rod_assembly",
                                       "mekanism:fissile_fuel"],
        }.items():
            for lost in (None, *parts):
                with self.subTest(product=product, lost=lost):
                    # Arrange: a part left out is not in the pack at all.
                    held = [p for p in parts if p != lost]
                    g = graph([("mod:use", [product], ["mod:product"], "product"),
                               *(("mod:use", [p], ["mod:board"], f"use:{p}") for p in held)])
                    everything = [*held, "minecraft:coal", "minecraft:emerald"]
                    if lost in everything:
                        everything.remove(lost)
                        g["entries"] = [[f"gone:{e[0]}" if e[0] == lost else e[0], e[1]] for e in g["entries"]]

                    # Act
                    report = rg.check({**g, "sources": everything}, model(milestone("mod/a", 1, deliver=["mod:product"])))

                    # Assert
                    self.assertEqual({"mod/a": "unreachable" if lost else "ok"}, statuses(report))

    def test_a_recipe_type_named_otherwise_than_its_machine_still_needs_the_machine(self):
        for rtype, machine in {"ars_nouveau:crush": "ars_nouveau:glyph_crush", "occultism:crushing": "occultism:golden_sacrificial_bowl",
                               "stellaris:rocket_station": "stellaris:rocket_station",
                               "industrialforegoing:crusher": "industrialforegoing:material_stonework_factory",
                               "xycraft_machines:refinery": "xycraft_machines:machine_base",
                               "xycraft_machines:squasher": "xycraft_machines:machine_base"}.items():
            with self.subTest(rtype):
                self.assertEqual(machine, rg.MACHINES[rtype])

    def test_an_enderio_vat_of_fluid_is_not_found_in_the_world(self):
        # Arrange
        g = graph([("mod:use", ["enderio:vat"], ["mod:product"], "product")])

        # Act
        report = rg.check(g, model(milestone("mod/a", 1, deliver=["mod:product"])))

        # Assert
        self.assertEqual({"mod/a": "unreachable"}, statuses(report))

    def test_a_fluid_tag_holds_the_fluids_its_mod_gives_it_and_not_every_fluid_of_its_name(self):
        # Arrange
        entries = [["immersiveengineering:biodiesel", rg.FLUID], ["pneumaticcraft:biodiesel", rg.FLUID], ["#c:fuels/biodiesel", rg.FLUID],
                   ["#c:not_in_the_list", rg.FLUID]]

        # Act
        _, members, unresolved = rg.merge_fluids(entries)

        # Assert
        self.assertEqual(({2: (1,)}, ["#c:not_in_the_list"]), (members, unresolved))

    def test_a_certus_crystal_drops_from_a_meteorite_cluster(self):
        # Arrange: the crystal's recipes unpack blocks made of it, or grow it from the charged crystal.
        g = graph([("minecraft:crafting", ["ae2:quartz_block"], ["ae2:certus_quartz_crystal"], "unpack"),
                   ("minecraft:crafting", ["ae2:certus_quartz_crystal"], ["ae2:quartz_block"], "pack"),
                   ("minecraft:crafting", ["ae2:quartz_cluster"], ["mod:lamp"], "lamp")])

        # Act
        report = rg.check(g, model(milestone("mod/a", 1, deliver=["ae2:certus_quartz_crystal"])))

        # Assert
        self.assertEqual({"mod/a": "ok"}, statuses(report))

    def test_a_charged_certus_crystal_still_needs_the_charger(self):
        # Arrange
        g = graph([("ae2:charger", ["ae2:certus_quartz_crystal"], ["ae2:charged_certus_quartz_crystal"], "charge"),
                   ("minecraft:crafting", ["mod:iron"], ["ae2:charger"], "charger"),
                   ("minecraft:crafting", ["ae2:quartz_cluster"], ["mod:lamp"], "lamp")],
                  machines={"ae2:charger": "ae2:charger"})

        # Act
        report = rg.check(g, model(staged("mod/a", 1, "ae2:charger", ["charger"],
                                          deliver=["ae2:charged_certus_quartz_crystal"])))

        # Assert
        self.assertEqual({"mod/a": "unreachable"}, statuses(report))

    def test_cyanite_needs_every_block_of_a_running_reactor_and_its_fuel(self):
        # Arrange: cyanite is the waste a reactor ejects; its only recipe unpacks its own block.
        parts = [f"bigreactors:basic_reactor{x}" for x in ("casing", "controller", "fuelrod", "controlrod",
                                                          "solidaccessport", "powertapfe_passive")]
        recipes = [("minecraft:crafting", ["bigreactors:cyanite_block"], ["bigreactors:cyanite_ingot"], "unpack"),
                   ("minecraft:crafting", ["bigreactors:cyanite_ingot"], ["bigreactors:cyanite_block"], "pack"),
                   ("minecraft:crafting", ["mod:uranium"], ["mod:lamp"], "lamp")]
        needed = [*parts, "mod:uranium"]
        recipes += [("minecraft:crafting", ["mod:iron"], [part], part) for part in needed]
        fuel = {"c:ingots/uranium": ["mod:uranium"]}
        asks = milestone("mod/a", 1, deliver=["bigreactors:cyanite_ingot"])

        # Act
        built = statuses(rg.check(graph(recipes, tags=fuel), model(asks)))["mod/a"]
        locked = {part: statuses(rg.check(graph(recipes, tags=fuel), model(asks, staged("mod/b", 2, part, [part], ["mod:iron"]))))["mod/a"]
                  for part in needed}

        # Assert
        self.assertEqual(("ok", dict.fromkeys(needed, "unreachable")), (built, locked))

    def test_a_recipe_whose_machine_is_not_in_the_pack_never_runs(self):
        # Arrange
        g = graph([("other:pressing", ["mod:ore"], ["mod:gear"], "mod:pressing/gear")])
        g["types"][0][2] = "missing"
        asks = model(milestone("mod/a", 1, deliver=["mod:gear"]))

        # Act / Assert
        self.assertEqual({"mod/a": "unreachable"}, statuses(rg.check(g, asks)))

    def test_an_item_the_pack_hides_is_not_found_in_the_world(self):
        # Arrange: the pack strips create's sheet of its tags and its recipes give another mod's plate.
        g = graph([("minecraft:crafting", ["create:iron_sheet"], ["mod:casing"], "casing")],
                  tags={"c:hidden_from_recipe_viewers": ["create:iron_sheet"]})

        # Act
        report = rg.check(g, model(milestone("mod/a", 1, deliver=["create:iron_sheet"])))

        # Assert
        self.assertEqual({"mod/a": "unreachable"}, statuses(report))

    def test_each_immersive_multiblock_needs_the_hammer_and_each_of_its_blocks(self):
        # Arrange: the blocks of data/immersiveengineering/structure/multiblocks/*.nbt, vanilla ones left out.
        frame = "rs_engineering steel_scaffolding_standard"
        multiblocks = {
            "alloy_smelter": "alloybrick", "blast_furnace": "blastbrick", "coke_oven": "cokebrick",
            "arc_furnace": f"{frame} blastbrick_reinforced heavy_engineering light_engineering sheetmetal_steel "
                           "slab_sheetmetal_steel storage_steel",
            "bottling_machine": f"{frame} conveyor_basic fluid_pump light_engineering sheetmetal_iron",
            "crusher": f"{frame} light_engineering steel_fence",
            "fermenter": f"{frame} fluid_pipe light_engineering sheetmetal_iron",
            "metal_press": f"{frame} conveyor_basic heavy_engineering",
            "mixer": f"{frame} fluid_pipe light_engineering sheetmetal_iron steel_fence",
            "refinery": f"{frame} fluid_pipe heavy_engineering light_engineering sheetmetal_iron",
            "sawmill": f"{frame} conveyor_basic heavy_engineering light_engineering sheetmetal_iron",
            "squeezer": f"{frame} fluid_pipe light_engineering steel_fence wooden_barrel"}
        for name, listed in multiblocks.items():
            machine = f"immersiveengineering:{name}"
            blocks = [f"immersiveengineering:{x}" for x in ("hammer", *listed.split())]
            g = graph([("minecraft:crafting", ["mod:ore"], [x], x) for x in blocks] + [(machine, ["mod:ore"], ["mod:gem"], "gem")],
                      machines={machine: machine})
            asks = milestone("mod/a", 1, deliver=["mod:gem"])
            with self.subTest(machine=machine):
                # Act
                built = statuses(rg.check(g, model(asks)))["mod/a"]
                locked = {x: statuses(rg.check(g, model(asks, staged("mod/b", 2, x, [x], deliver=["mod:ore"]))))["mod/a"]
                          for x in blocks}

                # Assert
                self.assertEqual(("ok", dict.fromkeys(blocks, "unreachable")), (built, locked))

    def test_wild_ars_nouveau_finds_are_world_items_even_with_a_recipe(self):
        # Arrange: a recipe loop is the only way to craft each of them.
        for item in ("ars_nouveau:sourceberry_bush", "ars_nouveau:starbuncle_shards"):
            g = graph([("minecraft:crafting", ["mod:block"], [item], "unpack"), ("minecraft:crafting", [item], ["mod:block"], "pack")])
            with self.subTest(item=item):
                # Act
                report = rg.check(g, model(milestone("mod/a", 1, deliver=["mod:block"])))

                # Assert
                self.assertEqual({"mod/a": "ok"}, statuses(report))

    def test_a_condenser_with_a_64k_component_makes_a_singularity(self):
        # Arrange
        parts = ["ae2:cell_component_64k", "ae2:condenser"]
        g = graph([("minecraft:crafting", ["mod:iron"], [x], x) for x in parts]
                  + [("minecraft:crafting", ["ae2:singularity"], ["ae2:card"], "card")])
        asks = milestone("mod/a", 1, deliver=["ae2:card"])

        # Act
        built = statuses(rg.check(g, model(asks)))["mod/a"]
        locked = {x: statuses(rg.check(g, model(asks, staged("mod/b", 2, x, [x], ["mod:iron"]))))["mod/a"] for x in parts}

        # Assert
        self.assertEqual(("ok", dict.fromkeys(parts, "unreachable")), (built, locked))

    def test_an_item_no_recipe_makes_blocks_the_milestone_unless_it_is_a_listed_source(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:boss_drop"], ["mod:trophy"], "mod:trophy")])
        asks = model(milestone("mod/a", 1, deliver=["mod:trophy"]))

        # Act
        unlisted, listed = (statuses(rg.check({**g, "sources": sources}, asks))["mod/a"] for sources in ([], ["mod:boss_drop"]))

        # Assert
        self.assertEqual(("unreachable", "ok"), (unlisted, listed))

    def test_a_filled_bucket_needs_its_fluid(self):
        # Arrange: nothing makes the acid.
        g = graph([("minecraft:crafting", ["mod:acid_bucket"], ["mod:etched_board"], "mod:etched_board"),
                   ("minecraft:crafting", ["minecraft:bucket"], ["mod:gear"], "mod:gear")])
        g["entries"].append(["mod:acid", rg.FLUID])
        asks = model(milestone("mod/a", 1, deliver=["mod:etched_board"]))

        # Act
        dry, wet = (statuses(rg.check({**g, "sources": ["minecraft:bucket", *more]}, asks))["mod/a"] for more in ([], ["mod:acid"]))

        # Assert
        self.assertEqual(("unreachable", "ok"), (dry, wet))

    def test_water_is_a_world_resource_even_when_a_recipe_gives_it_back(self):
        # Arrange
        g = graph([("mod:squeezing", ["mod:machine"], ["mod:product"], "squeeze"),
                   ("mod:mixing", ["mod:ore"], ["mod:gem"], "mix")])
        water = len(g["entries"])
        g["entries"].append(["minecraft:water", rg.FLUID])
        g["alts"].append([water])
        slot = [len(g["alts"]) - 1, 1000, rg.FLUID]
        g["recipes"][0][2].append(slot)
        g["recipes"][1][1].append(slot)

        # Act
        report = rg.check(g, model(milestone("mod/a", 1, deliver=["mod:gem"]),
                                   staged("mod/b", 2, "mod:machine", ["none"], deliver=["mod:ore"])))

        # Assert
        self.assertEqual("ok", statuses(report)["mod/a"])

    def test_items_without_a_recipe_are_world_resources(self):
        # Arrange
        pack = rg.Pack(graph([("minecraft:crafting", ["mod:log"], ["mod:plank"], "plank")]), model())

        # Act
        avail = pack.reach(frozenset())

        # Assert
        self.assertTrue(avail[pack.index[(rg.ITEM, "mod:plank")]])

    def test_a_machine_recipe_needs_its_machine(self):
        # Arrange
        g = graph([("mod:press", ["mod:ore"], ["mod:plate"], "plate"),
                   ("minecraft:crafting", ["mod:plate"], ["mod:press_block"], "press")],
                  machines={"mod:press": "mod:press_block"})
        pack = rg.Pack(g, model())

        # Act
        avail = pack.reach(frozenset())

        # Assert
        self.assertFalse(avail[pack.index[(rg.ITEM, "mod:plate")]])

    def test_a_gated_item_is_craftable_only_once_its_milestone_is_done(self):
        # Arrange
        g = graph([CRAFTER, ("minecraft:crafting", ["mod:ore"], ["mod:gear"], "gear")])
        pack = rg.Pack(g, model(milestone("m/gears", 1, unlocks=[("mod:gear", ["mod:ore"], ["gear"])])))
        gear = pack.index[(rg.ITEM, "mod:gear")]

        # Act
        before, after = pack.reach(frozenset()), pack.reach(frozenset({"m/gears"}))

        # Assert
        self.assertEqual((0, 1), (before[gear], after[gear]))


class StagedTest(unittest.TestCase):
    GEAR = ("minecraft:crafting", ["mod:ore"], ["mod:gear"], "gear")

    def test_a_wrapped_original_makes_its_item_once_its_milestone_is_done(self):
        # Arrange
        pack = rg.Pack(graph([self.GEAR]), model(staged("m/gears", 1, "mod:gear", ["gear"])))
        gear = pack.index[(rg.ITEM, "mod:gear")]

        # Act
        before, after = pack.reach(frozenset()), pack.reach(frozenset({"m/gears"}))

        # Assert
        self.assertEqual((0, 1), (before[gear], after[gear]))

    def test_a_wrapper_whose_original_is_not_in_the_dump_is_reported(self):
        # Act
        report = rg.check(graph([self.GEAR]), model(staged("m/gears", 1, "mod:gear", ["gear", "gear_typo"])))

        # Assert
        self.assertEqual([{"milestone": "m/gears", "item": "mod:gear", "recipe": "gear_typo", "reason": "not_in_dump"}],
                         report["unwrapped_originals"])

    def test_an_original_left_neither_wrapped_nor_banned_is_reported(self):
        # Arrange
        g = graph([self.GEAR, ("minecraft:crafting", ["mod:ingot"], ["mod:gear"], "gear_alt")])

        # Act
        report = rg.check(g, model(staged("m/gears", 1, "mod:gear", ["gear"])))

        # Assert
        self.assertEqual([{"milestone": "m/gears", "item": "mod:gear", "recipe": "gear_alt", "reason": "left_active"}],
                         report["unwrapped_originals"])

    def test_an_unlock_with_a_crafter_recipe_is_reported(self):
        # Act
        report = rg.check(graph([CRAFTER]), model(milestone("m/gears", 1, unlocks=[("mod:gear", ["mod:ore"], [])])))

        # Assert
        self.assertEqual([{"milestone": "m/gears", "item": "mod:gear"}], report["crafter_retired"])

    def test_an_original_wrapped_by_two_milestones_is_reported(self):
        # Act
        report = rg.check(graph([self.GEAR]), model(staged("m/gears", 1, "mod:gear", ["gear"]),
                                                    staged("m/more", 2, "mod:gear", ["gear"])))

        # Assert
        self.assertEqual([{"milestone": "m/more", "item": "mod:gear", "recipe": "gear", "reason": "wrapped_twice"}],
                         report["unwrapped_originals"])

    def test_an_unlock_recipe_runs_in_the_machine_it_names(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:machine"], "machine")])
        m = milestone("m/gears", 1, unlocks=[("mod:gear", ["mod:ingot"], [])])
        m["unlocks"][0]["recipe"]["machine"] = "mod:machine"
        pack = rg.Pack(g, model(m))
        gear = pack.index[(rg.ITEM, "mod:gear")]

        # Act
        before, after = pack.reach(frozenset()), pack.reach(frozenset({"m/gears"}))

        # Assert
        self.assertEqual((0, 1, []), (before[gear], after[gear], rg.check(g, model(m))["crafter_retired"]))

    def test_a_staged_equivalent_no_unlock_wraps_gives_way_to_its_original_and_is_reported(self):
        # Arrange: the equivalent is a crafting recipe from ore; the original, which the game keeps when no wrapper
        # replaces it, needs a machine made from wheels.
        g = graph([("minecraft:crafting", ["mod:wheel"], ["mod:machine"], "machine"),
                   ("minecraft:crafting", ["mod:ore"], ["mod:wheel"], "wheel"),
                   ("mod:assembling", ["mod:ore"], ["mod:wheel"], "wheel")], machines={"mod:assembling": "mod:machine"})
        g["equivalent_originals"] = [g["recipes"].pop()]
        g["equivalents"] = ["wheel"]

        # Act
        report = rg.check(g, model(milestone("m/use", 1, deliver=["mod:wheel"])))

        # Assert
        self.assertEqual(("unreachable", ["wheel"]), (statuses(report)["m/use"], report["unused_equivalents"]))


class ModLockTest(unittest.TestCase):
    GEAR = ("minecraft:crafting", ["mod:ore"], ["mod:gear"], "gear")

    def gear_graph(self, gate="arffornia:milestone/tutorial/gears"):
        g = graph([self.GEAR])
        g["staged_gates"] = {"gear": gate}
        return g

    def test_a_recipe_the_mod_ships_locked_crafts_only_once_its_gate_milestone_is_done(self):
        # Arrange
        report_model = model(milestone("tutorial/gears", 1), milestone("m/use", 1, deliver=["mod:gear"]))

        # Act
        report = rg.check(self.gear_graph(), report_model)

        # Assert
        self.assertEqual(("needs_link", [{"recipe": "gear", "milestone": "tutorial/gears", "in_model": True}]),
                         (statuses(report)["m/use"], report["mod_locks"]))

    def test_a_wrapper_of_the_model_replaces_the_mod_lock(self):
        # Arrange
        report_model = model(staged("m/gears", 1, "mod:gear", ["gear"]),
                             milestone("m/use", 1, requires=["m/gears"], deliver=["mod:gear"]))

        # Act
        report = rg.check(self.gear_graph(), report_model)

        # Assert
        self.assertEqual(("ok", []), (statuses(report)["m/use"], report["mod_locks"]))

    def test_the_generator_pack_ignores_the_mod_lock(self):
        # Arrange
        pack = rg.Pack(self.gear_graph(), model())

        # Act
        reach = pack.reach(frozenset())

        # Assert
        self.assertEqual(1, reach[pack.index[(rg.ITEM, "mod:gear")]])

    def test_a_recipe_the_mod_locks_at_another_milestone_than_the_unlock_is_left_active(self):
        # Arrange
        g = self.gear_graph(gate="arffornia:milestone/early")
        late = milestone("late", 2)
        late["unlocks"] = [{"item": "mod:gear", "gate_mode": "crafting", "recipes_to_ban": [], "recipe": None, "recipes": []}]

        # Act
        report = rg.check(g, model(milestone("early", 1), late))

        # Assert
        self.assertEqual([{"milestone": "late", "item": "mod:gear", "recipe": "gear", "reason": "left_active"}],
                         report["unwrapped_originals"])

    def test_a_recipe_the_mod_locks_at_the_unlock_milestone_is_not_left_active(self):
        # Arrange
        g = self.gear_graph(gate="arffornia:milestone/early")
        early = milestone("early", 1)
        early["unlocks"] = [{"item": "mod:gear", "gate_mode": "crafting", "recipes_to_ban": [], "recipe": None, "recipes": []}]

        # Act
        report = rg.check(g, model(early))

        # Assert
        self.assertEqual([], report["unwrapped_originals"])

    def test_a_gate_that_is_not_a_milestone_key_stops_the_check(self):
        # Arrange
        g = self.gear_graph(gate="arffornia:stage/2")

        # Act / Assert
        with self.assertRaises(ValueError):
            rg.check(g, model(milestone("m/use", 1, deliver=["mod:gear"])))


class CheckTest(unittest.TestCase):
    def test_reports_a_milestone_whose_delivery_needs_a_later_stage(self):
        # Arrange
        g = graph([CRAFTER, PRODUCT])
        m = model(milestone("m/machine", 2, unlocks=[("mod:machine", ["mod:ore"], [])], deliver=["mod:ore"]),
                  milestone("m/use", 1, deliver=["mod:product"]))

        # Act
        report = rg.check(g, m)

        # Assert
        self.assertEqual("unreachable", statuses(report)["m/use"])

    def test_names_the_missing_item_and_the_milestone_that_unlocks_it(self):
        # Arrange
        g = graph([CRAFTER, PRODUCT])
        m = model(milestone("m/machine", 2, unlocks=[("mod:machine", ["mod:ore"], [])], deliver=["mod:ore"]),
                  milestone("m/use", 1, deliver=["mod:product"]))

        # Act
        use = next(r for r in rg.check(g, m)["milestones"] if r["key"] == "m/use")

        # Assert
        self.assertEqual([{"item": "mod:machine", "reason": "gated", "unlocked_by": ["m/machine"]}],
                         use["blockers"]["mod:product"])

    def test_proposes_a_link_when_only_a_non_prerequisite_makes_it_completable(self):
        # Arrange
        g = graph([CRAFTER, PRODUCT])
        m = model(milestone("m/machine", 1, unlocks=[("mod:machine", ["mod:ore"], [])], deliver=["mod:ore"]),
                  milestone("m/use", 2, deliver=["mod:product"]))

        # Act
        use = next(r for r in rg.check(g, m)["milestones"] if r["key"] == "m/use")

        # Assert
        self.assertEqual(("needs_link", ["m/machine"]), (use["status"], use["proposed_links"]))

    def test_a_delivery_must_be_reachable_before_the_milestone_is_done(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/self", 1, unlocks=[("mod:gem", ["mod:ore"], [])], deliver=["mod:gem"]))

        # Act
        report = rg.check(g, m)

        # Assert
        self.assertEqual("unreachable", statuses(report)["m/self"])

    def test_reverses_a_backward_link_when_the_later_milestone_needs_the_earlier_one(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/tier", 1, unlocks=[("mod:seed", ["mod:ore"], [])], requires=["m/late"]),
                  milestone("m/late", 2, unlocks=[("mod:fruit", ["mod:seed"], [])]))

        # Act
        backward = rg.check(g, m)["backward_links"]

        # Assert
        self.assertEqual("reverse it: `m/late` requires `m/tier`", backward[0]["fix"])

    def test_moves_the_prerequisite_down_when_the_earlier_milestone_needs_it(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/tier", 1, unlocks=[("mod:seed", ["mod:crystal"], [])], requires=["m/crystal"]),
                  milestone("m/crystal", 2, unlocks=[("mod:crystal", ["mod:ore"], [])]))

        # Act
        backward = rg.check(g, m)["backward_links"]

        # Assert
        self.assertEqual("move `m/crystal` to stage 1", backward[0]["fix"])

    def test_reports_a_gated_item_that_an_unbanned_recipe_still_makes(self):
        # Arrange
        g = graph([CRAFTER, ("minecraft:crafting", ["mod:ore"], ["mod:gear"], "gear"),
                   ("minecraft:crafting", ["mod:ingot"], ["mod:gear"], "gear_alt")])
        m = model(milestone("m/gears", 1, unlocks=[("mod:gear", ["mod:ore"], ["gear"])]))

        # Act
        leaks = rg.check(g, m)["leaks"]

        # Assert
        self.assertEqual([{"item": "mod:gear", "recipe": "gear_alt", "unlocked_by": ["m/gears"]}], leaks)

    def test_reports_a_leak_through_a_machine_recipe_open_at_stage_1(self):
        # Arrange
        g = graph([("arffornia:assembler", ["mod:ore"], ["mod:gear"], "mod:gear")])
        g["routes"] = {"mod:gear": {"kind": "base", "stage": "arffornia:stage/1"}}

        # Act
        report = rg.check(g, model(milestone("mod/a", 2, unlocks=[("mod:gear", ["mod:ore"], [])], deliver=["mod:ore"])))

        # Assert
        self.assertEqual([("mod:gear", "mod:gear")], [(x["item"], x["recipe"]) for x in report["leaks"]])

    def test_reports_an_unlock_whose_recipe_needs_itself(self):
        # Arrange
        g = graph([CRAFTER, ("minecraft:crafting", ["mod:controller"], ["mod:board"], "board")])
        m = model(milestone("m/line", 1, unlocks=[("mod:controller", ["mod:board"], [])]))

        # Act
        never = rg.check(g, m)["never_craftable"]

        # Assert
        self.assertEqual([{"item": "mod:controller", "unlocked_by": ["m/line"]}], never)

    def test_a_noyau_module_missing_from_the_dump_is_not_completable(self):
        # Arrange
        m = {"stages": [{"number": 1, "module": [{"item": "arffornia:missing_core", "count": 32}]}],
             "milestones": [milestone("m/a", 1, deliver=["mod:ore"])]}

        # Act
        modules = rg.check(graph([CRAFTER]), m)["modules"]

        # Assert
        self.assertEqual(["not_completable"], [row["status"] for row in modules])

    def test_the_page_lists_each_noyau_module_with_its_status(self):
        # Arrange
        m = {"stages": [{"number": 1, "module": [{"item": "mod:gem", "count": 32}]}],
             "milestones": [milestone("m/a", 1, deliver=["mod:ore"])]}

        # Act
        page = rg.markdown(rg.check(graph([CRAFTER]), m))

        # Assert
        self.assertIn("| 1 | `mod:gem` | ok |", page)


class SinglePathTest(unittest.TestCase):
    def test_a_milestone_without_deliveries_is_never_completed_by_its_unlock(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/a", 1, unlocks=[("mod:gear", ["mod:ore"], [])]))

        # Act
        report = rg.check(g, m)

        # Assert
        self.assertEqual("nothing_to_deliver", statuses(report)["m/a"])

    def test_an_unlock_gated_later_does_not_block_completion(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/machine", 2, unlocks=[("mod:machine", ["mod:ore"], [])], deliver=["mod:ore"]),
                  milestone("m/use", 1, unlocks=[("mod:product", ["mod:machine"], [])], deliver=["mod:ore"]))

        # Act
        report = rg.check(g, m)

        # Assert
        self.assertEqual("ok", statuses(report)["m/use"])

    def test_reports_an_unlock_the_player_cannot_make_right_after_the_milestone(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/machine", 2, unlocks=[("mod:machine", ["mod:ore"], [])], deliver=["mod:ore"]),
                  milestone("m/use", 1, unlocks=[("mod:product", ["mod:machine"], [])], deliver=["mod:ore"]))

        # Act
        unusable = rg.check(g, m)["unusable_unlocks"]

        # Assert
        self.assertEqual([("m/use", "mod:product")], [(u["milestone"], u["item"]) for u in unusable])


class ReviewRegressionTest(unittest.TestCase):
    def test_a_delivery_of_an_item_missing_from_the_pack_is_reported_not_raised(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/a", 1, unlocks=[("mod:gem", ["mod:ore"], [])]),
                  milestone("m/b", 2, unlocks=[("mod:fruit", ["mod:ore"], [])], deliver=["mod:not_there"]))

        # Act
        b = next(r for r in rg.check(g, m)["milestones"] if r["key"] == "m/b")

        # Assert
        self.assertEqual("not in the pack", b["blockers"]["mod:not_there"][0]["reason"])

    def test_never_proposes_a_link_to_a_descendant(self):
        # Arrange
        g = graph([CRAFTER, ("minecraft:crafting", ["mod:seed"], ["mod:gem"], "gem")])
        m = model(milestone("m/a", 2, deliver=["mod:gem"]),
                  milestone("m/b", 2, unlocks=[("mod:seed", ["mod:ore"], [])], requires=["m/a"]))

        # Act
        a = next(r for r in rg.check(g, m)["milestones"] if r["key"] == "m/a")

        # Assert
        self.assertEqual("unreachable", a["status"])

    def test_proposes_the_milestone_behind_an_alternate_route(self):
        # Arrange
        g = graph([CRAFTER, ("minecraft:crafting", ["mod:crystal"], ["mod:gear"], "gear_from_crystal")])
        m = model(milestone("m/z", 5, unlocks=[("mod:gear", ["mod:ore"], [])]),
                  milestone("m/b", 1, unlocks=[("mod:crystal", ["mod:ore"], [])]),
                  milestone("m/a", 2, deliver=["mod:gear"]))

        # Act
        a = next(r for r in rg.check(g, m)["milestones"] if r["key"] == "m/a")

        # Assert
        self.assertEqual((["m/b"], True), (a["proposed_links"], a["links_verified"]))

    def test_reverses_a_backward_link_even_when_the_later_milestone_stays_blocked(self):
        # Arrange
        g = graph([CRAFTER])
        m = model(milestone("m/tier", 1, unlocks=[("mod:seed", ["mod:ore"], [])], requires=["m/late"]),
                  milestone("m/late", 2, unlocks=[("mod:fruit", ["mod:seed", "mod:gem"], [])]),
                  milestone("m/gem", 3, unlocks=[("mod:gem", ["mod:ore"], [])]))

        # Act
        backward = rg.check(g, m)["backward_links"]

        # Assert
        self.assertEqual("reverse it: `m/late` requires `m/tier`", backward[0]["fix"])


class CompactTest(unittest.TestCase):
    def dump(self, recipes, items, banned=None, summary=None):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        directory = pathlib.Path(temporary.name)
        (directory / "tags.json").write_text(json.dumps({"c:ingots/iron": ["minecraft:iron_ingot"]}))
        (directory / "items.jsonl").write_text("\n".join(
            json.dumps({"id": i, "mod": i.split(":")[0], "name_key": ("block." if "chamber" in i else "item.") + i})
            for i in items))
        (directory / "recipes.jsonl").write_text("\n".join(json.dumps(r) for r in recipes))
        if summary is not None:
            (directory / "summary.json").write_text(json.dumps(summary))
        if banned is not None:
            (directory / "banned.jsonl").write_text("\n".join(json.dumps(r) for r in banned))
        return directory

    def test_a_reformation_needs_the_sulfur_it_makes_more_of(self):
        # Arrange
        recipe = {"type": "theurgy:reformation", "sources": [{"ingredient": {"item": "mod:iron_sulfur"}, "count": 1}],
                  "target": {"item": "mod:desh_sulfur"}, "result": {"id": "mod:desh_sulfur", "count": 1}}
        row = {"id": "mod:desh", "type": recipe["type"], "serializer": recipe["type"], "ingredients": [["mod:iron_sulfur"]],
               "result": {"item": "mod:desh_sulfur", "count": 1}, "json": recipe}

        # Act
        g = rg.compact(self.dump([row], ["mod:iron_sulfur", "mod:desh_sulfur"]))

        # Assert
        counts = {g["entries"][g["alts"][s[0]][0]][0]: s[1] for s in g["recipes"][0][1]}
        self.assertEqual({"mod:iron_sulfur": 1, "mod:desh_sulfur": 0}, counts)

    def test_reads_machine_inputs_from_the_recipe_json(self):
        # Arrange
        recipe = {"id": "mekanism:enriching/x", "type": "mekanism:enriching", "serializer": "mekanism:enriching",
                  "ingredients": [], "json": {"input": {"tag": "c:ingots/iron", "count": 1},
                                              "output": {"id": "mod:dust", "count": 2}}}
        directory = self.dump([recipe], ["minecraft:iron_ingot", "mod:dust", "mekanism:enrichment_chamber"])

        # Act
        g = rg.compact(directory)

        # Assert
        ids = [e[0] for e in g["entries"]]
        _, inputs, outputs, _ = g["recipes"][0]
        self.assertEqual((["minecraft:iron_ingot"], ["mod:dust"], ["mekanism:enrichment_chamber"]),
                         ([ids[i] for i in g["alts"][inputs[0][0]]], [ids[i] for i in g["alts"][outputs[0][0]]],
                          [ids[i] for i in g["types"][0][1]]))

    def slots_of(self, recipe, items):
        """The item alternatives of each slot `compact` reads from a recipe JSON, then the machine of its type."""
        row = {"id": "mod:x", "type": recipe["type"], "serializer": recipe["type"], "ingredients": [], "json": recipe}
        g = rg.compact(self.dump([row], items))
        ids = [e[0] for e in g["entries"]]
        type_idx, inputs, _, _ = g["recipes"][0]
        return [[ids[i] for i in g["alts"][s[0]]] for s in inputs], [ids[i] for i in g["types"][type_idx][1]]

    def test_a_recipe_type_without_a_registered_name_reads_its_type_from_the_json(self):
        # Arrange: the dump writes "null" for the Advanced AE reaction type.
        recipe = {"id": "advanced_ae:charge", "type": "null", "serializer": "advanced_ae:reaction", "ingredients": [],
                  "json": {"type": "advanced_ae:reaction", "input_items": [{"ingredient": {"item": "mod:crystal"}, "amount": 64}],
                           "output": {"id": "mod:charged", "count": 64}}}
        directory = self.dump([recipe], ["mod:crystal", "mod:charged", "advanced_ae:reaction_chamber"])

        # Act
        g = rg.compact(directory)

        # Assert
        ids = [e[0] for e in g["entries"]]
        self.assertEqual(["advanced_ae:reaction", ["advanced_ae:reaction_chamber"]],
                         [g["types"][0][0], [ids[i] for i in g["types"][0][1]]])

    def test_a_press_needs_its_mold_and_does_not_use_it_up(self):
        # Arrange
        recipe = {"type": "immersiveengineering:metal_press", "mold": "mod:mold", "input": {"item": "mod:ingot"},
                  "result": {"id": "mod:plate", "count": 1}}
        row = {"id": "mod:x", "type": recipe["type"], "serializer": recipe["type"], "ingredients": [], "json": recipe}

        # Act
        g = rg.compact(self.dump([row], ["mod:mold", "mod:ingot", "mod:plate"]))

        # Assert
        counts = {g["entries"][g["alts"][slot[0]][0]][0]: slot[1] for slot in g["recipes"][0][1]}
        self.assertEqual({"mod:mold": 0, "mod:ingot": 1}, counts)

    def test_a_ritual_needs_its_pedestal_items_and_its_activation_item(self):
        cases = {
            "ars_nouveau:imbuement": {"input": {"item": "mod:gem"}, "pedestalItems": [{"item": "mod:sugar"}]},
            "occultism:ritual": {"ingredients": [{"item": "mod:gem"}], "activation_item": {"item": "mod:sugar"}},
            "immersiveengineering:metal_press": {"input": {"item": "mod:gem"}, "mold": "mod:sugar"},
            "immersiveengineering:cloche": {"input": {"item": "mod:gem"}, "soil": {"item": "mod:sugar"}},
            "extendedae:crystal_fixer": {"input": {"id": "mod:gem", "count": 1}, "fuel": {"ingredient": {"item": "mod:sugar"}}},
            "mysticalagriculture:infusion": {"input": {"item": "mod:gem"}, "ingredients": [
                {"type": "neoforge:components", "items": "mod:sugar", "components": {}}]},
        }
        for rtype, body in cases.items():
            with self.subTest(rtype):
                # Arrange
                recipe = {"type": rtype, "result": {"id": "mod:out", "count": 1}, **body}

                # Act
                slots, _ = self.slots_of(recipe, ["mod:gem", "mod:sugar", "mod:out"])

                # Assert
                self.assertEqual([["mod:gem"], ["mod:sugar"]], sorted(slots))

    def test_a_fluid_input_is_read_whatever_its_shape(self):
        water = {"id": "minecraft:water", "amount": 250}
        for rtype, body in {
            "immersiveengineering:bottling_machine": {"input": {"item": "mod:sheet"}, "fluid": {"tag": "c:resin", "amount": 250}},
            "bigreactors:reprocessor": {"input": {"item": "mod:sheet"}, "fluid": water},
            "pneumaticcraft:thermo_plant": {"inputs": {"item": {"item": "mod:sheet"}, "fluid": {"fluid": "minecraft:water", "amount": 250}}},
            "create:mixing": {"ingredients": [{"item": "mod:sheet"}, {"type": "fluid_tag", "fluid_tag": "c:resin", "amount": 250}]},
        }.items():
            with self.subTest(rtype):
                # Act
                slots, _ = self.slots_of({"type": rtype, **body, "result": {"id": "mod:sturdy"}}, ["mod:sheet", "mod:sturdy"])

                # Assert
                self.assertEqual([["mod:sheet"], ["#c:resin" if "resin" in json.dumps(body) else "minecraft:water"]], sorted(slots, reverse=True))

    def test_the_fluid_of_a_fermenter_is_what_it_makes(self):
        # Arrange
        row = {"id": "mod:x", "type": "immersiveengineering:fermenter", "serializer": "x", "ingredients": [],
               "json": {"type": "immersiveengineering:fermenter", "input": {"item": "mod:sheet"},
                        "fluid": {"id": "immersiveengineering:ethanol", "amount": 80}}}

        # Act
        g = rg.compact(self.dump([row], ["mod:sheet"]))

        # Assert
        self.assertEqual(["immersiveengineering:ethanol"], [g["entries"][x][0] for s in g["recipes"][0][2] for x in g["alts"][s[0]]])

    def test_inputs_with_uncommon_names_are_read(self):
        for key in ("evaporant", "solute", "item_to_use", "enhancer", "container"):
            with self.subTest(key):
                # Act
                slots, _ = self.slots_of({"type": "mod:odd", "input": {"item": "mod:sheet"}, key: {"item": "mod:cog"},
                                          "result": {"id": "mod:sturdy"}}, ["mod:sheet", "mod:cog", "mod:sturdy"])

                # Assert
                self.assertIn(["mod:cog"], slots)

    def test_an_energizing_orb_needs_a_rod(self):
        # Act
        slots, machine = self.slots_of({"type": "powah:energizing", "ingredients": [{"item": "mod:sheet"}], "result": {"id": "mod:sturdy"}},
                                       ["mod:sheet", "mod:sturdy", "powah:energizing_orb", "powah:energizing_rod_starter", "powah:energizing_rod_nitro"])

        # Assert
        self.assertEqual(([["mod:sheet"], ["powah:energizing_rod_starter", "powah:energizing_rod_nitro"]], ["powah:energizing_orb"]),
                         (slots, machine))

    def assembly(self, *steps, loops=1):
        return {"id": "mod:x", "type": "create:sequenced_assembly", "serializer": "create:sequenced_assembly", "ingredients": [],
                "json": {"type": "create:sequenced_assembly", "ingredient": {"item": "mod:sheet"}, "loops": loops,
                         "transitional_item": {"id": "mod:unfinished"}, "results": [{"id": "mod:sturdy"}], "sequence": list(steps)}}

    def test_an_assembly_step_nothing_matches_drops_the_recipe(self):
        # Arrange
        row = self.assembly({"type": "create:deploying", "ingredients": [{"item": "mod:unfinished"}, {"tag": "c:gone"}]})

        # Act
        g = rg.compact(self.dump([row], ["mod:sheet", "mod:unfinished", "mod:sturdy", "create:deployer"]))

        # Assert
        self.assertEqual(["mod:x"], g["skipped_recipes"])

    def test_an_assembly_asks_each_step_input_once_per_loop(self):
        # Arrange
        row = self.assembly({"type": "create:deploying", "ingredients": [{"item": "mod:unfinished"}, {"item": "mod:cog"}]}, loops=5)

        # Act
        g = rg.compact(self.dump([row], ["mod:sheet", "mod:unfinished", "mod:sturdy", "mod:cog", "create:deployer"]))

        # Assert
        self.assertEqual({"mod:sheet": 1, "create:deployer": 1, "mod:cog": 5},
                         {g["entries"][g["alts"][s[0]][0]][0]: s[1] for s in g["recipes"][0][1]})

    def test_an_unknown_assembly_step_type_is_named(self):
        # Act / Assert
        with self.assertRaisesRegex(ValueError, "addon:rolling"):
            rg.compact(self.dump([self.assembly({"type": "addon:rolling", "ingredients": []})], ["mod:sheet", "mod:sturdy"]))

    def test_the_command_writes_the_shipped_sources_and_routes_and_refuses_a_graph_without_sources(self):
        # Arrange
        rid = next(iter(rg.load_entries(rg.ROUTES, rg.ROUTES_FORMAT, "routes")))
        row = {"id": rid, "type": "arffornia:machine", "serializer": "arffornia:machine", "ingredients": [],
               "json": {"machine": "arffornia:assembler", "ingredients": [{"ingredient": {"item": "mod:coal"}}], "results": [{"id": "mod:plate"}]}}
        directory = self.dump([row], ["mod:coal", "mod:plate"])
        path, old, tree = directory / "graph.json", directory / "old.json", directory / "tree.json"
        tree.write_text(json.dumps(model()))

        # Act
        rg.main(["compact", str(directory), "-o", str(path)])
        g = json.loads(path.read_text())
        old.write_text(json.dumps({k: v for k, v in g.items() if k != "sources"}))

        # Assert
        self.assertIn("minecraft:elytra", g["sources"])
        self.assertEqual("alternative", g["routes"][rid]["kind"])
        with self.assertRaisesRegex(SystemExit, "sources"):
            rg.main(["check", str(old), str(tree)])

    def test_each_drive_needs_its_port_and_a_fast_one_its_gearing(self):
        parts = ["create:water_wheel", "arffornia:kinetic_input_port", *rg.GEARING]
        for lost in (None, *parts):
            with self.subTest(lost=lost):
                # Arrange
                row = {"id": "mod:x", "type": "arffornia:machine", "serializer": "arffornia:machine", "ingredients": [],
                       "json": {"machine": "arffornia:assembler", "ingredients": [{"ingredient": {"item": "mod:coal"}}],
                                "results": [{"id": "mod:plate"}], "drive": {"type": "rotation", "min_rpm": 64}}}
                locked = [("mod:use", ["mod:never"], [lost], "never")] if lost else []
                g = rg.compact(self.dump([row, *({"id": r[3], "type": r[0], "serializer": r[0], "ingredients": [],
                                                  "json": {"input": {"item": r[1][0]}, "output": {"id": r[2][0]}}} for r in locked)],
                                         ["mod:coal", "mod:plate", "mod:never", "arffornia:assembler_controller", "arffornia:assembler", *parts]))
                machines = [g["entries"][i][0] for t in g["types"] if t[0] == "arffornia:assembler" for i in t[1]]
                g["sources"] = ["mod:coal", *machines, *(p for p in parts if p != lost)]

                # Act
                report = rg.check(g, model(milestone("mod/a", 1, deliver=["mod:plate"])))

                # Assert
                self.assertEqual({"mod/a": "unreachable" if lost else "ok"}, statuses(report))

    def test_a_sequenced_assembly_needs_the_items_and_machines_of_its_steps(self):
        # Arrange
        half = {"item": "mod:unfinished"}
        recipe = {"type": "create:sequenced_assembly", "ingredient": {"item": "mod:sheet"},
                  "transitional_item": {"id": "mod:unfinished"}, "results": [{"id": "mod:sturdy"}], "loops": 1,
                  "sequence": [{"type": "create:deploying", "ingredients": [half, {"item": "mod:cog"}], "results": [{"id": "mod:unfinished"}]},
                               {"type": "create:pressing", "ingredients": [half], "results": [{"id": "mod:unfinished"}]}]}

        # Act
        slots, machine = self.slots_of(recipe, ["mod:sheet", "mod:unfinished", "mod:cog", "mod:sturdy", "create:deployer",
                                                "create:mechanical_press"])

        # Assert
        self.assertEqual(([["create:deployer"], ["create:mechanical_press"], ["mod:cog"], ["mod:sheet"]], []),
                         (sorted(slots), machine))

    def test_superheated_mixing_needs_a_blaze_cake(self):
        # Arrange
        recipe = {"type": "create:mixing", "ingredients": [{"item": "mod:gem"}], "results": [{"id": "mod:out"}],
                  "heat_requirement": "superheated"}

        # Act
        slots, _ = self.slots_of(recipe, ["mod:gem", "mod:out", "create:blaze_cake"])

        # Assert
        self.assertEqual([["create:blaze_cake"], ["mod:gem"]], sorted(slots))

    def test_a_two_by_two_crafting_recipe_needs_no_crafting_table(self):
        # Arrange
        recipe = {"id": "mod:plank", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shaped",
                  "ingredients": [["mod:log"]], "result": {"item": "mod:plank", "count": 4},
                  "json": {"pattern": ["#"]}}
        directory = self.dump([recipe], ["mod:log", "mod:plank", "minecraft:crafting_table"])

        # Act
        g = rg.compact(directory)

        # Assert
        self.assertEqual([rg.INVENTORY, []], g["types"][0][:2])

    def test_lists_the_items_that_are_blocks(self):
        # Arrange
        recipe = {"id": "mod:x", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                  "ingredients": [["mod:dust"]], "result": {"item": "mekanism:enrichment_chamber", "count": 1}}
        directory = self.dump([recipe], ["mod:dust", "mekanism:enrichment_chamber"])

        # Act
        g = rg.compact(directory)

        # Assert
        self.assertEqual(["mekanism:enrichment_chamber"], g["blocks"])

    def test_keeps_the_processing_time_a_recipe_states(self):
        # Arrange
        recipe = {"id": "mekanism:enriching/x", "type": "mekanism:enriching", "serializer": "mekanism:enriching",
                  "ingredients": [], "json": {"input": {"tag": "c:ingots/iron", "count": 1}, "duration": 80,
                                              "output": {"id": "mod:dust", "count": 2}}}
        directory = self.dump([recipe], ["minecraft:iron_ingot", "mod:dust", "mekanism:enrichment_chamber"])

        # Act
        g = rg.compact(directory)

        # Assert
        self.assertEqual({"mekanism:enriching/x": 80}, g["durations"])

    def test_the_second_output_of_a_sawmill_keeps_its_chance(self):
        recipe = {"id": "mekanism:sawing/x", "type": "mekanism:sawing", "serializer": "mekanism:sawing", "ingredients": [],
                  "json": {"input": {"item": "mod:log", "count": 1}, "main_output": {"id": "mod:plank", "count": 6},
                           "secondary_output": {"id": "mod:dust", "count": 1}, "secondary_chance": 0.25}}

        g = rg.compact(self.dump([recipe], ["mod:log", "mod:plank", "mod:dust"]))

        self.assertEqual([[], [0.25]], [o[3:] for o in g["recipes"][0][2]])

    def test_a_chemical_used_every_tick_says_for_how_many_ticks(self):
        def recipe(type_, per_tick):
            return {"id": f"{type_}/x", "type": type_, "serializer": type_, "ingredients": [],
                    "json": {"item_input": {"item": "mod:ore", "count": 1}, "chemical_input": {"chemical": "mod:acid", "amount": 1},
                             "output": {"id": "mod:dust", "count": 1}, "per_tick_usage": per_tick}}
        rows = [recipe("mekanism:purifying", True), recipe("mekanism:dissolution", True), recipe("mekanism:metallurgic_infusing", False)]

        g = rg.compact(self.dump(rows, ["mod:ore", "mod:dust"]))

        self.assertEqual({"mekanism:purifying/x": 200, "mekanism:dissolution/x": 100}, g["chemical_ticks"])

    def test_a_recipe_with_an_ingredient_nothing_matches_never_runs(self):
        # Arrange: `mod:none` is an empty tag, `mod:gone` is not in the pack.
        saw = {"id": "mod:saw", "type": "mod:sawing", "serializer": "mod:sawing", "ingredients": [],
               "json": {"ingredients": [{"tag": "mod:none"}, {"item": "mod:log"}], "results": [{"id": "mod:plank"}]}}
        shaped = {"id": "mod:shaped", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shaped",
                  "ingredients": [["mod:log"], [], []], "result": {"item": "mod:plank", "count": 1},
                  "json": {"key": {"L": {"item": "mod:log"}, "G": {"item": "mod:gone"}}, "pattern": ["L ", " G"]}}
        shapeless = {"id": "mod:shapeless", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                     "ingredients": [["mod:log"], []], "result": {"item": "mod:plank", "count": 1},
                     "json": {"ingredients": [{"item": "mod:log"}, {"tag": "mod:none"}]}}

        # Act
        g = rg.compact(self.dump([saw, shaped, shapeless], ["mod:log", "mod:plank"]))

        # Assert
        self.assertEqual(([], ["mod:saw", "mod:shaped", "mod:shapeless"]), (g["recipes"], g["skipped_recipes"]))

    def test_a_shaped_recipe_with_blank_cells_is_kept(self):
        # Arrange
        row = {"id": "mod:stick", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shaped",
               "ingredients": [["mod:log"], [], [], ["mod:log"]], "result": {"item": "mod:plank", "count": 1},
               "json": {"key": {"L": {"item": "mod:log"}}, "pattern": ["L ", " L"]}}

        # Act
        g = rg.compact(self.dump([row], ["mod:log", "mod:plank"]))

        # Assert
        self.assertEqual(1, len(g["recipes"]))

    def test_a_fluid_result_named_like_an_item_does_not_make_the_item(self):
        # Arrange
        row = {"id": "mod:thermo", "type": "mod:thermo", "serializer": "mod:thermo", "ingredients": [],
               "json": {"input": {"item": "mod:coal"}, "output": {"id": "mod:plastic", "amount": 1000}}}

        # Act
        g = rg.compact(self.dump([row], ["mod:coal", "mod:plastic"]))

        # Assert
        made = [g["entries"][x] for x in g["alts"][g["recipes"][0][2][0][0]]]
        self.assertEqual([["mod:plastic", rg.FLUID]], made)

    def test_a_shipped_alternative_keeps_its_route_when_the_dump_lost_it(self):
        # Arrange
        row = {"id": "arffornia:assembler/plate_alt", "type": "arffornia:machine", "serializer": "arffornia:machine", "ingredients": [],
               "json": {"machine": "arffornia:assembler", "ingredients": [{"ingredient": {"item": "mod:coal"}}],
                        "results": [{"id": "mod:plate"}]}}
        directory = self.dump([row], ["mod:coal", "mod:plate"])

        # Act
        g = rg.compact(directory, shipped_routes={row["id"]: {"kind": "alternative"}, "arffornia:not_here": {"kind": "alternative"}})

        # Assert
        self.assertEqual({row["id"]: "alternative"}, {k: r["kind"] for k, r in g["routes"].items()})

    def test_an_override_replaces_the_dump_recipe_of_the_same_id(self):
        # Arrange
        shipped = {"id": "mod:core", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                   "ingredients": [["mod:ore"]], "result": {"item": "mod:core", "count": 1}}
        directory = self.dump([shipped], ["mod:ore", "mod:gem", "mod:core"])
        overrides = directory / "overrides.jsonl"
        overrides.write_text(json.dumps({**shipped, "ingredients": [["mod:ore"], ["mod:gem"]]}) + "\n")

        # Act
        g = rg.compact(directory, overrides)

        # Assert
        ids = [e[0] for e in g["entries"]]
        self.assertEqual([("mod:core", ["mod:ore", "mod:gem"])],
                         [(rid, [ids[i] for slot in inputs for i in g["alts"][slot[0]]]) for _, inputs, _, rid in g["recipes"]])

    def test_an_override_with_a_new_id_adds_a_recipe(self):
        # Arrange
        shipped = {"id": "mod:core", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                   "ingredients": [["mod:ore"]], "result": {"item": "mod:core", "count": 1}}
        directory = self.dump([shipped], ["mod:ore", "mod:gem", "mod:core"])
        overrides = directory / "overrides.jsonl"
        overrides.write_text(json.dumps({**shipped, "id": "mod:core_from_gem", "ingredients": [["mod:gem"]]}) + "\n")

        # Act
        g = rg.compact(directory, overrides)

        # Assert
        self.assertEqual(["mod:core", "mod:core_from_gem"], [r[3] for r in g["recipes"]])

    def test_the_graph_tells_replaced_from_added_overrides(self):
        # Arrange
        shipped = {"id": "mod:core", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                   "ingredients": [["mod:ore"]], "result": {"item": "mod:core", "count": 1}}
        directory = self.dump([shipped], ["mod:ore", "mod:gem", "mod:core"])
        overrides = directory / "overrides.jsonl"
        overrides.write_text(json.dumps({**shipped, "ingredients": [["mod:gem"]]}) + "\n"
                             + json.dumps({**shipped, "id": "mod:typo", "ingredients": [["mod:gem"]]}) + "\n")

        # Act
        g = rg.compact(directory, overrides)

        # Assert
        self.assertEqual({"replaced": ["mod:core"], "added": ["mod:typo"]}, g["overrides"])

    def test_keeps_the_codec_json_of_a_crafting_recipe(self):
        # Arrange
        body = {"key": {"S": {"tag": "c:ingots/iron"}}, "pattern": ["SSS", "S S", "SSS"],
                "result": {"id": "mod:wheel", "count": 1}, "category": "misc", "type": "minecraft:crafting_shaped"}
        crafting = {"id": "mod:wheel", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shaped",
                    "ingredients": [["minecraft:iron_ingot"]] * 8, "result": {"item": "mod:wheel", "count": 1}, "json": body}
        machine = {"id": "mekanism:enriching/x", "type": "mekanism:enriching", "serializer": "mekanism:enriching",
                   "ingredients": [], "json": {"input": {"tag": "c:ingots/iron", "count": 1},
                                               "output": {"id": "mod:dust", "count": 2}}}
        directory = self.dump([crafting, machine], ["minecraft:iron_ingot", "mod:wheel", "mod:dust",
                                                    "mekanism:enrichment_chamber"])

        # Act
        g = json.loads(json.dumps(rg.compact(directory)))

        # Assert
        self.assertEqual({"mod:wheel": body}, g["crafting_json"])

    def test_a_recipe_the_mod_ships_locked_keeps_its_inner_recipe_as_the_crafting_json(self):
        # Arrange
        inner = {"key": {"T": {"item": "arffornia:tarred_plank"}, "H": {"item": "arffornia:bushed_hub"}},
                 "pattern": ["TTT", "THT", "TTT"], "result": {"id": "create:water_wheel", "count": 1},
                 "category": "misc", "type": "minecraft:crafting_shaped"}
        shipped = {"id": "create:crafting/kinetics/water_wheel", "type": "minecraft:crafting", "serializer": "arffornia:staged",
                   "ingredients": [["arffornia:tarred_plank"]] * 4 + [["arffornia:bushed_hub"]] + [["arffornia:tarred_plank"]] * 4,
                   "result": {"item": "create:water_wheel", "count": 1},
                   "json": {"type": "arffornia:staged", "gate": "arffornia:milestone/tutorial/water_power", "recipe": inner}}
        directory = self.dump([shipped], ["arffornia:tarred_plank", "arffornia:bushed_hub", "create:water_wheel"])

        # Act
        g = json.loads(json.dumps(rg.compact(directory)))

        # Assert
        self.assertEqual({"create:crafting/kinetics/water_wheel": inner}, g["crafting_json"])

    def test_a_staged_equivalent_replaces_a_mechanical_original_at_its_id(self):
        # Arrange
        original = {"id": "create:mechanical_crafting/wheel", "type": "create:mechanical_crafting",
                    "serializer": "create:mechanical_crafting", "ingredients": [["mod:alloy"]] * 16,
                    "result": {"item": "mod:wheel", "count": 2},
                    "json": {"type": "create:mechanical_crafting", "key": {"A": {"item": "mod:alloy"}},
                             "pattern": ["AAAAA"], "result": {"id": "mod:wheel", "count": 2}}}
        inner = {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": ["AAA", "ASA", "AAA"],
                 "key": {"A": {"item": "mod:alloy"}, "S": {"tag": "c:ingots/iron"}},
                 "result": {"id": "mod:wheel", "count": 1}}
        directory = self.dump([original], ["mod:alloy", "minecraft:iron_ingot", "mod:wheel", "create:mechanical_crafter"])
        equivalents = directory / "equivalents.json"
        equivalents.write_text(json.dumps({"format": rg.EQUIVALENTS_FORMAT, "recipes": {
            "create:mechanical_crafting/wheel": {"reason": "fixture", "recipe": inner}}}))

        # Act
        g = rg.compact(directory, equivalents=equivalents)

        # Assert
        ids = [e[0] for e in g["entries"]]
        type_idx, inputs, _, rid = g["recipes"][0]
        self.assertEqual(("create:mechanical_crafting/wheel", "minecraft:crafting", inner,
                          ["create:mechanical_crafting/wheel"], sorted({"mod:alloy", "minecraft:iron_ingot"}),
                          [("create:mechanical_crafting/wheel", "create:mechanical_crafting")]),
                         (rid, g["types"][type_idx][0], g["crafting_json"][rid], g["equivalents"],
                          sorted({ids[i] for slot in inputs for i in g["alts"][slot[0]]}),
                          [(row[3], g["types"][row[0]][0]) for row in g["equivalent_originals"]]))

    def test_a_recipe_override_and_a_staged_equivalent_of_the_same_id_are_refused(self):
        # Arrange
        original = {"id": "mod:wheel", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                    "ingredients": [["mod:alloy"]], "result": {"item": "mod:wheel", "count": 1}}
        directory = self.dump([original], ["mod:alloy", "mod:wheel"])
        overrides = directory / "overrides.jsonl"
        overrides.write_text(json.dumps({**original, "ingredients": [["mod:wheel"]]}) + "\n")
        equivalents = directory / "equivalents.json"
        equivalents.write_text(json.dumps({"format": rg.EQUIVALENTS_FORMAT, "recipes": {"mod:wheel": {
            "reason": "fixture", "recipe": {"type": "minecraft:crafting_shapeless", "ingredients": [{"item": "mod:alloy"}],
                                            "result": {"id": "mod:wheel", "count": 1}}}}}))

        # Act / Assert
        with self.assertRaises(ValueError):
            rg.compact(directory, overrides, equivalents)

    def test_a_staged_equivalent_for_a_recipe_not_in_the_dump_is_refused(self):
        # Arrange
        directory = self.dump([], ["mod:alloy", "mod:wheel"])
        equivalents = directory / "equivalents.json"
        equivalents.write_text(json.dumps({"format": rg.EQUIVALENTS_FORMAT, "recipes": {"mod:typo": {
            "reason": "fixture", "recipe": {"type": "minecraft:crafting_shapeless", "ingredients": [{"item": "mod:alloy"}],
                                            "result": {"id": "mod:wheel", "count": 1}}}}}))

        # Act / Assert
        with self.assertRaises(ValueError):
            rg.compact(directory, equivalents=equivalents)



class PackDumpTest(CompactTest):
    """A dump taken with the website recipe pack loaded (Arffornia_Mods#231) reads as the pack the mods ship."""
    ITEMS = ["mod:alloy", "mod:stone", "mod:wheel", "mod:ore", "mod:gem", "mod:gear", "create:mechanical_crafter"]
    MECHANICAL = {"id": "create:mechanical_crafting/wheel", "type": "create:mechanical_crafting",
                  "serializer": "create:mechanical_crafting", "ingredients": [["mod:alloy"]] * 5,
                  "result": {"item": "mod:wheel", "count": 2},
                  "json": {"type": "create:mechanical_crafting", "key": {"A": {"item": "mod:alloy"}},
                           "pattern": ["AAAAA"], "result": {"id": "mod:wheel", "count": 2}}}
    EQUIVALENT = {"type": "minecraft:crafting_shapeless", "ingredients": [{"item": "mod:alloy"}, {"item": "mod:stone"}],
                  "result": {"id": "mod:wheel", "count": 1}}
    GEM = {"id": "mod:gem_from_ore", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
           "ingredients": [["mod:ore"]], "result": {"item": "mod:gem", "count": 1}}
    GEAR = {"id": "mod:gear", "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
            "ingredients": [["mod:gem"]], "result": {"item": "mod:gear", "count": 1}, "staged_gate": "arffornia:milestone/tutorial/gears"}

    def pack_dump(self):
        staged = {"id": self.MECHANICAL["id"], "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
                  "ingredients": [["mod:alloy"], ["mod:stone"]], "result": {"item": "mod:wheel", "count": 1},
                  "json": self.EQUIVALENT, "staged_gate": "arffornia:milestone/m/wheels",
                  "from_pack": True, "pack_original": self.MECHANICAL}
        added = {"id": "arffornia:m/gems", "type": "arffornia:machine", "serializer": "arffornia:machine",
                 "ingredients": [["mod:stone"]], "result": {"item": "mod:gem", "count": 1}, "from_pack": True}
        gear = {**self.GEAR, "staged_gate": "arffornia:milestone/m/gears", "from_pack": True, "pack_original": self.GEAR}
        return self.dump([staged, added, gear], self.ITEMS, summary={"pack": {"loaded": True}},
                         banned=[{"id": self.GEM["id"], "reason": "banned", "pack_original": self.GEM},
                                 {"id": "mod:nothing", "reason": "banned"}])

    def equivalents(self, directory):
        path = directory / "equivalents.json"
        path.write_text(json.dumps({"format": rg.EQUIVALENTS_FORMAT, "recipes": {
            self.MECHANICAL["id"]: {"reason": "fixture", "recipe": self.EQUIVALENT}}}))
        return path

    def test_reads_the_same_graph_as_a_dump_without_the_pack(self):
        # Arrange
        with_pack = self.pack_dump()
        without = self.dump([self.MECHANICAL, self.GEAR, self.GEM], self.ITEMS, summary={"pack": {"loaded": False}})

        # Act
        a = rg.compact(with_pack, equivalents=self.equivalents(with_pack))
        b = rg.compact(without, equivalents=self.equivalents(without))

        # Assert
        a.pop("pack"), b.pop("pack")
        self.assertEqual(json.loads(json.dumps(b)), json.loads(json.dumps(a)))

    def test_the_original_a_staged_equivalent_replaced_comes_back_as_the_equivalent_original(self):
        # Arrange
        directory = self.pack_dump()

        # Act
        g = rg.compact(directory, equivalents=self.equivalents(directory))

        # Assert
        self.assertEqual([("create:mechanical_crafting/wheel", "create:mechanical_crafting")],
                         [(row[3], g["types"][row[0]][0]) for row in g["equivalent_originals"]])

    def test_lists_what_the_pack_wrote_and_banned(self):
        # Arrange
        directory = self.pack_dump()

        # Act
        g = rg.compact(directory)

        # Assert
        self.assertEqual({"written": ["arffornia:m/gems", "create:mechanical_crafting/wheel", "mod:gear"],
                          "banned": ["mod:gem_from_ore", "mod:nothing"]}, g["pack"])

    def test_a_banned_recipe_is_banned_again_only_by_the_model(self):
        # Arrange
        g = rg.compact(self.pack_dump())
        ban = milestone("m/gems", 1, unlocks=[("mod:gem", ["mod:stone"], ["mod:gem_from_ore"])])

        # Act
        free, banned = rg.Pack(g, model()), rg.Pack(g, model(ban))

        # Assert
        gem = free.index[(rg.ITEM, "mod:gem")]
        self.assertEqual((1, 0), (free.reach(frozenset())[gem], banned.reach(frozenset())[gem]))

    def test_keeps_the_gate_of_a_recipe_the_mod_ships_locked(self):
        # Arrange
        directory = self.pack_dump()

        # Act
        g = rg.compact(directory)

        # Assert
        self.assertEqual({"mod:gear": "arffornia:milestone/tutorial/gears"}, g["staged_gates"])

    def test_a_lock_the_pack_wrote_reads_as_its_inner_recipe_not_the_raw_original(self):
        # Arrange: Almost Unified rewrote the loaded recipe; the file under the pack still names the mod's own item.
        raw = {**self.GEM, "ingredients": [["mod:stone"]]}
        locked = {**self.GEM, "staged_gate": "arffornia:milestone/m/gems", "from_pack": True, "pack_original": raw}
        directory = self.dump([locked], self.ITEMS, summary={"pack": {"loaded": True}})

        # Act
        g = rg.compact(directory)

        # Assert
        ids = [e[0] for e in g["entries"]]
        inputs = sorted(ids[i] for slot in g["recipes"][0][1] for i in g["alts"][slot[0]])
        self.assertEqual((["mod:ore"], {}), (inputs, g["staged_gates"]))

    def test_a_pack_lock_over_a_staged_equivalent_reads_as_the_original_without_the_equivalents_file(self):
        # Arrange
        directory = self.pack_dump()

        # Act
        g = rg.compact(directory)

        # Assert
        row = next(r for r in g["recipes"] if r[3] == self.MECHANICAL["id"])
        self.assertEqual(("create:mechanical_crafting", False),
                         (g["types"][row[0]][0], self.MECHANICAL["id"] in g["crafting_json"]))

    def test_a_dump_that_does_not_say_what_the_pack_changed_keeps_no_staged_gate(self):
        # Arrange: a dump from before Arffornia_Mods#231, taken with the pack loaded: the gate may be the website's.
        directory = self.dump([self.GEAR], self.ITEMS, summary={"recipes": 1})

        # Act
        g = rg.compact(directory)

        # Assert
        self.assertEqual({}, g["staged_gates"])


    def test_a_summary_that_is_not_json_names_the_file(self):
        # Arrange
        directory = self.dump([self.GEAR], self.ITEMS)
        (directory / "summary.json").write_text("")

        # Act
        with self.assertRaises(SystemExit) as raised:
            rg.compact(directory)

        # Assert
        self.assertIn("summary.json", str(raised.exception))


if __name__ == "__main__":
    unittest.main()
