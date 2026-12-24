# 038 · Bell Vat and Great Wheel Press

| | |
|---|---|
| **Status** | Accepted for the roles, by the orchestrator under the owner's delegation, reversible ([decision log](../decisions/log.md), 2026-12-24). The numbers below are agent proposals, checked by script, never played. The owner accepted the two models on 2026-12-24 |
| **Milestone** | M3 · Gameplay foundations. **No mod code before the private beta** (decision log, 2026-12-22) |
| **Repos** | Arffornia_Mods (machines, recipes, tests), Arffornia_Assets (exports), docs (this page, catalogue) |
| **Related** | [028](028-first-arffornia-materials.md) Assembler and drives · [029](029-cross-mod-alternatives.md) recipe rules · [playable slice](../exec-plans/active/playable-slice.md) D3, D7 |
| **Data** | [`recipes.jsonl`](038-bell-and-great-wheel/recipes.jsonl), [`items.jsonl`](038-bell-and-great-wheel/items.jsonl), [`machines.json`](038-bell-and-great-wheel/machines.json) |

## Which text wins

This page wins for the role, products, recipes and structure of these two machines.

| Text | What changes |
|---|---|
| Decision log, 2026-12-21, D3 and D7 | Stands for the vessel. For the press, "horizontal toggle press" is replaced by the crank press of the accepted model |
| [Playable slice](../exec-plans/active/playable-slice.md) | Its rows on the two machines, their products and the tanned leather seal are replaced by this page |
| Spec 031, machine catalogue ([docs#184](https://github.com/Arffornia/docs/pull/184), not merged) | Its cards M4 Forge Press and M5 Reaction Vat, and their products (axle, mill scale, vinegar, nutrient jar, tincture), are not used |

## Rules both machines follow

- One craft unit is 200 ticks and 2,000 FE, like every Smelter and Assembler recipe. One coal burns 1,600 ticks, so it pays 8 units.
- Every drive runs at the same speed. Each machine runs on its firebox alone, so no base recipe needs another mod's power.
- Their energy port is **Low** voltage ([034](034-voltage-tiers.md)), as on the Assembler: every recipe here draws 10 FE per tick.
- Every product has a consumer that works without an optional mod, or it does not ship.
- The controllers are always craftable. Their stage 1 parts are the gate, and neither machine has a milestone of its own.

## Bell Vat

*Cuve à cloche*, `arffornia:bell_vat`, stage 2. A closed steam digester whose copper bell lifts to boil brine down in the open pan.

### Recipes

| Recipe | Items | Water | Result | Time | FE, or coal |
|---|---|---|---|---|---|
| `animal_glue` | 4 `#c:bones` | 500 mB | 2 animal glue | 200 t | 2,000, 1/8 |
| `tannin` | 4 `#minecraft:logs` | 500 mB | 2 tannin | 200 t | 2,000, 1/8 |
| `salt` | 2 `minecraft:kelp` | 1,000 mB | 1 salt | 400 t | 4,000, 1/4 |
| `leather` | 4 `minecraft:rotten_flesh`, 1 tannin | 250 mB | 1 `minecraft:leather` | 200 t | 2,000, 1/8 |

**Brine.** Kelp boiled in water is the brine: seaweed salt is a real craft. Water alone cannot make salt. It would be
free, and `MachineRecipe` refuses a recipe with no item input. There is no brine fluid or bucket: the bath in the model shows it.

**Salt against Mekanism.** The vat must not be the best source:

| Source | Salt per minute | Cost of one salt |
|---|---|---|
| Bell Vat | 3 | 2 kelp, 1,000 mB of water, 4,000 FE or 1/4 coal |
| Mekanism salt block, dug | 4 per block | None, it lies in the world |
| Mekanism crystallizer, no upgrade | 6 | 150 mB of water through an evaporation tower, 32,000 FE |

The vat is slower than both. It does use less energy than the crystallizer. Matching that would cost 2 coal per salt on the
only route without Mekanism, so the gap is accepted. The crystallizer figures come from the recipe dump and
`machine-usage.toml` (400 J per tick, 2.5 J per FE); its 200 ticks per craft are Mekanism's usual base time, not measured.

### Use of every product

| Product | Consumer | Without it |
|---|---|---|
| Animal glue | 1 glue + 1 piston → 1 sticky piston. 4 string + 1 glue → 2 leads. Both on the crafting table, next to the slime recipes | Slime balls |
| Tannin | Leather in the vat: books, item frames and Ars Nouveau gear | Cows, rabbit hide |
| Salt | **Base recipe change**: `assembler/energy_lattice` takes 1 `#c:dusts/salt` more, the electrolyte of its pile | Mekanism salt, through the same tag |

`arffornia:salt` joins `#c:dusts/salt`. The checker rejected a glued Polymer Plate as an alternative: its gain was 0.71, so it
cost more than the base, and it spent no other mod's resource (029 X4). It is not planned.

### Structure

3 x 3 x 3, read from the ports of `tools/pix/machines/bell.mjs`. Rows go from front to back, and each row reads **right to
left** seen from the front, like `ASSEMBLER_LAYERS`.

```text
bottom  {"OHB", "FCI", "BBB"}
middle  {"TKT", "TTT", "TTB"}
top     {"TTT", "TTT", "TTB"}
```

| Key | Block | Count |
|---|---|---|
| K | `bell_vat_controller` | 1 |
| H | `firebox`, or `energy_input_port` as a heater | 1 |
| I | `item_input_port`, left | 1 |
| F | `fluid_input_port`, right, water only, 4,000 mB | 1 |
| O | `item_output_port`, front right | 1 |
| T | `settling_tank_casing` (16 copper and 2 machine casings make 16) | 15 |
| B | `minecraft:bricks`: hearth, boiler foot, chimney at the back left | 6 |
| C | `machine_casing` | 1 |

The model does not place the controller. The front of the middle layer is an agent choice, as on the Smelter.
Slots: 2 inputs, 1 output.

### Controller

| | | |
|---|---|---|
| gunmetal ingot | thermopile | gunmetal ingot |
| blister steel ingot | cauldron | blister steel ingot |
| blister steel ingot | redstone | blister steel ingot |

## Great Wheel Press

*Presse à grande roue*, `arffornia:great_wheel_press`, stage 2. A weighted wheel stores the force and a crank slide spends it in one blow.

### Recipes

| Recipe | Items | Result | Time | FE, or coal |
|---|---|---|---|---|
| `soft_iron_ring` | 2 `#c:ingots/iron` | 1 soft iron ring | 200 t | 2,000, 1/8 |
| `gramme_dynamo` | 1 soft iron ring, 4 waxed wire | 1 Gramme dynamo | 200 t | 2,000, 1/8 |

### Use of every product

| Product | Consumer |
|---|---|
| Soft iron ring | The Gramme dynamo |
| Gramme dynamo | **Base recipe change**: `assembler/machine_core_pack` takes 2 drive cores, 1 steel gear and 1 Gramme dynamo |

Today that pack takes 2 drive cores, 1 steel gear, 4 waxed wire and 2 iron. The wire and iron move into the dynamo, so its
**raw cost does not change**: the team pays two press crafts more. The Oritech alternative stays as it is.

### Drives

The block at the back left is the drive: `energy_input_port`, or `kinetic_input_port` with Create, at 32 RPM or more. The
firebox at the back right is always there. When neither rotation nor FE pays, it burns fuel and the machine still works:
this is what `MultiblockMachineBlockEntity.drawPower` already does. The base therefore never needs Create or an FE mod.

### Structure

4 wide, 3 deep, 3 high, read from the ports of `tools/pix/machines/press_wheel.mjs`. Same reading order.

```text
bottom  {"OCBB", "CCCC", "HBBD"}
middle  {"CCKC", "CCCC", "CBCC"}
top     {"CCCC", "ICCC", "CBCC"}
```

| Key | Block | Count |
|---|---|---|
| K | `great_wheel_press_controller` | 1 |
| D | `energy_input_port` or `kinetic_input_port`, back left | 1 |
| H | `firebox`, back right | 1 |
| I | `item_input_port`, top right | 1 |
| O | `item_output_port`, front right | 1 |
| B | `minecraft:bricks`: piers and chimney | 6 |
| C | `machine_casing` | 25 |

The place of the controller is an agent choice here too. Slots: 2 inputs, 1 output. No fluid port.

### Controller

| | | |
|---|---|---|
| crucible steel ingot | gunmetal ingot | crucible steel ingot |
| iron block | crusher jaw | iron block |
| crucible steel ingot | piston | crucible steel ingot |

The jaw is the die and comes from the Assembler, its parent machine. No tanned leather: the press does not wait for the vat.

## Cost for a team at stage 2

The module asks 41 Relay Cores, so 82 Energy Lattices and 82 Machine Core Packs. Milestone deliveries come on top.

| Machine | Work for the module | One machine | Fuel |
|---|---|---|---|
| Bell Vat | 82 salt, 164 kelp | 27 min | 21 coal |
| Great Wheel Press | 82 rings, 82 dynamos | 27 min | 21 coal |

Both run beside the Assembler, which needs 75 min for the same module ([demo journey](../game-design/demo/index.md)).

**Consequence to know.** *Crush It, Polish It* asks a lattice and a pack, so a team builds both machines before its first Create
delivery of stage 2. With Mekanism salt, only the press is needed.

## Checker result

Run on 2026-12-24 with `recipes.jsonl` over the committed dumps, the seven items and the salt tag added.

| Dump | Completable | Without alternatives | Alternative rules | Against the shipped recipes |
|---|---|---|---|---|
| Demo pack, pinned order | 43 of 43 | yes | 0 error, 1 warning | The same findings |
| Full pack, generated tree | 368 of 368 (369 of 369 before) | yes | 0 error, 24 warnings | The same findings. The gain of `energy_lattice_battery` goes from 1.27 to 1.28 |

**Why Mekanism milestones move on the full pack.** The main cause is the thermopile in the vat's controller, through the salt.
The generator keeps one route per item, the one with the fewest steps. For the thermopile that is the constantan recipe,
which it routes through the Enrichment Chamber, the Metallurgic Infuser and the Steel Casing. The vat, `arffornia:salt`, the Energy Lattice and the Relay Core inherit
them, and the lattice's salt adds the crystallizer route. The generator then pulls `chemical_crystallizer` (stage 5) and
`osmium_compressor` (stage 3) to stage 2, because "the stage 2 module needs it". The rest follows:

- `atomic_disassembler` waits for the compressor, so it goes from stage 5 to 4.
- `chemical_infuser` is regrouped under the `crusher` milestone. No unlock is lost: 740 before and after.
- `electrolytic_core` and `dynamic_tank` are one milestone whose name changes. This one also happens without the lattice's salt and
  without the thermopile: the two scores are nearly equal, 11.24 and 11.22.

No player is forced through Mekanism: with every Mekanism recipe removed, the vat, its salt and the lattice stay craftable,
through the thermopile made with iron. But the generated tree would open the crystallizer three stages too early.

Its `machine_core_pack_oritech` gain does not move, which confirms that the dynamo leaves the raw cost as it was.

`make check` does not read this draft: the shipped catalogue and dumps do not change until the mod ships.

## GameTests to write

`BellVatGameTests`:

- `bellVatFormsWithAFireboxAndWithAnEnergyInputPort`, `bellVatFormsTurnedAndMirrored`
- `bellVatMakesGlueFromBonesOnAFireboxWithoutMods`, and one test each for tannin, salt and leather
- `saltDrains1000mBAndTwoKelp`, `saltWaitsWithoutKelp`, `saltWaitsWithAnEmptyTank`
- `bellVatWithoutFuelHasNoEnergy`, `bellVatStopsWhenItsOutputIsFull`
- `bellVatTankRefusesWoodTar`
- `energyLatticeTakesArfforniaSalt`, `energyLatticeTakesMekanismSalt`
- `animalGlueMakesAStickyPistonAndLeads`
- `bellVatKeepsItsCraftOverASaveAndReload`, `breakingAPortTakesTheBellVatApart`

`GreatWheelPressGameTests`:

- `pressFormsWithAnEnergyPortAndWithAKineticPort`, `pressFormsTurnedAndMirrored`
- `pressRunsOnItsFireboxWithAnEmptyEnergyPort`
- `pressRunsAt32RpmAndBurnsNoFuel`, `pressUnder32RpmFallsBackToItsFirebox`
- `pressMakesARing`, `pressMakesADynamoFromARingAndWire`
- `machineCorePackTakesADynamoAndNoLooseWire`, `oritechCorePackStillRuns`
- `pressStopsWhenItsOutputIsFull`, `pressKeepsItsCraftOverASaveAndReload`, `breakingAPortTakesThePressApart`

## Building steps

After the private beta. The vat is finished and merged before the press starts. One PR per machine.

| # | Step | Done when |
|---|---|---|
| 1 | Bell export: `node tools/pix/geckolib.mjs bell --name bell_vat`, after the brick and pipe textures are redone | The model loads. An energy port can stand in the firebox's place (bone `drive_firebox`, absent today) |
| 2 | Bell machine: type, blocks, structure, tank, items, tag | It forms on every drive, turned and mirrored |
| 3 | Bell recipes, and the salt in the Energy Lattice | Its GameTests are green |
| 4 | Bell screen in the shared style, machine sheet, JEI, Ponder, guide, EN and FR | `mc-ui-check` at GUI scales 2 to 4, then a separate `ux-evaluator` |
| 5 | Move the vat's entry to `017-progression-model/machines.json`, new dumps | `make check` in docs |
| 6 | Press, steps 1 to 5 again: `node tools/pix/geckolib.mjs press_wheel --name great_wheel_press` | The same, and the kinetic gear is hidden when an energy port drives it |

Two things to settle on the way:

- The working clips last 8 s (vat) and 6 s (press), while a craft lasts 10 s or 20 s. Either the clip follows the craft, or the
  part shown must not promise one product per turn.
- The model of the press shows a flat plate coming out. It must become a ring or a dynamo, with the real item as on the Assembler.

## Not decided

- **The vat's controller, before step 3 ships.** With 2 copper blocks in place of the 2 gunmetal ingots and the thermopile, the
  crystallizer, the compressor and the disassembler keep their stages, and the full pack stays completable, 369 of 369. The
  controller then asks for no Arffornia part but blister steel. The other way is to keep the recipe and make the
  generator prefer a route without another mod. The demo pack was not run with the copper controller.
- Whether a team should meet both machines before its first Create delivery, or later. The beta will tell how long stage 2 feels.
- A Farmer's Delight or Ars Nouveau alternative in the vat. None is planned here.
