# 028 · First Arffornia materials and the Assembler

| | |
|---|---|
| **Status** | Proposed. Agent design under the owner's autonomy grant of 2026-12-09 ("6 or 7 out of 10 is enough: it tests the concept"). Brian validates it in game |
| **Milestone** | M3 · Gameplay foundations; board 4, Jalon Bêta 2 |
| **Repos** | Arffornia_Mods (items, fluid, Assembler, recipes), Arffornia_Assets (models, textures), docs (generator data) |
| **Related** | [017](017-progression-model/spec.md) (stages, keystones) · [generator](017-progression-model/generator.md) · [026](026-noyau-stage-1.md) (stage 1 parts and module) · [025](025-space-elevator-and-builder.md) · locked-recipes plan ([docs#149](https://github.com/Arffornia/docs/pull/149), [docs#69](https://github.com/Arffornia/docs/issues/69)) · milestone lock [Mods#180](https://github.com/Arffornia/Arffornia_Mods/pull/180) · [proof data](028-first-arffornia-materials/recipes.jsonl) |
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
3. **The Assembler**: a 3 x 2 x 3 multiblock. A coal firebox drives it at first; a Create shaft
   replaces the firebox once the player has a Water Wheel.
4. **Seven keystone recipes replaced**, the Water Wheel first. A new micro-milestone, Water power,
   unlocks the Water Wheel just after the tutorial.

The generator and checker run on this data: stage 1 stays completable (358 of 358 milestones ok,
verdict `clean`) and costs 1,337 pack items instead of 1,317.

## Goals

- Replace the inputs of stage 1 keystones with Arffornia items, so the chain goes through
  Arffornia machines (Brian, 2026-12-09).
- Every material is a named, real technology that improves on the one before. No tiers, no "basic
  / advanced" names.
- Use the machines that exist: Smelter, Alloy Furnace (kilns), and one new machine, the Assembler.
- The Assembler runs on coal from stage 1 and takes Create rotation later, without forcing Create on
  anyone (decision 2026-12-08: "no mod is forced on everyone"; the exception is logged 2026-12-09).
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
| 8 | `waxed_wire` | Waxed wire | Fil ciré | Copper wire wound in thread and soaked in beeswax: the first insulated wire | **Assembler**: 1 copper ingot + 1 string + 1 honeycomb → 4, 200 t | ME storage cell 1k: the copper ingot. Thermopile, crystal detector |
| 9 | `thermopile` | Thermopile | Thermopile | Copper and iron junctions in a gunmetal case. Makes current from heat | **Assembler**: 2 waxed wire + 1 iron ingot + 1 gunmetal ingot → 1, 200 t | Heat generator: the 2 copper ingots |
| 10 | `crusher_jaw` | Crusher jaw | Mâchoire de concasseur | A crucible steel jaw on a gunmetal pivot. Crushes ore without wearing | **Assembler**: 2 crucible steel ingots + 1 gunmetal ingot → 1, 200 t | Enrichment chamber: the 2 iron ingots |
| 11 | `galena_crystal` | Galena crystal | Cristal de galène | Lead sulfide grown from lead and sulfur | **Smelter**: 1 lead ingot (`c:ingots/lead`, Mekanism) + 1 gunpowder → 1, 200 t | via crystal detector |
| 12 | `crystal_detector` | Crystal detector | Détecteur à galène | A galena crystal touched by a fine wire, in a gunmetal holder. Lets current pass one way | **Assembler**: 1 galena crystal + 1 waxed wire + 1 gunmetal ingot → 1, 200 t | ME Drive: the empty middle slot |

Energy: every recipe above carries `energy: 2000` (10 FE per tick), used when the machine runs on
FE. In stage 1 no FE source exists before the heat generator, which needs gunmetal, so every machine
of this spec also takes the coal firebox ("Power" below): the Assembler at its drive port, the Smelter
and each Alloy Furnace kiln at their energy port position. The checker does not model power; this
rule is what keeps the chain open in game. Times follow the "no buff over vanilla" rule (2026-12-08): 200 ticks, the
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
swap it at any time; the structure re-forms with the Wrench.

| Drive block | When | How it powers a craft | Rule |
|---|---|---|---|
| `arffornia:firebox` (new) | from stage 1 | burns any furnace fuel at the vanilla rate while a craft runs: 1 coal = 1,600 ticks = 8 crafts of 200 ticks. The fire shows through the door, smoke leaves the chimney | the vanilla furnace, no buff |
| `arffornia:energy_input_port` (exists) | any time | the recipe's `energy` in FE, as the Smelter. Stage 1 recipes: 2,000 FE per craft (10 FE/t) | decision 2026-12-08: FE from any source |
| `arffornia:kinetic_input_port` (new) | after Water power: it needs a steel gear | a Create shaft at 32 RPM or more; stress impact 4 SU per RPM (128 SU at 32 RPM: half of one Water Wheel's 256 SU). Same craft time, no fuel | an exception to the 2026-12-08 "FE only, rotation through a converter" rule, asked by Brian on 2026-12-09 and logged. The Assembler's outputs are not Create-only, so a player without Create keeps the firebox or FE |

So the upgrade to Create power is **free power, not speed**: the time stays the furnace's (no buff,
2026-12-08), and the coal is saved. A player who dislikes Create keeps the firebox, then FE.

### Structure, sketch

Three wide, two deep, three high. Front row faces the player.

```text
Layer 1 (floor)     Layer 2               Layer 3 (top)
C C C               I K O    (front)      R R R
C C C               D F C    (back)       R R R
```

| Letter | Block | Count |
|---|---|---|
| C | `arffornia:machine_casing` | 7 |
| K | `arffornia:assembler_controller` (new) | 1 |
| I, O | `arffornia:item_input_port`, `arffornia:item_output_port` | 1 + 1 |
| F | `arffornia:fluid_input_port` (exists) | 1 |
| D | drive port: firebox, energy input port, or kinetic input port | 1 |
| R | `minecraft:iron_bars`, the frame of the overhead line shaft | 6 |

Process visible from outside (art direction 2026-11-08): the formed model shows an overhead line
shaft with belts to three stations, left to right: a tar dip tank, a press head that rivets, and a
bench where the part slides to the output chute. The drive end shows the firebox glow and a short
chimney, or the Create shaft coupling. The model and textures are an Assets issue; the "process
storyboard first" lesson (agent-kit#21) applies.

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
| `ae2:item_storage_cell_1k` | First storage network | `ae2:network/cells/item_storage_cell_1k` | `aba / bcb / ded`: waxed wire in place of copper |
| (`ae2:item_cell_housing`, not a keystone) | none | `ae2:network/cells/item_cell_housing` | `aba / b b / cdc`: waxed wire in place of copper. AE2's second route to the 1k cell is housing + 1k component (`item_storage_cell_1k_storage`); without this the cell needs no Arffornia part |

Not replaced, milestone lock only: `create:basin`, the AE2 cores, inscriber, cable, terminal, the 1k
component, the Mekanism infuser and steel casing, the Mystical Agriculture altar and pedestal. The
Green thumb milestone is magic, which waits for the trajectory session.

## How it plugs in

| Piece | Today | With this spec |
|---|---|---|
| Recipe dump (Mods#59) | Every recipe with its JSON | Carries the replacements once the mod ships them, under the original ids. Until then, [`recipes.jsonl`](028-first-arffornia-materials/recipes.jsonl) holds them in dump format for `compact --recipes` (`RECIPES=`) |
| Compact graph (`recipe_graph.py`) | Guesses a machine from the recipe type name; `arffornia:machine` would map to `machine_casing` | Map `arffornia:machine` to its `machine` field (`assembler` → `assembler_controller`, `smelter` → `smelter_controller`, `alloy_furnace` → `alloy_crucible`). The proof data gives each machine its own type until then |
| Generator (`progression_gen.py`) | `gate_mode: machine`, a Crafter recipe that copies the shallowest original's inputs | The locked-recipes plan (docs#149, D1 option (c)): wrap the original verbatim. A wrapped body with an `arffornia:` input is emitted as **`gate_mode: ingredient`** (an Arffornia input plus the milestone lock); one without, `crafting`. No new generator input: the replacement is the original in the dump |
| Tutorial file | 6 milestones, `first_power` unlocks the Water Wheel | The 7 milestones of [`stage1-tutorial.json`](028-first-arffornia-materials/stage1-tutorial.json); it moves to `017-progression-model/` when the mod ships the items, since the generator refuses unknown items |
| Milestone lock (Mods#180) | `arffornia:staged` wraps a crafting recipe, gate `arffornia:milestone/<key>` | Unchanged. The Water Wheel's gate becomes `arffornia:milestone/tutorial/water_power` |
| Stage gate | `MachineRecipe.stage` | Unset for these recipes; stage 1 is open |
| Mod tutorial | `new_player` step `use_unlock`: make a Water Wheel in the Crafter | Make a hand crank at the crafting table; `arffornia_tutorial_milestone/tutorial/first_power.json` unlocks `create:hand_crank` |

## Proof: generator and checker

Same full-pack dump of 29 Nov 2026 (35,636 recipes) and parameters as the generator's sample runs,
with the Relay Core and Matrix Core of Mods#201 as overrides in both runs. "After" adds the 18 new
items and blocks to `items.jsonl`, the 28 recipe lines of [`recipes.jsonl`](028-first-arffornia-materials/recipes.jsonl)
(new recipes, the 7 replacements and the cell housing, the two flagships, three blocks the dump predates), and the new
tutorial file.

```sh
cat $DUMP/items.jsonl docs/specs/028-first-arffornia-materials/items.jsonl > $NEW/items.jsonl   # recipes.jsonl, tags.json linked
python3 -B scripts/recipe_graph.py compact $NEW -o graph.json --recipes docs/specs/028-first-arffornia-materials/recipes.jsonl
python3 -B scripts/progression_gen.py graph.json ... --tutorial docs/specs/028-first-arffornia-materials/stage1-tutorial.json --basics docs/specs/017-progression-model/basics.json
python3 -B scripts/progression_check.py proposal.json --graph graph.json
```

| | Before | After |
|---|---|---|
| Milestones; badges ok / warning / error | 356; 356 / 0 / 0 | 358; 358 / 0 / 0 |
| Completability (checker) | 356 ok | 358 ok, 0 error |
| Generator verdict | clean | clean |
| Stage 1 milestones | 6 | 7 |
| Stage 1 pack items delivered | 1,317 | 1,337 |
| Stage 1 Noyau module | 32 Seed Cores | 32 Seed Cores |
| Stages 2, 3 pack items | 7,001; 16,045 | 6,736; 16,045 |
| Keystones gated | 744 | 745 (the hand crank) |
| Water Wheel unlock recipe | 8 planks + 1 shaft | 8 tarred planks + 1 bushed hub |

Milestones: +6 and -4, not +2 in place. Water power is the only new stage 1 milestone. The heat
generator and enrichment chamber replacements change depths inside the Mekanism graph, so the
generator regroups 13 Mekanism and Just Dire Things keystones: 5 milestones appear
(`mekanism/electrolytic_core`, `laser`, `laser_amplifier`, `elite_logistical_transporter`,
`justdirethings/gooblock_tier4`) and 4 disappear (`mekanism/elite_pressurized_tube`, `pigment_mixer`,
`pressurized_reaction_chamber`, `teleportation_core`). The keystone set gains only the hand crank,
and every milestone stays ok. Pack items count what milestones deliver, not the keystones'
own recipes; the table of raw costs above covers those.

The check bites: with the bushed hub made from a `create:mechanical_press` (a First automation
unlock), the generator stops with `tutorial water_power: create:water_wheel needs
create:mechanical_press of the later milestone first_automation; reorder the tutorial file`.

## Testing

| Check | How |
|---|---|
| Each material and part recipe runs | GameTest per recipe on the formed machine, in the style of `ComponentRecipeGameTests` |
| The Smelter and Alloy Furnace kilns run on fireboxes with no FE in the world (no stage 1 deadlock) | GameTest: wood tar and gunmetal with fireboxes only |
| The Assembler forms with each drive block, and stops without fuel or power | GameTests: firebox with and without coal, FE port, kinetic port below and above 32 RPM |
| The fluid fields round-trip | unit test of the `MachineRecipe` codec and stream codec with and without fluids |
| A replacement is the only recipe of its keystone | recipe dump: one recipe per original id, with the Arffornia input |
| The milestone lock wraps the replacement | after docs#149: datapack test with the Water Wheel gate `tutorial/water_power` |
| Stage 1 completable | `make progression-generate` and `make progression-check` on a dump taken after the mod ships: verdict `clean`, 0 errors |
| Readable | Ponder scene per machine; the `ux-evaluator` says from screenshots what the player does next |

## Open questions

| # | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Do the new parts get a **hand recipe** too (026 rule N3)? | A. No: Assembler only; it is ungated and buildable from vanilla items right after the tutorial. B. Yes, at twice the cost | **A.** The Assembler is the point of the chain. Completability holds without a hand route (proof above). Tradeoff: one more multiblock before the Water Wheel |
| Q2 | Is **gunmetal** at First electricity too costly? It needs an Alloy Furnace with three kilns | A. Keep: the first three-metal alloy is a real step. B. Make it in the Smelter from a pre-mixed dust | **A** for the playtest, B if the first playtest shows a wall at milestone 4 |
| Q3 | The kinetic port takes **Create rotation directly**, against the 2026-12-08 rule "FE only, rotation through a converter". The Assembler's outputs are not Create-only | A. Kinetic port as designed. B. A converter block instead | **A**: Brian asked for "upgraded with Create power" on 2026-12-09; the exception is in the decision log. B stays possible if the converter exists before the Assembler ships |
| Q4 | Is the **firebox** at the energy port position of the Smelter and of each Alloy Furnace kiln the right fix for stage 1 power? Without a fix gunmetal needs FE and FE needs the heat generator, which needs gunmetal. Option A departs from the 2026-12-08 rules "Arffornia machines take FE only" and "generic Arffornia machines take FE", which the 2026-12-09 exception covers only for the Assembler | A. Yes, as designed above. B. Stage 1 recipes of the Smelter and kilns take no energy. C. An Arffornia coal boiler feeding the existing Steam Turbine | **A**: one block, the story stays coal before electricity, and the kilns are Smelter units with the same port. C is the later, bigger step |
| Q5 | Does the **tutorial** show the Assembler? | A. One more tutorial step after the Smelter: place the Assembler's last block. B. No; the Water power milestone's guide page teaches it | **B** for now: the tutorial is long already; revisit after the first playtest |
| Q6 | **Honeycomb** for the waxed wire needs a bee nest and a campfire | A. Keep. B. Also accept slime balls (`c:slimeballs`) as the coating | **A**, check in playtest that a nest is found within stage 1 |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Issue |
|---|---|---|---|---|
| 1 | The twelve items (wood tar fluid included), Smelter and Alloy Furnace recipes, fluid fields in `MachineRecipe`, Smelter fluid output port, the `firebox` block, accepted by the Smelter and each Alloy Furnace kiln at the energy port position (Q4; option A until Brian answers, which also needs a log row) | Mods | Items and fluid registered with en and fr names; the Smelter recipes and gunmetal run on fireboxes with no FE source; codec round-trip test; one GameTest per material recipe | [Mods#206](https://github.com/Arffornia/Arffornia_Mods/issues/206) |
| 2 | The Assembler: controller, kinetic input port, the firebox (from item 1) at the drive port, multiblock, menu, JEI category, Ponder, part recipes | Mods | Forms with each drive block; GameTests per drive and per part recipe; guide page en and fr | [Mods#207](https://github.com/Arffornia/Arffornia_Mods/issues/207) |
| 3 | Stage 1 keystone replacements, the Water power milestone, the tutorial's hand crank | Mods, docs | 7 replacements at the original ids; dump shows one recipe per id; tutorial file moved to `017-progression-model/`; generator verdict `clean` on a new dump | [Mods#208](https://github.com/Arffornia/Arffornia_Mods/issues/208) |
| 4 | Models and textures: Assembler with firebox and kinetic variants, 12 item icons, tar fluid and bucket | Assets | Storyboard first; evaluator score 6/10 or more (Brian's bar for this base) | [Assets#26](https://github.com/Arffornia/Arffornia_Assets/issues/26) |
| 5 | `recipe_graph.py` maps `arffornia:machine` to its `machine` field | docs | Unit test: an Assembler recipe needs `assembler_controller` | [docs#155](https://github.com/Arffornia/docs/issues/155) |

Order: 1, then 2 and 4 in parallel, then 3 (it needs the items in a dump). The locked-recipes plan
(docs#149) is independent and lands the wrapper; item 3 needs it only for the in-game lock.
