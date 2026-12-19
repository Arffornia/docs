# 028 · First Arffornia materials and the Assembler

| | |
|---|---|
| **Status** | Proposed. Agent design under the owner's autonomy grant of 2026-12-09 ("6 or 7 out of 10 is enough: it tests the concept"), revised the same day for the owner's power and lock principle ([below](#power-and-locks-the-owner-principle-of-2026-12-09)). Brian validates it in game |
| **Milestone** | M3 · Gameplay foundations; board 4, Jalon Bêta 2 |
| **Repos** | Arffornia_Mods (items, fluid, Assembler, recipes), Arffornia_Assets (models, textures), docs (generator data) |
| **Related** | [017](017-progression-model/spec.md) (stages, keystones) · [generator](017-progression-model/generator.md) · [026](026-noyau-stage-1.md) (stage 1 parts and module) · [025](025-space-elevator-and-builder.md) · cross-mod synergy idea [docs#152](https://github.com/Arffornia/docs/issues/152) · locked-recipes plan ([docs#149](https://github.com/Arffornia/docs/pull/149), [docs#69](https://github.com/Arffornia/docs/issues/69)) · milestone lock [Mods#180](https://github.com/Arffornia/Arffornia_Mods/pull/180) · [proof data](028-first-arffornia-materials/recipes.jsonl) |
| **Issues** | Mods: items and fluid [Mods#206](https://github.com/Arffornia/Arffornia_Mods/issues/206) · Assembler [Mods#207](https://github.com/Arffornia/Arffornia_Mods/issues/207) · keystone recipes [Mods#208](https://github.com/Arffornia/Arffornia_Mods/issues/208) · Assets: models and textures [Assets#26](https://github.com/Arffornia/Arffornia_Assets/issues/26) · docs: generator mapping [docs#155](https://github.com/Arffornia/docs/issues/155) |

## Summary

Brian asked on 2026-12-09 for keystone recipes to be **replaced, not only locked**: the Create Water
Wheel's own recipe should need Arffornia items. He asked for a small base first, about 10 to 15
items with a real story, no "tier 1/2/3", and a new **Assembler** that joins several inputs into one
part, as in Satisfactory.

This spec designs that base for the first segment, from the tutorial to the end of stage 1:

1. **Seven real technologies**, each one the next step of the one before: wood pyrolysis, coal
   steam, water power, cementation and crucible steel, gunmetal, the thermopile on insulated wire,
   and the crystal detector.
2. **Twelve items**: one fluid and four materials from the Smelter and the Alloy Furnace, seven parts
   from the Assembler.
3. **The Assembler**: a 5 x 2 x 4 multiblock (was 3 x 2 x 3, then 5 x 2 x 3; footprint awaiting owner confirmation, Q8). Like the Smelter and
   the Alloy Furnace kilns it takes any of three drives: a coal firebox (neutral, vanilla fuel), FE
   from any mod, or Create rotation. None is required.
4. **Six keystone recipes replaced**, the Water Wheel first. A new micro-milestone, Water power,
   unlocks the Water Wheel just after the tutorial.
5. **Locks only where it is interesting** (owner, 2026-12-09): energies and evolved machines. The
   pack's coal and hand paths stay open, and stage 1 locks 17 items instead of 19.
6. **Three optional combo recipes**: a second mod gives a better yield, never a requirement.

The generator and checker run on this data: stage 1 stays completable (368 of 368 milestones ok,
verdict `clean`) and costs 1,337 pack items, as before the revision.

## Goals

- Replace the inputs of stage 1 keystones with Arffornia items, so the chain goes through
  Arffornia machines (Brian, 2026-12-09).
- Every material is a named, real technology that improves on the one before. No tiers, no "basic
  / advanced" names.
- Use the machines that exist: Smelter, Alloy Furnace (kilns), and one new machine, the Assembler.
- Arffornia machines never force another mod's power. They run on a neutral source (coal in a
  firebox) or on FE or Create rotation, the player's choice (owner, 2026-12-09).
- Lock only the interesting steps: energies and evolved machines. Never lock or duplicate a basic
  coal or hand path that another mod already has (owner, 2026-12-09).
- Combining mods is rewarded by optional alternative recipes, never required (docs#152).
- Stage 1 stays completable and close to its 1.5-hour budget (026).

## Non-goals

- The full technology tree, magic, and the links between categories. Brian runs a separate session.
- Stages 2 and up. Their keystones keep the plan of docs#149 (D1 (c): `crafting` until their parts exist).
- New parts for the Noyau module. The 026 parts (Drive Core, Osmium Lattice, Charged Lens, Seed Core)
  do not change.
- Final numbers. Counts are first values for the editor.
- The magic milestone (Green thumb). Its keystones keep the milestone lock only.

## The technology story

The arc of Arffornia runs from almost the stone age to the Space Elevator, the particle accelerator
and maybe antimatter. This segment covers the start. Each step solves a problem the step before
left open.

| # | Technology | Real origin | What it improves | Where the player meets it |
|---|---|---|---|---|
| 1 | **Wood pyrolysis**: logs heated without air give charcoal and wood tar | Birch tar, glued by Neanderthals about 200,000 years ago: the oldest material made by humans. Later the Stockholm tar of sailing ships | An open fire only burns wood. A closed kiln keeps two products: a hotter fuel and a waterproof, slippery tar | The Smelter, built in the tutorial |
| 2 | **Coal steam**: a firebox drives the Assembler | Newcomen's atmospheric engine, 1712: the first machine that turned fuel into work | Muscle (the hand crank of the tutorial milestone) is slow and needs a player | The Assembler's firebox |
| 3 | **Tarred timber and a bushed hub**: the water wheel | Mill wheels: tarred paddles resist rot, a copper sleeve greased with tar carries the shaft | Steam burns coal all day. A river turns for free, which is why the first factories stood on rivers | Micro-milestone Water power |
| 4 | **Cementation steel**: iron packed in charcoal and heated for days becomes blister steel | The cementation furnace, Europe, 17th century | Iron is soft and wears. Steel teeth last, as in Smeaton's metal gearing that replaced wooden cogs | Steel gear: press and mixer |
| 4b | **Crucible steel**: blister steel melted in a clay crucible | Benjamin Huntsman, Sheffield, 1740 | Blister steel is uneven, hard skin over a soft core. Melted, it is hard all the way through | Crusher jaw: enrichment chamber |
| 5 | **Gunmetal**: copper, tin and zinc | Admiralty gunmetal, cannons, valves and bearings of the 18th and 19th centuries | Copper is soft and iron rusts in water. Gunmetal resists both, and casts well. First three-metal alloy | Alloy Furnace with three kilns |
| 6 | **Insulated wire and the thermopile**: copper wire wound in waxed thread; many copper and iron junctions in series make a current from heat | Joseph Henry's silk-wound coils, 1831; Seebeck's effect, 1821; the Nobili-Melloni thermopile, 1830 | Steam makes motion, not electricity. The thermopile turns the same heat into current, with no moving part | Thermopile: heat generator |
| 7 | **The crystal detector**: a fine wire on a galena crystal lets current pass one way | The cat's-whisker detector, 1906: the first semiconductor device | A thermopile makes current; a detector reads a signal. The first step from power to information | Crystal detector: ME Drive |

The line reads as one sentence: *fire gives tar, tar seals the wheel, the wheel frees the
Assembler from coal, steel makes the gears, heat becomes current, current becomes signal.*

## The items

Twelve items: one fluid, four materials, seven parts. Ids are `arffornia:<id>`. Materials come from the
Smelter and the Alloy Furnace; parts only from the Assembler. No item is gated: stage 1 is open from
the start, and the milestones gate only the keystones that use them.

| # | Id | English | French | What it is | Made by: machine, inputs, fluid | Replaces an input in |
|---|---|---|---|---|---|---|
| 1 | `wood_tar` (fluid, and `wood_tar_bucket`) | Wood tar | Goudron de bois | Black, sticky tar from heated logs. Seals wood and greases bearings | **Smelter**: 4 logs (`#minecraft:logs`) → 1 charcoal + 250 mB wood tar, 200 t | via tarred plank and bushed hub: Water Wheel |
| 2 | `tarred_plank` | Tarred plank | Planche goudronnée | A plank soaked in tar. Does not rot in water | **Assembler**: 4 planks (`#minecraft:planks`) + 100 mB wood tar → 4, 200 t | Water Wheel: the 8 planks |
| 3 | `bushed_hub` | Bushed hub | Moyeu à coussinet | A shaft in a copper sleeve greased with tar. The bearing of the wheel | **Assembler**: 1 `create:shaft` + 2 copper ingots + 50 mB wood tar → 1, 200 t | Water Wheel: the shaft |
| 4 | `blister_steel_ingot` | Blister steel ingot | Lingot d'acier poule | Iron that took carbon from charcoal. Hard skin, blistered surface | **Smelter**: 2 iron ingots + 1 charcoal → 2, 200 t | via steel gear and crucible steel |
| 5 | `steel_gear` | Steel gear | Engrenage d'acier | A gear with steel teeth on a Create cogwheel | **Assembler**: 3 blister steel ingots + 1 `create:cogwheel` → 1, 200 t | Mechanical press: the iron block. Mechanical mixer: the cogwheel. Kinetic input port |
| 6 | `crucible_steel_ingot` | Crucible steel ingot | Lingot d'acier au creuset | Blister steel melted in a clay crucible. Even and hard | **Smelter**: 2 blister steel ingots + 1 clay ball → 2, 200 t | via crusher jaw |
| 7 | `gunmetal_ingot` | Gunmetal ingot | Lingot de bronze à canon | Copper with tin and zinc. Hard, castable, does not rust | **Alloy Furnace, 3 kilns**: 6 copper ingots + 1 tin ingot (`c:ingots/tin`, Mekanism) + 1 zinc ingot (`c:ingots/zinc`, Create; the proof names `create:zinc_ingot` because the dump's tag lacks it) → 8, 200 t | via thermopile, crusher jaw, crystal detector |
| 8 | `waxed_wire` | Waxed wire | Fil ciré | Copper wire wound in thread and soaked in beeswax: the first insulated wire | **Assembler**: 1 copper ingot + 1 string + 1 honeycomb → 4, 200 t | via thermopile, crystal detector |
| 9 | `thermopile` | Thermopile | Thermopile | Copper and iron junctions in a gunmetal case. Makes current from heat | **Assembler**: 2 waxed wire + 1 iron ingot + 1 gunmetal ingot → 1, 200 t | Heat generator: the 2 copper ingots |
| 10 | `crusher_jaw` | Crusher jaw | Mâchoire de concasseur | A crucible steel jaw on a gunmetal pivot. Crushes ore without wearing | **Assembler**: 2 crucible steel ingots + 1 gunmetal ingot → 1, 200 t | Enrichment chamber: the 2 iron ingots |
| 11 | `galena_crystal` | Galena crystal | Cristal de galène | Lead sulfide grown from lead and sulfur | **Smelter**: 1 lead ingot (`c:ingots/lead`, Mekanism) + 1 gunpowder → 1, 200 t | via crystal detector |
| 12 | `crystal_detector` | Crystal detector | Détecteur à galène | A galena crystal touched by a fine wire, in a gunmetal holder. Lets current pass one way | **Assembler**: 1 galena crystal + 1 waxed wire + 1 gunmetal ingot → 1, 200 t | ME Drive: the empty middle slot |

Energy: every recipe above carries `energy: 2000` (10 FE per tick), used when the machine runs on
FE. With a firebox, fuel replaces it; with the kinetic port, rotation does ("Power" below). Every
machine of this spec takes all three at its drive position: the Assembler at its drive port, the
Smelter and each Alloy Furnace kiln at their energy port position. The firebox is what keeps stage 1
open without forcing a mod ([Q4](#q4-resolved-the-firebox-is-the-neutral-source)). The checker
does not model power. Times follow the "no buff over vanilla" rule (2026-12-08): 200 ticks, the
vanilla furnace.

What one keystone costs in raw items, rounded:

| Keystone | Original recipe | Replacement, in raw items |
|---|---|---|
| Water Wheel | 8 planks + 1 shaft | about 6 logs, 2 copper ingots, 1 shaft |
| Mechanical press | shaft + andesite casing + iron block (9 iron) | shaft + casing + 3 iron, 1.5 charcoal, 1 cogwheel |
| Mechanical mixer | cogwheel + casing + whisk | 3 iron, 1.5 charcoal, 1 cogwheel + casing + whisk |
| Heat generator | 3 iron, 2 planks, 1 osmium, 2 copper, 1 furnace | 5 iron, 2 planks, 1 osmium, 1 furnace, 2.5 copper, 0.25 tin, 0.25 zinc, 1 string, 1 honeycomb |
| Enrichment chamber | 4 alloys, 2 circuits, 2 iron, 1 steel casing | the same with 4 iron, 2 charcoal, 2 clay, 1.5 copper, 0.25 tin, 0.25 zinc instead of 2 iron |

## The Assembler

### Role

The Assembler is the third Arffornia production machine, after the Smelter and the Alloy Furnace
(the Tunnel Kiln and the Settling Tank are bulk and fluid machines). It joins several inputs, and
at most one fluid, into one Arffornia part. The Smelter and the Alloy Furnace make **materials**;
the Assembler makes **parts**. Pack machines are never replaced (2026-12-08): the Assembler makes
the parts that their recipes now ask for.

| | |
|---|---|
| Inputs | up to 4 item kinds, counts as in `SizedIngredient`; 1 fluid tank, 4,000 mB |
| Outputs | 1 main item slot, 1 byproduct slot (unused at stage 1) |
| Slot layout | `SlotLayout(4, 2)`, `RecipeSelection.AUTO`: the first recipe whose inputs are present |
| Batch | none at stage 1: one craft at a time, like one furnace |
| Status | the shared `MachineStatus`: `IDLE` (no recipe), `NO_ENERGY` (no fuel, FE or rotation), `OUTPUT_FULL` |

### Power

The **drive port** is one position of the structure. The player chooses the block in it, and can
swap it at any time; the structure re-forms with the Wrench. The same three blocks fit the energy
port position of the Smelter and of each Alloy Furnace kiln: one power rule for the three
production machines of this spec (owner principle of 2026-12-09: several sources or a neutral one, never another mod's flux).

| Drive block | When | How it powers a craft | Why it is there |
|---|---|---|---|
| `arffornia:firebox` (new) | from stage 1 | burns any furnace fuel at the vanilla rate while a craft runs: 1 coal = 1,600 ticks = 8 crafts of 200 ticks. The fire shows through the door, smoke leaves the chimney | the **neutral** source: vanilla fuel belongs to no mod. It gates nothing: vanilla recipe, never locked |
| `arffornia:energy_input_port` (exists) | any time | the recipe's `energy` in FE, as the Smelter. Stage 1 recipes: 2,000 FE per craft (10 FE/t) | FE from any mod: Mekanism, Immersive Engineering, Powah, Oritech... |
| `arffornia:kinetic_input_port` (new) | after Water power: it needs a steel gear | a Create shaft at 32 RPM or more; stress impact 4 SU per RPM (128 SU at 32 RPM: half of one Water Wheel's 256 SU). Same craft time, no fuel | an option for Create players, never a requirement: no part made for Mekanism, AE2 or Mystical Agriculture needs Create power or a Create machine. Their only Create-made input is gunmetal's zinc, a `c:ingots/zinc` ore ingot that Railcraft also provides (the proof names `create:zinc_ingot` because the dump's tag lacks it) |

The three give the same craft time (no buff, 2026-12-08); they differ only in what they cost. Coal
burns, FE is drawn, rotation is free once a wheel turns. Magic sources can join as a fourth block when
the magic trajectory exists. A player who dislikes Create keeps the firebox, then FE; a player who
dislikes Mekanism keeps the firebox or the water wheel.

### Structure, sketch

Five wide, two deep, four high (was 3 x 2 x 3, then 5 x 2 x 3; the owner allowed widening on 2026-12-16 so the line of
stations reads as a chain and shows two or three parts at once, visual only: recipes still run one at a time; exact footprint: Q8). Front row faces the player; west (left) to east (right) is
the direction the part travels. The model and its process sheet are in Arffornia_Assets branch `feat/assembler-c3-model`
(`tools/pix/machines/assembler.mjs`, `assembler.process.md`), not yet on its main. On 2026-12-19 the owner added one block of height so the straight chimneys rise about one block above the roof; the extra layer is for the stacks only. The structure in Arffornia_Mods is not updated yet: its main still has the old layout.

```text
Layer 1 (floor)     Layer 2         Layer 3         Layer 4 (top)
C C K C O           C C C C C       I C C C C       roof + stacks only
D C C C F           C C C C C       C C C C C       (no ports, no machine blocks)
```

| Letter | Block | Count |
|---|---|---|
| C | `arffornia:machine_casing` | 25 |
| K | `arffornia:assembler_controller` (new) | 1 |
| I, O | `arffornia:item_input_port` (top front west, over the hopper), `arffornia:item_output_port` (floor front east, at the out slot) | 1 + 1 |
| F | `arffornia:fluid_input_port` (exists), back east, beside the tar bath | 1 |
| D | drive port: firebox, energy input port, or kinetic input port, back west | 1 |

Process visible from outside (art direction 2026-11-08): the formed model shows five stops in a line,
one block apart: load (hopper), heat (brick hearth), hammer (tilt hammer), press, and a tar bath
from which a swing arm pushes the part onto the out slot. An orange walking beam on two cranks
lifts every part between the rails, carries it one stop east and returns below the rails. No conveyor
belts (decision log 2026-12-16) and no overhead line shaft: one camshaft along the back, driven from
the drive cell, turns the cranks through bevel gears and works every tool. Nothing busy on top, no
glow. The drive end shows the drive block: the firebox and a short chimney, an FE port, or the Create shaft
coupling (the v3 model's steam engine is the firebox variant's housing).

### Items on the model

The model holds no item geometry. It has empty locator bones where the block entity renderer of the
master block `arffornia:assembler` draws the real ItemStacks: `item_slot_0` (input, from the hopper to the hearth),
`item_slot_1` (input being worked, from the hearth through the hammer to the press), `item_slot_2`
(result, from the press through the bath to the out slot) and `item_out` (the output slot's
stack, on the out slot). The `working` animation moves the locators with the machine; the process sheet maps each one to
its recipe stage.

- The renderer draws the **input slot stack that matched the recipe's first item ingredient** (so a tag such
  as `#minecraft:planks` shows the player's plank), one item about 8 model px across (half a block), on `item_slot_0` and `item_slot_1`
  and its **first result**, one item, on `item_slot_2`, and the output slot's stack (one item drawn) on
  `item_out`.
- Sync: `MultiblockMachineBlockEntity.getUpdateTag` sends today only `original`, `parts`, `mirrored`,
  `units` and `working`. It also sends the running recipe id (empty when idle), the input stack that matched
  the first item ingredient (inputs are consumed only when the craft ends, so it stays valid for the whole
  craft) and the output slot's item, on recipe start, recipe end and output slot change, through the existing block update. The client
  resolves the recipe id from its synced recipe manager.
- On a mirrored build (rendered at scale -1) the items draw at the mirrored locators, not mirrored
  themselves: text and faces read the right way round.
- It draws them only while a recipe runs (`item_out` whenever the output slot holds items), at that size
  times the locator's scale: a locator scaled to 2% draws nothing.
- No recipe, no input or an unknown locator: it draws nothing, never a placeholder.

Block recipes, all from vanilla or ungated items so the Assembler is buildable right after the
tutorial:

| Block | Recipe |
|---|---|
| Assembler controller | `IPI / CTC / III`: I iron ingot, P piston, C copper ingot, T crafting table |
| Firebox | `BBB / BFB / III`: B bricks, F furnace, I iron ingot |
| Kinetic input port | `S / C / G`: S `create:shaft`, C machine casing, G steel gear. Only with Create loaded |

### Recipe format

The existing `arffornia:machine` type (`recipe/MachineRecipe.java`) with two new optional fields,
`fluid_ingredients` and `fluid_results`. The Smelter needs `fluid_results` for wood tar, so the
change is in the shared codec, not an Assembler type.

```json
{
  "type": "arffornia:machine",
  "machine": "arffornia:assembler",
  "ingredients": [
    {"ingredient": {"item": "create:shaft"}, "count": 1},
    {"ingredient": {"tag": "c:ingots/copper"}, "count": 2}
  ],
  "fluid_ingredients": [{"fluid": "arffornia:wood_tar", "amount": 50}],
  "results": [{"id": "arffornia:bushed_hub", "count": 1}],
  "energy": 2000,
  "time": 200,
  "neoforge:conditions": [{"type": "neoforge:mod_loaded", "modid": "create"}]
}
```

| Field | Meaning |
|---|---|
| `fluid_ingredients` | list of `{fluid or tag, amount}`, at most one entry on the Assembler; drained when the craft starts |
| `fluid_results` | list of `{fluid, amount}`; filled into the fluid output port when the craft ends; the craft waits if the port is full |
| `energy` | FE with the energy port. With the firebox, fuel replaces it; with the kinetic port, rotation does |
| `stage` | unset for every recipe of this spec: stage 1 is open from the start. Later stages set it, as the hard stage gate |

The Smelter takes an optional **fluid output port** in place of one brick of its middle layer. A tar
recipe waits for that port. The port fills a bucket on use, which gives `wood_tar_bucket`.

## Keystone replacements, stage 1

### Tutorial and the Create micro-milestone

Today the tutorial milestone `first_power` unlocks the Water Wheel. This spec splits it:

| # | Milestone | Unlocks | Delivers | Why |
|---|---|---|---|---|
| 1 | `tutorial/first_power`, First power, the tutorial | `create:hand_crank` (muscle power) | 4 Drive Core + 32 andesite alloy, unchanged (cost fine, 2026-12-08) | The tutorial still ends on "deliver, unlock, use". The Assembler is not an unlock: Arffornia machines open with their stage, and the generator refuses an Arffornia unlock (`excluded mod`) |
| 2 | `tutorial/water_power`, **Water power** / La force de l'eau, **new** | `create:water_wheel` | 16 tarred planks + 4 shafts | The Create micro-milestone. It asks for tarred planks, so the player has built the Smelter's tar line and the Assembler before the wheel's own recipe asks for them |
| 3 to 7 | First automation to Green thumb | unchanged | unchanged (026) | |

Stage 1 now has 7 milestones; at the 0.8 threshold 6 of 7 are needed (5 of 6 before).

### Recipes

Each replacement keeps the original's id, type and shape, so it **replaces every original** (the
mod rule of `recipes-progression.md`): the mod's datagen writes it at the original's path, for
example `data/create/recipe/crafting/kinetics/water_wheel.json`, with a `neoforge:mod_loaded`
condition. The site's datapack then wraps that body in `arffornia:staged` (the milestone lock).

| Keystone | Milestone | Original id | Replacement (shaped) |
|---|---|---|---|
| `create:water_wheel` | Water power | `create:crafting/kinetics/water_wheel` | `TTT / THT / TTT`: T tarred plank, H bushed hub |
| `create:mechanical_press` | First automation | `create:crafting/kinetics/mechanical_press` | `S / C / G`: shaft, andesite casing, steel gear |
| `create:mechanical_mixer` | First automation | `create:crafting/kinetics/mechanical_mixer` | `G / C / W`: steel gear, andesite casing, whisk |
| `mekanismgenerators:heat_generator` | First electricity | `mekanismgenerators:generator/heat` | `III / WOW / TFT`: thermopile in place of copper |
| `mekanism:enrichment_chamber` | Ore doubling | `mekanism:enrichment_chamber` | `ACA / JXJ / ACA`: crusher jaw in place of iron |
| `ae2:drive` | First storage network | `ae2:network/blocks/storage_drive` | `aba / cdc / aba`: crystal detector in the empty middle |

Not replaced, milestone lock only: the AE2 inscriber, cable, terminal, annihilation and formation
cores, 1k component and 1k cell, the
Mekanism infuser and steel casing, the Mystical Agriculture altar. The drive carries the Arffornia
part of the storage network, so the 1k cell and its housing keep AE2's recipes (one replacement fewer
than the first draft, and no second route to patch). The Green thumb milestone is magic, which waits
for the trajectory session.

## Power and locks: the owner principle of 2026-12-09

Brian clarified on 2026-12-09 (log row of that date):

1. **Not electricity only.** Machines may run on FE, Create rotation, magic or other fluxes. The
   2026-12-08 "FE only" note does not mean that everything must be FE.
2. **Never force another mod's flux.** A machine that serves mod X never requires mod Y's power.
   Arffornia machines accept several sources, or work on a neutral one.
3. **Combining mods gives an optional bonus**: an alternative recipe with a better yield, never a
   requirement (docs#152).
4. **Lock only what is interesting**: energies and evolved machines. Never lock, or duplicate with an
   Arffornia coal machine, a basic path that another mod already makes with coal or a hand tool.

### Audit: early paths with no power (29 Nov dump)

Reachability on the recipe graph with no milestone done and only unpowered recipe types (vanilla
crafting and furnaces, the Immersive Engineering kilns, coke ovens and blast furnaces, the Railcraft
ovens, hand tools, in-world AE2 transforms). Arffornia machines are left out of this list.

| Path | Mod | Runs on | Open at the start |
|---|---|---|---|
| Bronze, constantan, electrum in the Alloy Kiln (alloy bricks) | Immersive Engineering | coal | yes |
| Coal coke and creosote in the Coke Oven | Immersive Engineering, Railcraft | nothing (time) | yes |
| Steel in the Blast Furnace (coke) | Immersive Engineering, Railcraft | coke; bricks need Nether blocks | yes |
| Dusts and plates with the Engineer's Hammer; constantan dust mixed by hand, then smelted | Immersive Engineering | hand, vanilla furnace | yes |
| Electrum at the crafting table (2 gold + 2 redstone) | Oritech | nothing | yes |
| Tin, lead, osmium, zinc ingots from ore | Mekanism, Create, Railcraft, ProjectRed ores | vanilla furnace | yes |
| Rotation: windmill bearing, steam engine on passive heat | Create | wind, fire | yes |
| Rotation: hand crank | Create | muscle | locked by the tutorial milestone (Q7) |
| AE2 crank (AE2 has no grindstone in 1.21; the crank turns the charger) | AE2 | muscle | crank yes, charger on stage 2 |
| FE: Stellaris coal generator, Just Dire Things generator T1, Iron Furnaces generator augment | three small mods | coal | yes |
| FE: Mekanism heat generator | Mekanism | coal, lava | stage 1 keystone (First electricity) |
| FE: kinetic dynamo on a windmill or watermill | Immersive Engineering | wind, water | no: the LV coil is a stage 3 keystone |
| FE: Powah furnator, Integrated Dynamics and RFTools coal generators, Ender IO stirling | Powah, ID, RFTools, Ender IO | coal | no: a part of each is a stage 2 to 4 keystone |

### Q4 resolved: the firebox is the neutral source

The cycle was: gunmetal needs FE in the Alloy Furnace, and the first FE (the heat generator) needs the
thermopile, which needs gunmetal. The audit shows no mod-neutral FE before First electricity: the only
open FE generators are three small mods' blocks, and picking one would force that mod. Create rotation
would force Create on a Mekanism part, the case the owner named. So a neutral source is needed, and
vanilla fuel is the only one no mod owns.

| Choice | Why |
|---|---|
| Keep **one** coal block, the firebox, as the neutral drive of the stage 1 Arffornia machines (Smelter, Alloy Furnace kilns, Assembler) | It breaks the cycle: gunmetal is made on coal, then the heat generator gives FE. It is a power block, not a gate: vanilla recipe, never locked, vanilla burn rate. It follows the art rule "power from separate generator blocks" (2026-11-08) |
| Add **no** other Arffornia coal machine | The pack's coal and hand paths stay open and untouched: bronze, coke, steel, hammer dusts, electrum. Arffornia makes only its own materials (tar, blister and crucible steel, gunmetal, galena), which no other mod makes |
| FE and Create rotation are **alternatives** at the same position | Principle 2: any player picks the power they like; none is forced |
| Rejected: stage 1 recipes with no energy (old option B) | A machine that needs nothing teaches nothing and breaks "process visible" |
| Rejected: rely on an open FE generator of another mod | Forces Stellaris, Just Dire Things or Iron Furnaces on a player who wants Mekanism |
| Rejected: a coal boiler and the Steam Turbine (old option C) | A bigger build for the same result; it stays a later step |

### Lock candidates for stage 1, ranked

The interesting keystones: an energy or an evolved machine, each a real step for the player.

| # | Keystone | Milestone | Lock | Why it is a good lock |
|---|---|---|---|---|
| 1 | `create:water_wheel` | Water power | replaced (tarred plank, bushed hub) | The first free energy: rotation with no player and no fuel |
| 2 | `mekanismgenerators:heat_generator` | First electricity | replaced (thermopile) | The first FE of the main tech line; everything Mekanism runs on it |
| 3 | `mekanism:enrichment_chamber` | Ore doubling | replaced (crusher jaw) | Doubles every ore: the biggest payoff of stage 1 |
| 4 | `ae2:drive` | First storage network | replaced (crystal detector) | The heart of the storage network; cells and terminal are useless without it |
| 5 | `create:mechanical_press`, `create:mechanical_mixer` | First automation | replaced (steel gear) | The first machines that work alone: sheets, alloys, mixing |
| 6 | `mekanism:metallurgic_infuser` | Ore doubling | lock only | Mekanism's alloy machine, the gate to every Mekanism tier and to the Osmium Lattice |
| 7 | `ae2:inscriber` | First storage network | lock only | Makes every AE2 processor: the gate to all of AE2 |
| 8 | `mysticalagriculture:infusion_altar` | Green thumb | lock only | The entry to resource farming (magic) |

The generator still pulls the parts these need on their route (Mekanism steel casing, AE2 cable,
annihilation and formation cores, 1k component, 1k cell, terminal: 7 more, 17 locks in all with the
hand crank) because its rules make them keystones; dropping one from the
tutorial file moves it to a later stage instead of opening it (tried: without the 1k cell in the file
it went to stage 5; without the terminal, the AE2 annihilation and formation cores went to stage 5). Opening them needs a generator rule ("a part pulled by a tutorial pick stays
open"), a follow-up for [docs#155](https://github.com/Arffornia/docs/issues/155).

### Stays unlocked, on purpose

| Item or path | Reason |
|---|---|
| `create:basin` (was locked) | A bowl, no power: the press and mixer are the step. One lock fewer |
| `mysticalagriculture:infusion_pedestal` (was locked) | The altar is the step; the pedestal only holds items. One lock fewer |
| IE Alloy Kiln, Coke Oven, Blast Furnace, Engineer's Hammer | Coal and hand paths (principle 4). Their bronze, coke and steel stay a free choice |
| Oritech crafting-table electrum, vanilla-furnace tin, lead, zinc, osmium | Basic materials; locking them is tedium |
| Create windmill bearing, steam engine, shafts, cogwheels, andesite alloy | Basic Create parts; the Water Wheel and the press are the locked steps |
| AE2 crank | Muscle power, a hand tool |
| The firebox and the Assembler, Smelter, Alloy Furnace | Arffornia machines open with their stage; the generator never gates them |
| The twelve materials and parts of this spec | Open from the start; the keystones that use them are the gate |

## Combo bonus recipes (optional)

A second mod gives a better yield. The base recipe stays, so no combo is ever required. Each is a
real improvement of the same technology. They are in the proof data; the generator result is the same
with or without them.

| Recipe | Mods combined | Base | Combo | The real story |
|---|---|---|---|---|
| `arffornia:smelter/crucible_steel_coke` | Arffornia + Immersive Engineering or Railcraft (coke oven) | 2 blister steel + 1 clay → 2 crucible steel | 2 blister steel + 1 clay + 1 coal coke (`c:coal_coke`) → **3** | Huntsman fired his crucibles with coke: hotter, cleaner melt, less loss |
| `arffornia:assembler/thermopile_constantan` | Arffornia + Immersive Engineering (constantan) | 2 waxed wire + 1 iron + 1 gunmetal → 1 thermopile | 2 waxed wire + 1 constantan (`c:ingots/constantan`) + 1 gunmetal → **2** | Iron-constantan is the type J thermocouple: about three times the voltage of copper-iron (52 against 17 µV per kelvin) |
| `arffornia:assembler/crystal_detector_certus` | Arffornia + AE2 (charged certus from the charger, stage 2; the AE2 crank can power it) | 1 galena + 1 waxed wire + 1 gunmetal → 1 detector | 1 charged certus quartz + 1 waxed wire + 1 gunmetal → **2** | Pickard's silicon detector (1906) was steadier than galena: no hunting for a "hot spot" |

More combos follow the same rule: an Arffornia recipe that also accepts another mod's product, with
a yield bonus of at most +100 %, never a speed bonus (2026-12-08).

## How it plugs in

| Piece | Today | With this spec |
|---|---|---|
| Recipe dump (Mods#59) | Every recipe with its JSON | Carries the replacements under the original ids since Mods#208, each inside the mod's own `arffornia:staged` lock; `compact` reads such a line as its inner recipe. [`recipes.jsonl`](028-first-arffornia-materials/recipes.jsonl) held them in dump format before that (`compact --recipes`, `RECIPES=`). A dump taken after Mods#208 no longer needs it. Passing it would put its lines over the shipped ones. |
| Compact graph (`recipe_graph.py`) | Guesses a machine from the recipe type name; `arffornia:machine` would map to `machine_casing` | Map `arffornia:machine` to its `machine` field (`assembler` → `assembler_controller`, `smelter` → `smelter_controller`, `alloy_furnace` → `alloy_crucible`). The proof data gives each machine its own type until then |
| Generator (`progression_gen.py`) | `gate_mode: machine`, a Crafter recipe that copies the shallowest original's inputs | The locked-recipes plan (docs#149, D1 option (c)): wrap the original verbatim. A wrapped body with an `arffornia:` input is emitted as **`gate_mode: ingredient`** (an Arffornia input plus the milestone lock); one without, `crafting`. No new generator input: the replacement is the original in the dump |
| Tutorial file | 6 milestones, `first_power` unlocks the Water Wheel | The 7 milestones of [`stage1-tutorial.json`](017-progression-model/stage1-tutorial.json), moved there from this spec's folder when the mod shipped the items (Mods#208) |
| Milestone lock (Mods#180) | `arffornia:staged` wraps a crafting recipe, gate `arffornia:milestone/<key>` | Unchanged. The Water Wheel's gate becomes `arffornia:milestone/tutorial/water_power` |
| Stage gate | `MachineRecipe.stage` | Unset for these recipes; stage 1 is open |
| Mod tutorial | `new_player` step `use_unlock`: make a Water Wheel in the Crafter | Make a hand crank at the crafting table; `arffornia_tutorial_milestone/tutorial/first_power.json` unlocks `create:hand_crank` |

## Proof: generator and checker

Same full-pack dump of 29 Nov 2026 (35,636 recipes) and default parameters as the generator's sample
runs, on `main` at 2b81f5d (locked keystones, Crafter retired, docs#156), with the Relay Core and
Matrix Core of Mods#201 as overrides in every run. "028" adds the 18 new items and blocks to
`items.jsonl`, the lines of [`recipes.jsonl`](028-first-arffornia-materials/recipes.jsonl) (new
recipes, the replacements, the two flagships, three blocks the dump predates; 28 as first merged, 29
after the revision: two cell replacements out, three combos in), and the tutorial file.

The commands of that proof, on a dump taken before the mod shipped the items and recipes:

```sh
cat $DUMP/items.jsonl docs/specs/028-first-arffornia-materials/items.jsonl > $NEW/items.jsonl   # recipes.jsonl, tags.json linked
python3 -B scripts/recipe_graph.py compact $NEW -o graph.json --equivalents docs/specs/017-progression-model/staged-equivalents.json --recipes docs/specs/028-first-arffornia-materials/recipes.jsonl
python3 -B scripts/progression_gen.py graph.json ... --tutorial docs/specs/017-progression-model/stage1-tutorial.json --basics docs/specs/017-progression-model/basics.json
python3 -B scripts/progression_check.py proposal.json --graph graph.json
```

| | Without 028 | 028 as first merged (docs#154) | 028 revised (this page) |
|---|---|---|---|
| Milestones; badges ok / warning / error | 366; 366 / 0 / 0 | 368; 368 / 0 / 0 | 368; 368 / 0 / 0 |
| Completability (checker) | 366 ok | 368 ok, 0 error | 368 ok, 0 error |
| Generator verdict | clean | clean | clean |
| Stage 1 milestones; completable | 6; yes | 7; yes | 7; yes |
| Stage 1 unlocks (locks) | 18 | 19 | **17** (basin and pedestal open) |
| Stage 1 pack items delivered | 1,317 | 1,337 | 1,337 |
| Stage 1 Noyau module | 32 Seed Cores | 32 Seed Cores | 32 Seed Cores |
| Stages 2, 3 pack items | 6,920; 16,151 | 6,920; 16,151 | 6,920; 16,151 |
| Keystones gated | 735 | 736 | **734** |
| Keystone recipes replaced | 0 | 7 and the cell housing | 6 |
| Water Wheel unlock recipe | 8 planks + 1 shaft | 8 tarred planks + 1 bushed hub | 8 tarred planks + 1 bushed hub |

Between the first draft and the revision only two unlocks change (`create:basin` and
`mysticalagriculture:infusion_pedestal` leave stage 1 and are no keystone anywhere); every other
keystone keeps its stage. The three combo recipes change no depth and no stage. Pack items count what
milestones deliver, not the keystones' own recipes; the table of raw costs above covers those.

The check bites: with the bushed hub made from a `create:mechanical_press` (a First automation
unlock), the generator stops with `tutorial water_power: create:water_wheel needs
create:mechanical_press of the later milestone first_automation; reorder the tutorial file`.

## Testing

| Check | How |
|---|---|
| Each material and part recipe runs | GameTest per recipe on the formed machine, in the style of `ComponentRecipeGameTests` |
| The Smelter and Alloy Furnace kilns run on fireboxes with no FE in the world (no stage 1 deadlock) | GameTest: wood tar and gunmetal with fireboxes only |
| The Assembler forms with each drive block, and stops without fuel or power | GameTests: firebox with and without coal, FE port, kinetic port below and above 32 RPM |
| No part for another mod needs Create | GameTest: thermopile, crusher jaw, crystal detector and waxed wire on a firebox Assembler in a world without Create blocks placed |
| A combo recipe is optional | GameTest per combo: the base recipe still runs without the combo input; the combo gives its higher count |
| The fluid fields round-trip | unit test of the `MachineRecipe` codec and stream codec with and without fluids |
| A replacement is the only recipe of its keystone | recipe dump: one recipe per original id, with the Arffornia input |
| The milestone lock wraps the replacement | after docs#149: datapack test with the Water Wheel gate `tutorial/water_power` |
| Stage 1 completable | `make progression-generate` and `make progression-check` on a dump taken after the mod ships: verdict `clean`, 0 errors |
| Items on the model | A new `assembler` scene for `make scene SCENE=assembler` (Mods client harness; `make playthrough` only replays the tutorials), screenshots: a running Assembler recipe shows its input and result on the locators, mirrored and not; idle shows nothing |
| Readable | Ponder scene per machine; the `ux-evaluator` says from screenshots what the player does next |

## Open questions

| # | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Do the new parts get a **hand recipe** too (026 rule N3)? | A. No: Assembler only; it is ungated and buildable from vanilla items right after the tutorial. B. Yes, at twice the cost | **A.** The Assembler is the point of the chain. Completability holds without a hand route (proof above). Tradeoff: one more multiblock before the Water Wheel |
| Q2 | Is **gunmetal** at First electricity too costly? It needs an Alloy Furnace with three kilns | A. Keep: the first three-metal alloy is a real step. B. Make it in the Smelter from a pre-mixed dust | **A** for the playtest, B if the first playtest shows a wall at milestone 4 |
| Q3 | ~~Kinetic port against the "FE only" rule?~~ | | **Resolved 2026-12-09** by the owner principle: rotation is one of several sources, not an exception. The kinetic port stays optional on the Smelter, kilns and Assembler |
| Q4 | ~~Firebox at the Smelter and kilns to break the gunmetal and FE cycle?~~ | | **Resolved 2026-12-09**: yes, as the neutral source of the Smelter, kilns and Assembler, the only Arffornia coal block, never a gate. See [Q4 resolved](#q4-resolved-the-firebox-is-the-neutral-source) |
| Q5 | Does the **tutorial** show the Assembler? | A. One more tutorial step after the Smelter: place the Assembler's last block. B. No; the Water power milestone's guide page teaches it | **B** for now: the tutorial is long already; revisit after the first playtest |
| Q6 | **Honeycomb** for the waxed wire needs a bee nest and a campfire | A. Keep. B. Also accept slime balls (`c:slimeballs`) as the coating | **A**, check in playtest that a nest is found within stage 1 |
| Q7 | The tutorial milestone unlocks the **Create hand crank**, a hand tool that principle 4 would leave open | A. Keep: the tutorial needs a "deliver, unlock, use" step and every player clears it inside the tutorial, so it costs no tedium. B. Open the crank and let the tutorial unlock the Water Wheel again, dropping the Water power micro-milestone (back to 6 stage 1 milestones) | **A**: B undoes the micro-milestone decided on 2026-12-09 and puts the Smelter and Assembler inside the tutorial |
| Q8 | **Open, for Brian.** The Assembler at **5 x 2 x 4** (height 3 to 4 on 2026-12-19, stacks only) with the port positions of the sketch (input top front west, output floor front east, fluid back east, drive back west)? The owner allowed widening and asked for the real item on the line (2026-12-16); the exact footprint waits for the v3 renders. The v2/v3 loop also changed the accepted process sheet (log 2026-12-16): one walking beam instead of two, a tar bath without a wax pot, a swing arm onto an out slot instead of a chute, a steam engine housing on the firebox, an open front; this question covers them too | A. 5 x 2 x 4 as sketched. B. 4 x 2 x 4, two parts in flight | **A.** Five stops read as a chain and show two or three parts at once; the renders in Arffornia_Assets (`feat/assembler-c3-model`) show it |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Issue |
|---|---|---|---|---|
| 1 | The twelve items (wood tar fluid included), Smelter and Alloy Furnace recipes, fluid fields in `MachineRecipe`, Smelter fluid output port, the `firebox` block, accepted by the Smelter and each Alloy Furnace kiln at the energy port position (Q4 resolved, log 2026-12-09), the coke crucible steel combo | Mods | Items and fluid registered with en and fr names; the Smelter recipes and gunmetal run on fireboxes with no FE source; codec round-trip test; one GameTest per material recipe and per combo | [Mods#206](https://github.com/Arffornia/Arffornia_Mods/issues/206) |
| 2 | The Assembler at 5 x 2 x 4 (rework of the 3 x 2 x 3 already in Mods: structure in `MultiblockStructureProvider`, Ponder schematic and scene, `AssemblerGameTests` offsets, `MultiblockMachineRenderer` instead of `BuiltBlocksRenderer`; an Assembler formed at 3 x 2 x 3 in a world: on first tick after load the master block `arffornia:assembler` re-checks the structure against the new pattern and calls `disassemble` when it no longer matches; its blocks stay, and its items drop as on any unform (`MachineBlock.onRemove`) while the wood tar in its tank is lost: the guide and the release notes say so) with the items on the model: controller, kinetic input port (also accepted at the Smelter and kiln energy port positions), the firebox (from item 1) at the drive port, multiblock, menu, JEI category, Ponder, part recipes and the two Assembler combos | Mods | Forms with each drive block; GameTests per drive, per part recipe and per combo; no non-Create part needs Create; guide page en and fr | [Mods#207](https://github.com/Arffornia/Arffornia_Mods/issues/207) |
| 3 | Stage 1 keystone replacements, the Water power milestone, the tutorial's hand crank | Mods, docs | 6 replacements at the original ids (no 1k cell or cell housing replacement); basin and infusion pedestal not locked; dump shows one recipe per id; tutorial file moved to `017-progression-model/`; generator verdict `clean` on a new dump | [Mods#208](https://github.com/Arffornia/Arffornia_Mods/issues/208) |
| 4 | Models and textures: Assembler with firebox and kinetic variants, 12 item icons, tar fluid and bucket | Assets | Storyboard first; evaluator score 6/10 or more (Brian's bar for this base) | [Assets#26](https://github.com/Arffornia/Arffornia_Assets/issues/26) |
| 5 | `recipe_graph.py` maps `arffornia:machine` to its `machine` field | docs | Unit test: an Assembler recipe needs `assembler_controller` | [docs#155](https://github.com/Arffornia/docs/issues/155) |

Order: 1, then 2 and 4 in parallel, then 3 (it needs the items in a dump). The locked-recipes plan
(docs#149) is independent and lands the wrapper; item 3 needs it only for the in-game lock.
