# 031 · Machine lineages

| | |
|---|---|
| **Status** | Proposed, for the owner's reaction. No code or recipe follows from this page yet |
| **Part of** | [031 machine catalogue](../031-machine-catalogue.md). Machines, stages and component numbers (C1 to C22) come from it unless marked otherwise |
| **Rests on** | [022](../022-spectacular-multiblocks.md) variable-size machines · [028](../028-first-arffornia-materials.md) Assembler · [demo journey](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md) · [decision log](../../decisions/log.md) |

## Summary

A lineage is a line of machines across the stages. A later, bigger machine descends from an earlier one, and the player
sees it. It is not an upgrade card, a tier or a faster copy.

There are **four lines**: Fire, Force, Liquids and Beam. The Particle Accelerator is the last member of the Beam line.
Build two descendants first, both after the private demo: the **Forge Press**, then the **Tunnel Kiln**.

**Idea** marks what is in no spec today. Everything else is in the catalogue or already in the mod.

## Rules of a line

| # | Rule |
|---|---|
| L1 | A descendant does a **new kind of work**. It never runs a recipe of its parent, faster or not |
| L2 | It is built with **parts made in its parent**. It never consumes the parent machine |
| L3 | It keeps **one visible sign** of its parent, readable from the front at ten blocks. The sign goes in the model brief |
| L4 | The parent **keeps its own work** and all its recipes, and still feeds the descendant |
| L5 | A descendant opens with its stage, like every Arffornia machine. The line adds no lock |

## The four lines

```mermaid
flowchart LR
  subgraph Fire
    SM["Smelter<br/>stage 1"] --> AF["Alloy Furnace<br/>stage 1"] --> TK["Tunnel Kiln<br/>stage 3"]
  end
  subgraph Force
    AS["Assembler<br/>stage 1"] --> FP["Forge Press<br/>stage 2"]
  end
  subgraph Liquids
    RV["Reaction Vat<br/>stage 2"] --> ST["Settling Tank<br/>stage 3"]
  end
  subgraph Beam
    EB["Engraving Bench<br/>stage 3"] --> HF["Heliostat Field<br/>stage 6"] --> PA["Particle Accelerator<br/>stages 8 to 11"]
  end
```

### Fire: from one kiln to a street of fire

