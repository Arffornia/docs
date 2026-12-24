# 025 · Space Elevator and Builder redesign

| | |
|---|---|
| **Status** | Implemented as of 2026-12-24, with another shape: a rocket with a quay and a launch post replaces the tower and its capsule (owner, 2026-12-23, [Mods#310](https://github.com/Arffornia/Arffornia_Mods/pull/310)). What is built is on the [mod page](../components/mod.md#space-elevator). Accepted. The owner answered all six questions on 2026-12-05 (see Decisions). Amended on 2026-12-08: big tower, three build phases, no Fabricator, G1 and G2 decided, futuristic pylon look (see [Amendment 2026-12-08](#amendment-2026-12-08)) · The Crafter Block is retired (owner decision 2026-12-09, [decisions log](../decisions/log.md)): its mentions below are historical |
| **Milestone** | M3 · Gameplay foundations |
| **Repos** | Arffornia_Mods (blocks, screens, delivery, Fabricator), Arffornia_Assets (models, animations), docs |
| **Related** | [023](023-tutorials.md) (D3, D9 and the follow-up that asks for this spec) · [ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md) (one completion path) · [017](017-progression-model/spec.md) (stages, Noyau module, rule 8) · [022](022-spectacular-multiblocks.md) (caps rule) · [002](002-machine-framework.md) (templates, part blocks, hologram) · [003](003-machine-tier-plan.md) (tier 1 "Space Elevator phase 1") · [018](018-ui-framework.md) (native screens) · [024](024-achievements-and-badges.md) (Elevator achievements) · Initiatives [#27](https://github.com/Arffornia/docs/issues/27), [#30](https://github.com/Arffornia/docs/issues/30) · Noyau stage 1 proposal, spec 026 ([docs#105](https://github.com/Arffornia/docs/pull/105)) |

## Summary

The Space Elevator and the Crafter Block are the two blocks left from the first mod versions.
They share one boxy model and one texture set, and they are expensive for a first hour:

| Today (Mods `main`) | Cost | Problem |
|---|---|---|
| Space Elevator: 2 blocks high, 70-slot inventory, **Launch** button, fireworks | 2 diamonds, 2 iron blocks, 3 iron ingots, 2 Sophisticated Storage iron chests: about 30 iron and 2 diamonds | A new player needs 20 to 40 minutes before they can deliver anything. The recipe depends on Sophisticated Storage. Any item can go in, so automation clogs it |
| Crafter Block: 2 blocks high, 9 inputs, 2 outputs, 12,000 FE buffer | 4 iron blocks, a blast furnace, a lava bucket, 2 crafting tables: about 44 iron | Every unlocked keystone (the water wheel of the first milestone included) is crafted here, so the first unlock costs 44 more iron. The generated recipes use 0 FE and 0 ticks, so the energy buffer is unused |

This spec proposes:

1. **A Space Elevator that unfolds from one cheap item** into a 3 x 3 launch pad with a capsule
   you can see filling, a launch you watch, and a mast that **grows one section per stage the team
   opens**. Its first recipe costs about 5 minutes of play: copper, a little iron, a chest, andesite
   alloy. No diamond, no Sophisticated Storage.
2. **Two bays.** The **capsule** takes the selected milestone's items and launches. The **Noyau
   port** takes the current stage's module items as a continuous feed, so late modules of millions
   of items can be delivered by pipes and belts.
3. **The Builder becomes the Fabricator.** The Builder of 023 D9 is the Crafter Block: no block
   named Builder exists. It is rebuilt as the **Fabricator**, a cheap, unpowered workbench with a
   visible gantry arm, where unlocked keystones and Arffornia parts are assembled, by hand or fed by
   ports.

Neither block is a scalable machine. The caps rule of 022 holds: fixed footprint, fixed ports, a
mast capped at the stage count.

![Space Elevator, side view](025-space-elevator-and-builder/elevator-side.light.svg#only-light)
![Space Elevator, side view](025-space-elevator-and-builder/elevator-side.dark.svg#only-dark)

## Goals

- **First delivery soon after the tour.** Target: the first real milestone is delivered within
  20 minutes after the tour, for a player who knows vanilla. Measured in playtests with the 023
  telemetry, from first join to first `milestone_delivered`.
- **One path.** A milestone completes only when a member selects it and launches its items from a
  Space Elevator ([ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md)).
  Nothing in this spec detects owning or crafting.
- **One Elevator per team is enough.** A second one is allowed, never needed.
- **Fit the art direction.** Readable process from outside, explicit ports per role, square
  Minecraft smoke, a model at the Create and Immersive Engineering level, made with the 3D
  pipeline of initiative #30.
- **Scale with the game.** Stage 1 is a hand delivery of a few dozen items. Stage 11 is millions of
  items a day through pipes. The same block does both.
- **Tutorials keep working unchanged.** They read the recipe at runtime (023), and the item ids stay.
- **Caps rule.** No part of either block can be stacked or upgraded for more throughput.

## Non-goals

- What milestones and modules ask for. Counts come from the generator (017) and the Noyau proposal
  ([docs#105](https://github.com/Arffornia/docs/pull/105)).
- Machines of spec 003 (Constructor, Assembler). The Fabricator is not a production machine.
- A production ledger for unloaded chunks. It stays shelved (#27). The Elevator counts what reaches
  it while its chunk is loaded.
- The graph viewer. It already sets the target milestone; this spec only reads it.

## Player experience

**First hour.** After the tour, the `first_steps` tracker says "Craft a Space Elevator". The player
smelts three copper, makes two andesite alloy by hand and crafts it with an iron ingot and a chest.
Holding the item shows a ghost 3 x 3 footprint on the ground, green where it fits. They place it:
the pad unfolds in two seconds, clamps close on an empty capsule, a small mast stands at the back
with one lit section.

They right-click the pad. The screen shows the target milestone, **First power**, with one bar per
item: `Drive Core 0 / 4`, `Andesite Alloy 0 / 32`. They fill it from their inventory. Each item
type shows as a small crate behind the capsule's window. **Launch** lights up. They press it: vents
at the pad's corners puff square smoke, dark at the vent, grey as it rises; the clamps open; the
capsule climbs the tether, glows and is gone. A toast says "Water wheel unlocked", the stage band
moves to `1 / 6`, and an empty capsule slides back down.

To make the water wheel they need the Fabricator: a crafting table, two iron, two copper and four
andesite alloy. They place it next to the Elevator, pick the water wheel in its list, and watch the
gantry arm assemble it on the table.

**End of stage 1.** Five of six tutorial milestones are done. The header shows the Noyau module:
`Seed Core 0 / 32`. The player runs a belt from their Fabricator into the green **Noyau port**.
Each Seed Core that arrives counts at once; there is nothing to launch. When the bar fills, a
crane arm on the mast lifts a second section into place, a toast goes to every member, and stage 2
opens. From far away, the mast is the team's landmark: its height is its stage.

**Late game.** At stage 9 the mast is 20 blocks high. Three AE2 export buses push flagship parts
into the Noyau port, thousands an hour, while the team still launches milestone capsules by hand
when a new one is selected.

## Design

### Space Elevator: structure

| Part | Size and place | Role |
|---|---|---|
| **Pad** | 3 x 3 x 1, the template's base | Holds everything. Hazard-striped plating, andesite and copper at stage 1 |
| **Cradle and capsule** | centre of the pad, capsule 1 x 1 x 2 | Holds the target milestone's items. Its window shows one crate per item type, filling with the bars |
| **Capsule port** | west side of the pad, yellow hatch | Item input for the capsule. Accepts only what the target still needs |
| **Noyau port** | east side of the pad, green hopper with the Noyau glyph | Item input for the current stage's module. Accepts only module items still needed |
| **Mast** | back middle, 3 blocks above the pad at stage 1 | One section per open stage, 2 blocks each, drawn by the block entity renderer above the placed volume, with no collision. A beacon light in the team colour on top |
| **Vents** | four pad corners | Smoke on launch, client particles only |

Placement follows spec 002's fixed templates, without the Wrench:

- The item shows the 3 x 3 x 4 footprint as a hologram, green or red per block.
- Placing it needs the whole volume free and the pad on solid ground. The blocks become part blocks
  (`MultiblockPartBlock`) of one master, as a formed machine does.
- Breaking any part drops the Elevator as one item plus the capsule's contents. The Noyau port holds
  nothing: what entered it was delivered.
- The Elevator belongs to the progression of the player who placed it (spec 002 D4, already the
  rule). Only members can open it, load it or launch it.
- Pistons and other movers are refused, as for every formed part (022 research rule R7).

The mast's height is read from the progression state, not stored. Every Elevator of a team shows
the same mast. Stage 11 open means 11 sections, 24 blocks above the ground. The code caps the drawn
sections at 16.

### Space Elevator: delivering a milestone

1. A member selects an available milestone, in the Elevator screen or in the graph viewer. Both set
   the progression's target, as today (`currentMilestoneId`).
2. Items go into the capsule by hand, from the screen, or through the capsule port. The capsule
   takes only items the target asks for, up to the asked count. A full requirement refuses more, so
   pipes back up instead of voiding.
3. **Launch** is enabled when every bar is full. It is pressed in the screen, or sent by a redstone
   pulse on the pad, so a team can launch from a lever across the base. Both launch the selected
   target only.
4. The server checks the target is still available (rule 3 of 017), then consumes the items and
   sends `milestone_completed`, as `SpaceElevatorBlockEntity.launch` does today. A refusal keeps the
   items and says why in chat.
5. The launch sequence runs 5 seconds: vents, clamps, climb along the tether, a glow 40 blocks
   above the mast, then a flare in the team colour instead of today's random fireworks. An empty
   capsule comes down in 3 seconds; it can be loaded while it descends.

When the target changes with items in the capsule, the items the new target needs stay counted.
The others stay inside and can be taken out by hand. The capsule port refuses them, and nothing is
voided.

### Space Elevator: feeding the Noyau module

- The Noyau port accepts the items of the **current** stage's module only, the one whose delivery
  opens the next stage (rule 8 of 017), up to what is still missing.
- Each accepted item is consumed and counted at once. The Elevator groups the counts and sends one
  `module_delivered` event per item type every 5 seconds through the outbox (ADR 0012). The website
  already accepts these events and rejects other stages with `stage_not_current`.
- The screen header shows the module bars. Stage progress and deliveries are two separate figures
  in the header, as Brian asked for the graph screen.
- When the module is complete and the stage is at its threshold, the next stage opens (017 rule 6):
  toast for every member, crane animation on every Elevator of the team, one more section.
- Hand delivery works too: drop the items into the Noyau slot of the screen.

There is no rate cap to tune: the port counts as fast as items arrive, and counting is cheap. The
stage 11 module, about 6 million items over 14 hours, is about 120 items a second: a few export buses.

### Space Elevator: recipe

Shaped, crafting table, datagen in the mod with no mod condition other than Create:

```text
. I .     I  iron ingot
C H C     C  copper ingot
A C A     H  chest
          A  andesite alloy (Create hand recipe: 2 andesite + 2 iron nuggets)
```

About 2 iron, 3 copper, 4 andesite and 8 planks: 5 minutes from a fresh world. Q2 asks whether
it should cost more.

### Fabricator (the Builder, rebuilt)

| | Today (Crafter Block) | Proposed (Fabricator) |
|---|---|---|
| Footprint | 1 x 1 x 2 | 2 x 1 x 2 fixed template: a table and a gantry, placed as one item with a hologram, like the Elevator |
| Look | box, shared Elevator textures | workbench with a gantry arm that picks parts from the input tray and assembles the result on the table; process readable from outside |
| Power | 12,000 FE buffer | none needed. A recipe that sets `energy` above 0 draws FE through a power port at the back; no generated recipe does today |
| Speed | `time` from the recipe, 0 today | at least 10 ticks per craft so the arm is seen; a recipe may set more |
| Ports | per-face side config | one item input (back), one item output (side), fixed |
| Recipes | `arffornia:machine` recipes for machine `arffornia:crafter` | the same recipes and ids. It also runs Arffornia part recipes, so parts can be automated before Create's mechanical crafter and AE2's pattern provider open at stage 4 |
| Recipe | about 44 iron and a lava bucket | crafting table, 2 iron ingots, 2 copper ingots, 4 andesite alloy: about 3 iron |
| Caps | not scalable | not scalable. More throughput means a second Fabricator |

The block id `arffornia:crafter_block` and the machine id `arffornia:crafter` stay, so the website,
the datapack and the generator need no change. Only the display name, model and template change
(Q1, Q3).

### Art direction

| Rule (Brian's feedback) | Applied |
|---|---|
| Process visible and readable from outside | capsule window with crates, tether climb, gantry arm on the Fabricator |
| Explicit ports per role | yellow capsule port, green Noyau port, Fabricator input and output |
| Power from separate generators | neither block needs power at stage 1 |
| Square smoke, dark at the vent, lighter as it rises, from the exact vent | four corner vents |
| Provenance: a machine shows the mods it consumes | each mast section is drawn in its stage's materials: andesite and copper, brass, steel, ... |
| Not an Oritech look-alike | no orange-on-grey panels; materials of the stage instead |
| Footprint variety | 3 x 3 pad with a tall mast; a 2 x 1 bench |

Models go through the 3D pipeline: concept round, Brian picks, code-built Blockbench model with
lint and renders, then GeckoLib in game. Eleven mast sections are eleven small models on one
skeleton.

### Caps rule check (022 D8)

| Quantity | Value | Why it is safe |
|---|---|---|
| Ports | 2 on the Elevator, 2 on the Fabricator, fixed | no port blocks to add |
| Capsule | exactly the target's requirements | no bigger capsule |
| Mast sections | stage count, code cap 16 | cosmetic, from the state |
| Elevators per team | no limit (Q6) | a second one adds no throughput to milestones; the module is a fixed count |
| Fabricator speed | fixed per recipe | a second Fabricator for more |

### Persona check

| Persona | Today | With this spec |
|---|---|---|
| Newcomer | Needs diamonds and 70+ iron before the first unlock is usable | About 10 iron total; first delivery about 15 minutes after the tour, if the first milestone is small too (spec 026 Q6, [docs#105](https://github.com/Arffornia/docs/pull/105)) |
| Modded veteran | A box that eats items | Ports, redstone launch, a Noyau feed for automation from stage 1 |
| Team player | Each member wonders whose Elevator counts | One shared target, the same mast on every Elevator, any member launches |
| Min-maxer | Could spam Elevators | Nothing to gain: no throughput from a second one |
| Builder | An ugly block in the base | A landmark that grows with the team, in the stage's materials |

## Testing

| Check | How |
|---|---|
| Placement: hologram, refusal when the volume is blocked, drops on break of any part, no piston move | GameTest |
| Capsule accepts only the target's items up to the count, through the port and the screen | GameTest |
| Launch by button and by redstone: completes only the selected available target, consumes once, keeps items on refusal | GameTest, extends today's delivery tests |
| Target change keeps needed items, never voids | GameTest |
| Noyau port: current stage only, up to the missing count, batched events, replay-safe | GameTest plus the website's event tests |
| Stage opens: every Elevator of the team draws one more section | GameTest on state, screenshot on the client harness |
| Fabricator: runs a gated keystone and an Arffornia part recipe, by hand and through ports, no power needed | GameTest |
| Recipes: Elevator and Fabricator craftable from a fresh world in the pack | the component GameTest style of Mods#107 |
| Achievements: "Ça monte !" on craft, the cake secret on any Elevator part | GameTest on `Achievements` |
| Tutorial: `new_player` and `first_steps` pass with the new recipe | the tutorial `solution` bot of 023 |
| Look and feel | client harness screenshots and GIFs, then Brian in game |

## Migration

There are no real players yet. Placed Elevators and Crafters of test worlds are not converted: the
old 2-block placements break and drop their item, which places the new template. The item ids stay.
The Sophisticated Storage condition on the recipe goes away. The tour plot template of 023 gets a
3 x 3 free pad. The achievements' part-block mapping changes from `space_elevator_part_block` to the
template's part blocks.

## Amendment 2026-12-08

The owner played v1.0.31 on 2026-12-08 and changed the direction of this spec. Where this section and the
sections above disagree, this section wins. Source: the machines plan v2 of 2026-12-08 (section 7) and the
owner's decision log of that day.

### What changed

| Topic | Before (2026-12-05) | Now (2026-12-08) | Supersedes |
|---|---|---|---|
| Size | 3 x 3 launch pad, a drawn mast | A huge tower, about 32 blocks high on an **11 x 11** base, visible from far, like the Satisfactory Space Elevator. Allowed range 9 x 9 to 13 x 13 and 28 to 40 high, fixed once the model concept is picked | Structure section, Q2 |
| Cost | About 5 minutes (Q2 A) | About **1 to 2 hours** of early farming, stone and metal, **no diamonds**. The kit is cheap; the tower is paid in phases | Recipe section, Q2 |
| Count | Any number per team (Q6 A) | **One per team** (an FTB team). Placing a second one is refused with the position of the first | Q6 |
| Builder | Rebuilt as the Fabricator (Q3 A) | **No Fabricator.** Arffornia components come out of Arffornia machines and are combined in the vanilla crafting table. The Crafter Block is likely retired (machines plan v2 section 6) | Q3, Fabricator section, work items 6 and 7 |
| Placement | Hologram of a 3 x 3 x 4 footprint | A **ghost preview** of the finished Elevator at full height while the kit is held: green when it fits, red cells in the way, orange cells over nothing | Structure section |
| Look | Pad, capsule and mast models | **Futuristic, in the machines' art direction**: a very tall pylon, like Satisfactory's, on a medium-wide base with **three legs**. Items are injected at the base; on **Launch** they are sent up the pylon. Strong animations. A new Concept Picker round **r7-elevator** replaces r6-elevator; the stone and metal look of r6 is dropped. Until the owner picks, a placeholder of vanilla blocks stands in. See [Art direction (2026-12-08)](#art-direction-2026-12-08) | Art direction section, r6-elevator |

### Kit and phases

The kit is crafted at a crafting table: 1 chest, 4 iron ingots, 4 copper ingots, no other mod needed.
The player places it, then feeds each phase's materials into the Elevator's storage, by hand, hopper or
belt, and presses **Build**. The structure rises at each phase.

| Phase | Materials | What appears | What it opens |
|---|---|---|---|
| 0 Kit | the crafted kit | the controller (console) at the front middle of the footprint | the storage accepts materials |
| 1 Foundation | 8 iron blocks, 192 stone bricks | the 11 x 11 base, a low wall, the capsule cradle | milestone deliveries (G2) |
| 2 Tower | 16 iron blocks, 16 copper blocks, 128 stone bricks | four legs, three copper bands, the tether, to about 25 high | - |
| 3 Launch ring | 8 iron blocks, 64 smooth stone, 32 glass, 1 redstone block | the launch ring and the mast, 32 high | the Noyau module (G2) |

Total: 32 iron blocks, 16 copper blocks, 320 stone bricks, 64 smooth stone, 32 glass, 1 redstone block.
These costs are not scaled with the 19x19x55 resize (owner decision 2026-12-15, decisions log).
Taking the controller down removes the built phases and gives back the kit and every material paid, so a
team can move its base.

The phases and their costs stand. The footprint and what each phase shows (the 11 x 11 base, the low
wall, the four legs and copper bands above) follow the concept picked in r7-elevator: a three-leg base,
medium-wide, under a very tall pylon. The size range of the Size row still bounds it.

### Art direction (2026-12-08)

Owner's direction of 2026-12-08 evening, replacing the stone-brick and girder look:

- Futuristic, in the same art direction as the Arffornia machines.
- A very tall pylon, like the Satisfactory Space Elevator, on a medium-wide base with three legs.
- Items are injected at the base. On **Launch**, they are sent up the pylon.
- Strong animations: the launch is the moment the team waits for.

Concept Picker round **r7-elevator** replaces r6-elevator. The stone and metal look of r6 is dropped.

### Decisions G1 and G2

| # | Question | Decision | Why | Status |
|---|---|---|---|---|
| G2 | When does the Elevator take milestone deliveries? | **After phase 1** (foundation). The whole tower is needed before the first Noyau module | The first launch comes after about 30 to 40 minutes of play, and the big build stays the stage 1 team project. One constant in the mod holds it (`ElevatorPhases.DELIVERY_PHASE`) | **Confirmed** by the owner, 2026-12-08 |
| G1 | Do crafts without a player pass the milestone lock? | **Yes.** A craft without a player, such as the Create mechanical crafter or AE2 autocrafting, passes the milestone lock (L2: the `arffornia:staged` crafting-table wrapper). The stage gate (L1: Arffornia material of stage N, made only by machines of a team at stage N) still holds | A keystone such as the Water Wheel must always be craftable when a team needs it. L1 still bounds what automation can make | **Decided** by the owner, 2026-12-08. Recorded in the gating spec too: [001 D8](001-recipes-datapack.md#decisions) |

G1 is a gating rule, not an Elevator rule; it sits here because it was decided with G2. The layers L1 and
L2 come from the machines plan v2 of 2026-12-08 (section 1.2).

### Tutorials

- `first_steps` (real world) gains a step between placing and targeting: build the foundation. Its
  playthrough fixture chest holds the foundation's materials, which stand for the farming the tutorial
  assumes.
- The `new_player` tour plot has no room for the tower. Until the tour is rebuilt (machines plan v2,
  tour steps), an Elevator in a tutorial plot counts as built: it takes deliveries without phases, and
  placing the kit there needs no footprint.

### Work items that change

| # | Before | Now |
|---|---|---|
| 1 | Elevator template, hologram placement, part blocks, drops | Kit placement with the ghost preview and the one-per-team rule; three phases from the storage; refund on dismantle; placeholder look of vanilla blocks. Item id unchanged |
| 5 | Elevator models: pad, capsule, 11 mast sections | One pylon model per the concept picked in r7-elevator, with a bone group per phase and the launch animation (items rising up the pylon), exported to GeckoLib |
| 6, 7 | Fabricator and its model | Dropped |
| 8 | Recipes, tour plot pad | Kit recipe; `first_steps` foundation step; tour plot rebuilt later with room for the tower |

## Decisions

The owner answered every question below with option A on 2026-12-05. Terms used: a **milestone** is one goal of the
progression graph, completed by delivering items. A **stage** is a group of milestones; the next
stage opens at about 80 % of them plus the **Noyau module**, a fixed batch of Arffornia parts for
the whole team. A **keystone** is a locked item, such as a mod's machine, that a milestone unlocks.

| # | Question | Options | Recommendation and main tradeoff | Answer |
|---|---|---|---|---|
| Q1 | The "Builder" in Brian's note (023 D9): is it the **Crafter Block**, the block where unlocked items are crafted? | **A.** Yes. **B.** No, it is something else (please name it) | **A.** No block named Builder exists in the mod or its history. The Crafter Block is the only other block from the first versions and shares the Elevator's textures | **A**, owner 2026-12-05. The Builder is the Crafter Block |
| Q2 | How much should the **first Space Elevator** cost? | **A.** About 5 minutes: 3 copper, 1 iron, a chest, 2 andesite alloy. **B.** About 20 minutes: iron blocks and diamonds, as today without Sophisticated Storage. **C.** Two steps: a cheap pad for milestones now, and a mast kit made of stage 1 Arffornia parts before the Noyau module can be fed | **A.** The tour ends with a goal reachable in minutes. Tradeoff: the Elevator no longer feels like an achievement; the growing mast carries that instead. C adds a goal but delays the first stage pass | **A**, owner 2026-12-05 |
| Q3 | What happens to the Builder (the place where unlocked items are crafted)? | **A.** Rebuild it as the **Fabricator**: cheap, no power, a visible gantry arm, input and output ports. **B.** Merge it into the Space Elevator: unlocked items are crafted at the pad. **C.** Remove it: unlocked items use the normal crafting table, which checks the team's stage | **A.** Keeps automation of unlocked parts and Arffornia parts before stage 4, and costs about 3 iron. B means one place per team and no automation away from the pad. C needs a lock that machines without a player cannot pass, and Mods#16 kept the stage lock only for a few items | **A**, owner 2026-12-05 |
| Q4 | How does the Space Elevator **grow**? | **A.** A mast that gains one drawn section per open stage, no collision, same on every Elevator of the team. **B.** No growth: one fixed tall model from the start. **C.** The team builds each section from placed blocks with the Wrench | **A.** Visible progress for free, no space or break bugs. Tradeoff: the sections are only drawn, so players walk through them. C is more hands-on but fails when a roof is in the way and adds a build step per stage | **A**, owner 2026-12-05 |
| Q5 | Can **pipes and belts** load the Elevator? | **A.** Yes, both: a capsule port for milestones and a Noyau port for the module; launch by button or redstone. **B.** Only the Noyau port; milestones by hand. **C.** No ports, hand only | **A.** Late modules are millions of items, and automation is the game. A milestone still needs a member to select it, so ADR 0017 holds. B is a simpler first version. C cannot work past stage 4 | **A**, owner 2026-12-05 |
| Q6 | How many Space Elevators may a team **place**? | **A.** Any number; one is enough; all share the target and the mast. **B.** One per team; placing a second is refused | **A.** Outposts and moved bases just work, and a second one gives no advantage. B is stricter but punishes a team that moves | **A**, owner 2026-12-05 |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Elevator template, hologram placement, part blocks, drops | Mods | Placement GameTests above; item id unchanged | M |
| 2 | Capsule: filtered inventory, capsule port, screen, launch by button and redstone, target change | Mods | Capsule and launch GameTests; native screen EN and FR | M |
| 3 | Noyau port and batched `module_delivered` events | Mods | Noyau GameTests; events accepted by staging | M |
| 4 | Mast renderer, sections from state, stage-open crane animation, launch sequence and smoke | Mods | Client screenshots; no per-tick cost when idle | M |
| 5 | Elevator models: pad, capsule, 11 mast sections, launch animation | Assets | Concept pick by Brian, pipeline lint green, GeckoLib export | L |
| 6 | Fabricator: template, gantry, ports, time floor, optional power port; Crafter display name and recipe changed | Mods | Fabricator GameTests; existing Crafter recipe tests pass | M |
| 7 | Fabricator model and arm animation | Assets | Concept pick by Brian, lint green | M |
| 8 | Recipes, guide pages, Ponder scenes, lang EN and FR, achievement mapping, tour plot pad | Mods | Recipe GameTests from a fresh pack world; tutorial bot passes | S |
| 9 | Playtest measure: first join to first delivery | Website | Funnel from 023 telemetry shows the median; target under 20 minutes after the tour | S |