| Machine | Stage | New work | What it takes from its parent | The parent afterwards |
|---|---|---|---|---|
| **Smelter** | 1, in the mod | Opens the line: heats one charge (tar, steel, galena) | | |
| **Alloy Furnace** | 1, in the mod | Joins two or three molten metals | Two to four brick kilns, each with a Smelter Controller on its front, joined by channels | The Smelter still makes tar, steel and galena. The kilns are extra ones |
| **Tunnel Kiln** | 3 proposed ([Q6](../031-machine-catalogue.md#decisions-needed)); 022 says 5 | Fires objects that must keep their shape: insulators, refractories, lens blanks | **Idea:** each segment is a slice of the Smelter's stepped brick vault, with its fire door and straight chimney at the entry | The Alloy Furnace keeps every alloy |

The Tunnel Kiln fires more pieces when it is longer, up to 24 segments. That is its size rule in 022, not the reason to
build it. It takes no Smelter recipe.

### Force: from the hammer to the great wheel

| Machine | Stage | New work | What it takes from its parent | The parent afterwards |
|---|---|---|---|---|
| **Assembler** | 1, in the mod | Opens the line: joins several light inputs into one part | | |
| **Forge Press** | 2, specified | Forms one heavy piece under great force: forged axle, soft iron ring | Two steel gears, two bushed hubs and a crusher jaw, all made in the Assembler. On the picked model they are the gear drive, the shaft bearings and the die | It keeps all its recipes, the stage 2 and 3 basics included, and assembles what the press forges |

### Liquids: from the bell to the great basin

| Machine | Stage | New work | What it takes from its parent | The parent afterwards |
|---|---|---|---|---|
| **Reaction Vat** | 2, specified | Opens the line: cooks and mixes, so matter changes | | |
| **Settling Tank** | 3, in the mod as a test machine | Separates by weight and rest: clear liquid above, solids below | The copper casing both use in the [slice plan](https://github.com/Arffornia/docs/blob/main/docs/exec-plans/active/playable-slice.md). **Idea:** the vat's brass tap and stone trough at the outlet | The vat makes the brine that the tank clears |

This is the thinnest line. The tank is optional: no component needs it.

### Beam: from the lens to the ring

| Machine | Stage | New work | What it takes from its parent | The parent afterwards |
|---|---|---|---|---|
| **Engraving Bench** | 3, direction | Opens the line: grinds lenses, engraves signal plates | | |
| **Heliostat Field** | 6, in the mod as a test machine | Aims sunlight from up to 48 mirrors at one point to make steam | **Idea:** one ground lens (C19) in the receiver. The bench's round lens holder, a disc in a fork, carries each mirror | The bench keeps lenses, plates and gems |
| **Particle Accelerator** | 8 to 11, mechanics in the mod | Bends a beam of matter around a ring and collides it, for exotic products | **Idea:** a pylon is a mirror post whose disc became a ring, crafted from one mirror. Etched signal plates (C3) go in the detectors | The field still makes steam. The bench makes the detectors' plates |

The gesture is inherited too. The player places posts freely, links them with the Wrench and keeps their line of sight
clear, first with mirrors, then with pylons. Spec 022 already calls the field the dress rehearsal for the pylons.
From stage 8 to 11 the ring grows and gains one new detector per stage. It stays the same machine.

The bench to field link is the weakest of the page. None of the three has a final model, so the shared fork costs
nothing if it is in the first brief.

## Machines in no line

| Machine | Why |
|---|---|
| Space Elevator | It delivers, it does not produce. It already grows with the stages |
| Steam Turbine | It turns any `c:steam` into FE, whatever made it |
| Firebox, energy, rotation and fluid ports | Shared blocks, the same on every machine |
| Spec 003 list (Refinery, Manufacturer, Blender, Quantum Encoder, Converter) | Superseded by 031. A line does not bring them back |

There is no magic line. Magic enters as an ingredient or a drive (spec 029).

**Stations are not descendants.** Spec 031 adds blocks to a machine later, such as the steam hammer head on the press at
stage 6. They add recipes and no speed. The owner dislikes upgrade cards, so he should confirm that he accepts them.

## What to build first

| Order | Descendant | Why | Before it starts |
|---|---|---|---|
| 1 | **Forge Press** | Its parent is in the game, its look is picked (the great wheel, owner, 2026-12-23) and a second model version exists. The inherited parts are already visible, so it proves the idea of a line cheaply | Give the forged axle a use. Align its card with the picked model |
| 2 | **Tunnel Kiln** | Its mechanics are in the mod, so the work is a model, recipes and a neutral drive. It gives the game its first three-member line | Settle its stage. Add the firebox at the entry: it takes FE only today |

**Idea:** the kiln cars run on forged axles. This gives the axle its missing use (a blocker of
[docs#184](https://github.com/Arffornia/docs/pull/184)) and links the two builds.

The other descendants wait. The Settling Tank is optional, and the Beam line starts paying at stage 6, past the demo's
last stage.

## The five evenings of the private demo

Neither build delays them, on three conditions.

| Check | Result |
|---|---|
| Machines used in evenings 1 to 5 | Space Elevator, Smelter, Assembler, Alloy Furnace. All work today |
| Milestones and modules | None of the 43 milestones or 3 modules asks for a descendant. The basics have Assembler recipes ([Mods#243](https://github.com/Arffornia/Arffornia_Mods/pull/243)) |
| Stage reached | Stage 3 opens at the end of evening 5, so the Tunnel Kiln could not be used before |
| Already decided | The press and the vat come after the demo (log 2026-12-22) |

1. No mod code for a descendant before the demo. Only the press model may go on.
2. The stage 2 and 3 basics keep their Assembler recipes. A descendant gets new parts, not these.
3. Demo work goes first for review slots and for the one shared game client.

## Conflicts to settle in 031

| Conflict | Proposal |
|---|---|
| The 031 card gives the press four stations (hearth, rolls, press, quench). The picked model is a boiler, a flywheel and a lying knee | Rewrite the card from the model. The axle and ring must be possible on it |
| 031 [Q3](../031-machine-catalogue.md#decisions-needed) moves the machine core pack to the press and the growth matrix to the vat. Both have had an Assembler recipe since Mods#243 | Leave them in the Assembler (L1, L4) |
| The slice plan puts a leather seal from the vat in the press controller. The 031 cost does not | Keep the 031 cost, so the press does not wait for the vat |

## Questions for the owner

| # | Question | Recommendation |
|---|---|---|
| L-Q1 | Does the accelerator descend from the sun mirrors, and they from the lens bench? | Yes |
| L-Q2 | Tunnel Kiln at stage 3 or stage 5? | Stage 3: insulators are first needed there |
| L-Q3 | Are blocks added to a machine for a new kind of work acceptable, or too close to upgrade cards? | Accept them, with no speed and always visible on the machine |
