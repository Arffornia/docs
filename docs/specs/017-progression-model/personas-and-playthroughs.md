# Personas and simulated playthroughs of the current tree

| | |
|---|---|
| **Status** | Study for Brian. Nothing is applied; all hours and counts of the playthroughs are estimates |
| **Initiative** | [#27](https://github.com/Arffornia/docs/issues/27), game design. Decision record: [Mods#16](https://github.com/Arffornia/Arffornia_Mods/issues/16) |
| **Input** | [`current-tree-2026-07-31.json`](current-tree-2026-07-31.json) (11 stages, 12 graphs, 194 milestones), [completability](completability.md), [fix batch](fix-batch-2026-11.md), [spec 017](spec.md), [spec 003](../003-machine-tier-plan.md) |
| **Direction (fixed)** | Arffornia is the progression hub. Stages hold milestones of per-mod graphs. Never unlock a whole mod, gate only keystones. A stage needs most of its milestones plus a Noyau module. Costs are Arffornia items made in large chains that consume several mods, up to millions late. No points, no currency. Milestones complete only by delivery to the Space Elevator. A magic branch is wanted |

## Summary

- Today nobody can leave stage 1: 166 of 194 milestones have nothing to deliver, and stage 1 has 3 completable milestones for a threshold of 11.
- Once the missing deliveries exist, the shape of the tree decides the experience. Stage 3 is a flat wall of 40 milestones, stages 9 to 11 are an 8-milestone tail made of AE2 storage tiers and essences, and the first stage drops 12 mods on the player at once.
- The tree has no magic branch, no Arffornia graph, and its deliveries top out at 1,024 items of one Mystical Agriculture essence. The "millions" scale is absent.
- Ten ranked problems with fixes are in [Findings](#findings). A first draft of the Noyau modules for stages 1 to 3 is in [Noyau draft](#noyau-modules-and-components-for-stages-1-to-3).

## Personas

| | Newcomer to modded | Modded veteran | Team player | Min-maxer | Builder |
|---|---|---|---|---|---|
| **Who** | Plays vanilla, first big pack. Knows no mod | Has finished ATM or Create packs. Knows Mekanism, AE2, Create | Plays with 2 to 5 friends on a shared progression | Optimises routes, reads the recipe dump, speedruns | Cares about the base, the look, the machines as scenery |
| **Goals** | Understand what to do next, feel progress every session, do not get lost | Reach the late mods, automate everything, not be told what to make | Split work, each person owns a mod, see the team move together | First to each stage, shortest valid route, a leaderboard | Large, beautiful factory, free space, no cramped footprints |
| **Session** | 1 to 1.5 h, 3 to 4 times a week (about 4 h a week) | 3 to 4 h, 4 to 5 times a week (about 15 h a week) | 2 to 3 h, together, 2 evenings a week; members also solo 1 h | 4 to 6 h in bursts, 20 h a week at peak | 2 to 4 h, 3 times a week |
| **Quits when** | Two or more mods are open and nothing says which to do first. A milestone asks for something they cannot find. Waiting on slow production with nothing to do | The pack tells them how to play. Gating blocks a thing they already know how to make with a trivial workaround. The end is a list of storage tiers | One member blocks the stage and the others have nothing to do. A member joins late and cannot catch up. One person does all the deliveries | The route is solved and nothing is left, or the gate leaks make the game trivial. No visible rank | The module is pure throughput with no room for design. Hand-delivering thousands of items. Grind with no new block to build with |

## How the playthroughs work

Method: each persona walks the real tree from stage 1, stage by stage. A stage opens at 80 % of its milestones done (counted raw, rounded up) plus its Noyau module. The simulation uses the real counts, graphs, unlocks and deliveries of the tree and the results of the completability check. Hours are estimates from the number of milestones, the unlocks to craft, the depth of the dependency chain and the module size of the draft below.

### The tree as it is today

| Stage | Milestones | Needed at 80 % | With deliveries | Unlocks | No same-stage prerequisite | Longest chain |
|---|---|---|---|---|---|---|
| 1 | 13 | 11 | 3 | 24 | 13 | 1 |
| 2 | 37 | 30 | 2 | 117 | 35 | 3 |
| 3 | 40 | 32 | 3 | 181 | 40 | 4 |
| 4 | 32 | 26 | 3 | 120 | 32 | 4 |
| 5 | 28 | 23 | 5 | 109 | 27 | 6 |
| 6 | 18 | 15 | 5 | 62 | 18 | 6 |
| 7 | 11 | 9 | 4 | 31 | 10 | 7 |
| 8 | 7 | 6 | 1 | 25 | 7 | 8 |
| 9 | 3 | 3 | 1 | 11 | 3 | 9 |
| 10 | 3 | 3 | 1 | 11 | 3 | 10 |
| 11 | 2 | 2 | 0 | 10 | 2 | 11 |

(The chain column counts links across stages, so it only shows how deep the late milestones sit.)

What this table says:

- **Hard stop at stage 1 for every persona**: 3 milestones can be delivered, 11 are needed. Nothing below is playable until the 166 empty milestones get deliveries ([X1](fix-batch-2026-11.md)).
- **A flat menu**: 35 to 40 milestones of stages 2 and 3 can be started the moment the stage opens. There is no spine inside a stage.
- **A thin end**: stages 8 to 11 hold 15 milestones, 13 of them AE2 or Green Thumb. Stages 9 and 10 need 3 of 3 milestones, stage 11 needs 2 of 2.
- **Deliveries are small and mod-native**: 64 certus and 32 charged certus (AE2) at stage 1, 128 to 1,024 essences of Mystical Agriculture from stage 3 to stage 10. Nothing is an Arffornia item.
- Graphs with a milestone, stage 1 to 11: 12, 9, 9, 9, 7, 7, 4, 3, 2, 3, 1.

### Assumptions of the simulation

- Every milestone gets deliveries of the size the draft proposes (see below). Where the tree has real deliveries they are used as they are.
- The module of each stage follows the draft: stage 1 about 3,000 mod-output items consumed at the Arffornia assembly step, about 2.3 times more per stage.
- Machines of spec 003 follow the mapping recommended in the fix batch (stage N = tier N-1): Smelter and Constructor at stage 1, Assembler at stage 3.
- Solo hours are one person. The team column is the wall clock of the progression for 4 members who play together.
- All hours are **estimates**, rounded, and meant to rank problems, not to schedule content.

## Playthroughs

### Hours to open the next stage (estimates)

Values in brackets are hypothetical: the persona has already quit by then. **Q** marks the stage where they quit.

| Stage | Newcomer | Veteran | Team (4, wall clock) | Min-maxer | Builder |
|---|---|---|---|---|---|
| 1 | 6 | 1.5 | 2 | 0.7 | 5 |
| 2 | 18 | 4 | 4 | 2.5 | 14 |
| 3 | 30 **Q** | 8 | 8 | 5 | 22 |
| 4 | (30) | 8 | 9 | 5 | 20 |
| 5 | (30) | 9 | 10 | 5 | 18 |
| 6 | (25) | 7 | 8 | 4 | 14 |
| 7 | (20) | 5 | 6 | 3 | 10 **Q** |
| 8 | (15) | 4 | 5 | 2.5 | (8) |
| 9 | (8) | 2 | 3 | 1.5 | (4) |
| 10 | (8) | 2 | 3 | 1.5 | (4) |
| 11 | (8) | 2 | 3 | 1.5 | (4) |
| **Total** | quits at about 54 h | about 53 h | about 61 h (about 240 player-hours) | about 33 h | quits at about 103 h |

Reference median (competent solo player, no persona bias): about 87 h for the 11 stages.

### Newcomer

Starts at stage 1 with 12 mods open. Needs the in-game guide of initiative #31 and the graph viewer of #32. Both are assumed absent: #31 has not started and the viewer is not rebuilt.

| Stage | Hours | Wall or rush | Boredom | Delivers to the Elevator |
|---|---|---|---|---|
| 1 | 6 | Overload: 13 milestones, 12 mods, 7 of them "The beginning" cards with no unlock | Reading 7 empty cards | AE2 64 certus + 32 charged certus; Mekanism 16 iron, 16 osmium, 32 redstone; 32 dirt, 16 seed base, 16 wheat seeds; plus stage-1 basics |
| 2 | 18 | **Wall**: 37 milestones all open, 117 unlocks, no order. They pick Mekanism and AE2 together and get stuck on unlocks they cannot make right after the milestone (22 unlocks) | Waiting on the first machine; Oritech and IF look the same | ME controller; diamond hoe, 8 rich soil, 16 water essence; relay-core basics |
| 3 | 30 **Q** | **Wall and exit**: 40 milestones, the module needs 4 mods' outputs, 7 of the 40 milestones are not completable at this stage (AE2, Mekanism, IF, Green Thumb, RS) | Weeks of progress with no new stage; hand delivering | extended AE2 parts (the milestone asks for an item it unlocks), 2 infusion crystals, 128 prudentium essence; matrix-core basics |
| 4 to 11 | not reached | Hypothetical: stage 5 and 6 are 28 and 18 milestones with 5 essence-only deliveries; stages 9 to 11 are 8 milestones | Essence farm is the only visible goal | Essences, 64 to 1,024 each |

**Why they quit:** at stage 3 they have 5 weeks of play and no feeling of progress, because a stage is a pile of 32 milestones with no spine.

### Modded veteran

| Stage | Hours | Wall or rush | Boredom | Delivers to the Elevator |
|---|---|---|---|---|
| 1 | 1.5 | **Rush**: knows Create, Mekanism, AE2 starts; 11 of 13 milestones are cheap or empty | Delivering vanilla-level stacks | Stage-1 basics in a single Create line; certus and osmium from the first machines |
| 2 | 4 | Mild wall: Oritech and Pneumatic Craft are new; gating items they know (iron ingot leaks) feels arbitrary | Repeating AE2 1k to 4k storage tiers | ME controller; water essence; relay-core basics |
| 3 | 8 | First real stage: 40 milestones, they take 32, skip the 8 dullest (Test1, small wands) | Mostly waiting on the module line | Matrix-core basics, caner and interface, essences |
| 4 | 8 | AE2 and Mekanism tiers (Elite factory, 16k) are a straight line they know | Mekanism Elite, Ultimate: same milestone 3 times | Grains of infinity 64; essences; Arffornia basics |
| 5 | 9 | 28 milestones, 5 of them Green Thumb essences: the farm becomes a chore | Essence farm | Brass, bronze, silver essences, 128 to 256 |
| 6 | 7 | Stage is 18 milestones, 5 essences | PNC and RS tail | Essences up to 1,024 |
| 7 | 5 | Few mods left: 11 milestones | Repetition (AE2 1M storage) | Essences 256 to 512 |
| 8 | 4 | Quantum Computer, 7 milestones | AE2 only | Diamond essence 384 |
| 9 to 11 | 6 | **Dead stages**: 8 milestones, 100 % required | Waiting for storage tiers (16M, 64M, 256M) | Essences, 512 platinum |

**Why they stay:** the pace is theirs. **Why they are bored at the end:** stage 4 to 11 repeat the same milestone shape per mod.

### Team player (4 members)

| Stage | Hours (wall clock) | Wall or rush | Boredom | Delivers to the Elevator |
|---|---|---|---|---|
| 1 | 2 | Rush: 13 flat milestones split 4 ways in an evening | Nothing to coordinate | A few stacks each, shared on one Elevator |
| 2 | 4 | Good fit: 37 flat milestones, each member takes a mod | The module needs all four basics, one member becomes the module builder | Basics from all four members, 3 essences |
| 3 | 8 | Team advantage: 40 milestones in parallel; solo needs 32 serially | One member (the AE2 player) blocks 12 milestones | Matrix-core basics; AE2 interface, caner |
| 4 | 9 | Balanced if every member owns a mod | Members with a finished mod wait | Essences by the farm owner only |
| 5 | 10 | **Wall by imbalance**: 5 essence milestones all depend on one farm; one person carries | Everyone else waits | Essences 128 to 256 |
| 6 | 8 | The "free rider" appears: Oritech has 2 milestones, EnderIO 1 | Mods with no work to give | Essences, PNC drone parts |
| 7 | 6 | Only AE2, Mekanism, Green Thumb, Oritech are left: 3 members idle | Idle | Fusion/fission milestones |
| 8 | 5 | Quantum computer: only 1 or 2 can work on it | Idle | AE2 quantum parts |
| 9 to 11 | 9 | Dead stages: a 4-person team with 3 milestones | Idle | Essences, AE2 storage |

**Why they quit:** a member who finished their mod (Create, EnderIO, IF, RS are done by stage 6) has nothing to do and drifts away. Solo players need about twice the wall clock at the same threshold.

### Min-maxer

| Stage | Hours | Wall or rush | Boredom | Delivers to the Elevator |
|---|---|---|---|---|
| 1 | 0.7 | **Rush**: finishes 11 of 13 with AE2 certus and osmium from a vanilla stack; the 7 empty cards are free if they get a trivial delivery | None | Minimal stacks |
| 2 | 2.5 | Uses the 21 **leaks**: Oritech assembler, pulverizer, RS disks and bus craft without milestones; iron ingot from Forbidden Arcanus | Reading the dump | Controller 1, water essence 16, the cheapest 30 |
| 3 | 5 | Picks the 32 cheapest milestones and skips the stage-3 AE2 and Mekanism items with missing prerequisites | None | Shortest route to the module |
| 4 | 5 | Skips 6 of 32 | None | Shortest route |
| 5 | 5 | Essence milestones are the only expensive ones; they automate the farm once | Waiting for crops | 128 to 256 essences each |
| 6 | 4 | Same | Waiting | Essences up to 1,024 |
| 7 | 3 | Fewer than 10 milestones | Waiting | Essences |
| 8 | 2.5 | Quantum | Waiting | AE2 quantum parts |
| 9 to 11 | 4.5 | Ends in 33 h; nothing left to optimise; the whole run is a straight line | **Quits** | Last storage tiers |

**Why they quit:** the optimum is one line through 80 % of the tree and it is visible from stage 1. They need a hidden dimension (efficiency, a rank) that the model does not give.

### Builder

| Stage | Hours | Wall or rush | Boredom | Delivers to the Elevator |
|---|---|---|---|---|
| 1 | 5 | Likes the first Create and Mekanism machines; spends a session on a base | None | Stage-1 basics hand made |
| 2 | 14 | Wall by space: every mod brings its own machines, none shares a footprint, so the base has no plan | Hand delivering milestones | Relay-core basics, essences |
| 3 | 22 | Longest stage for them: Assembler is 3x5x3, every line needs a room | The same line for 4 basics | Matrix-core basics |
| 4 | 20 | Elite factory and 16k storage: nothing new to build | The 3rd Mekanism tier looks like the 2nd | Essences, parts |
| 5 | 18 | Foundry and Refinery shapes are large and interesting | Essence crops | Essences |
| 6 | 14 | Interested in PNC drones and Oritech | Essence farm | Essences 1,024 |
| 7 | 10 **Q** | Stage 7 is AE2, Mekanism and essences. No new shape to build | AE2 1M storage | Essences |
| 8 to 11 | (24) | Hypothetical: nothing to build | AE2 storage | AE2 parts |

**Why they quit:** past stage 6 the tree offers no new machine and no magic or fantasy structure, only more of the same cable and storage.

## Findings

Ranked by how much they hurt the five personas. A fix is a change to the stage, milestone or Noyau model, never a point or a currency.

| # | Problem | Who suffers | Fix in the model |
|---|---|---|---|
| 1 | **Nothing can be completed.** 166 of 194 milestones have nothing to deliver; every stage is below its threshold; stage 1 has 3 completable for 11 needed | Everyone | Every milestone gets a delivery template: 1 or 2 Arffornia basics of its stage plus 1 intermediate of its own mod (Q2 of the fix batch). The editor refuses to publish a milestone with `no_validation`. Counts follow `k(stage) x effort`, k about 8 at stage 1, 20 at stage 2, 45 at stage 3 |
| 2 | **Stage 3 is a flat wall.** 40 milestones, 181 unlocks, 32 needed, all startable at once, 40 of 40 with no same-stage prerequisite. Stages 2 to 4 hold 109 of 194 milestones | Newcomer (exit), veteran (skips the dull ones), min-maxer (cherry-picks) | Rebalance the curve to about 12, 24, 28, 28, 26, 24, 20, 16, 12, 10, 8. Move about 13 milestones of stage 3 into stage 4. Add 2 or 3 intra-stage chains per stage so each stage has a spine. Use `power` and `effort` from the graph tool |
| 3 | **Dead tail.** Stages 9 to 11 hold 8 milestones, 100 % required, almost all AE2 storage or essences. Create, EnderIO, IF, RS, PNC and ID are done by stage 6 | Veteran (boredom), team (idle members), builder (quits) | Spread every graph to the end with a capstone: one big milestone per mod per late stage, each delivering Arffornia basics in thousands. Collapse the AE2 storage ladder (10 milestones) into 3. Stages 9 to 11 get at least 8 milestones each from at least 5 graphs |
| 4 | **Stage 1 rush and overload.** 13 milestones, 12 mods, 7 with no unlock and 10 with nothing to deliver; the min-maxer takes 40 minutes, the newcomer 6 hours | Newcomer, min-maxer | Stage 1 becomes a tutorial of about 6 milestones from 4 mods (Create, Mekanism, AE2, Green Thumb), threshold 100 % (D3 of spec 017). The 7 "beginning" cards merge into one per mod, opened by stage 2 |
| 5 | **Solo versus team.** A solo player needs 32 serial milestones at stage 3, a team of 4 does them in parallel and is about 2 times faster. In the other direction, a team stalls behind a single owner of AE2 or the essence farm | Solo (burnout), team (idle and blocked) | Counts stay fixed. Fairness comes from automation: the module is paid in Arffornia items produced by lines, which a solo player scales with machines, not with time. Add intra-stage work for every mod so no member is idle. Open question 3 |
| 6 | **Mystical Agriculture is the only delivery.** 24 of the 28 milestones with deliveries are Green Thumb. One farm gates every progression; counts of 64 to 1,024 are a chore | Team (one owner), veteran, newcomer | Remove essences from the delivery lists as the only item. Each milestone delivers its own mod's intermediate. Keep Green Thumb as a branch of the magic graph. Apply the Green Thumb reversal of the completability page (5 backward links) |
| 7 | **Gate leaks and dead unlocks.** 21 gated items leak (Oritech machines, RS disks, iron ingot), 22 unlocks are not usable at their stage, 6 never craftable, 18 milestones not completable at their stage, 65 completable only through a non-prerequisite | Min-maxer (exploits), newcomer (stuck), veteran (arbitrary) | Apply the fix batch: ban the leaking recipes, add the proposed links, move the milestones whose unlocks are unusable. Add a CI gate: `make progression-check` must report 0 `not_completable` and 0 `leak` before publish |
| 8 | **Same shape repeated.** AE2 storage tiers 1k to 256M (10 milestones), Mekanism Basic, Advanced, Elite, Ultimate for energy, factory, cable and tank (16 milestones). Each has 8 to 11 unlocks and no new idea | Veteran, builder | One milestone per tier, with the four Mekanism families merged. Make each deliver a different Arffornia basic so the production line changes. Reserve new machines for new shapes |
| 9 | **No magic branch and no Arffornia graph.** All 12 graphs are tech; the `branch` field exists but is unused. Green Thumb is the only fantasy item | Builder, newcomer who likes fantasy, anyone past stage 6 | Create a magic graph set with fantasy machines (altar, ritual circle, mana-like structures) from stage 2, as variants of the same basics (D4: a module accepts tech or magic variants). Check the pack for candidates before naming them. Forbidden Arcanus is present (it appears in the leak list) |
| 10 | **Delivery at scale.** The Elevator takes items by hand today; the module goes to millions late; no persona will hand deliver 100,000 items. Chunk-unloaded giant factories pause | Builder, team, veteran | Elevator ports accept logistics (AE2 export bus, RS exporter, Mekanism and Oritech pipes), counts persist as `progression_deliveries`. Use the simulated production ledger proposed in the #27 comment so lines run when chunks are unloaded |

## Noyau modules and components for stages 1 to 3

This is a first draft with every number to be calibrated in playtests. It follows the answers recommended in the fix batch (Q1: stage N = tier N-1; Q2: components plus an own-mod item; Q3: at least 2 mods per component; Q5: module asks the flagship). Item ids are from the tree where they appear and the rest are to verify against the recipe dump by `make progression-check`.

### Calibration rule

- **Load** = items of the pack's mods consumed at the Arffornia assembly step, one level deep. The raw ore volume behind it is about 3 times larger at stage 1 and 10 times at stage 3.
- Load grows about **2.3 times per stage**: 3,000 at stage 1 to about 12 million at stage 11.
- The fix batch (Q6) proposes 16 flagship items at stage 1 growing 4 times per stage. At stage 11 that is 16 million flagships and, with 8 basics each, over a billion items. Counting the load keeps the late game at millions. Recommend replacing Q6's rule.
- Milestones ask about half of the module load per stage, the module is the main sink, as in Satisfactory.

| Stage | Machine (spec 003 map) | Module load | Module (flagship) | Time to build the module (estimate) |
|---|---|---|---|---|
| 1 | Smelter, Constructor (1 to 1), crafting table | about 3,000 | 128 Seed Core | 1.5 h |
| 2 | more Constructor recipes, mod machines as steps | about 7,000 | 200 Relay Core | 3 h |
| 3 | Assembler (2 to 1) | about 14,000 | 700 Matrix Core | 5 h |

### Stage 1: Seed Core

Made at the Arffornia crafting table and Constructor. Automation goes through mod tools (Create mechanical crafter, AE2 pattern provider), which also teaches those mods.

| Component | Recipe per unit | Mods | Inputs per unit | Per module |
|---|---|---|---|---|
| Drive Core | 2 andesite alloy + 1 Arffornia iron plate | Create + base | 3 | 256 (768 inputs) |
| Osmium Lattice | 2 `mekanism:ingot_osmium` + 1 redstone + 1 iron plate | Mekanism | 4 | 256 (1,024) |
| Charged Lens | 1 `ae2:charged_certus_quartz_crystal` + 2 glass | AE2 | 3 | 128 (384) |
| **Seed Core** (flagship) | 2 Drive Core + 2 Osmium Lattice + 1 Charged Lens | 3 mods | 5 | **128** |

Magic variant (same item, second recipe, D4): Charged Lens from 1 `mysticalagriculture:prosperity_shard` + 2 glass. Module total about 2,200 inputs plus 600 iron plates, about 3,000.

Milestones of stage 1 ask 8 to 24 Drive Core, Osmium Lattice or Charged Lens each, plus one intermediate of their own mod (a plate or ingot made with its first machine).

### Stage 2: Relay Core

The first stage whose module needs machines unlocked by its own milestones (Plastic Production, Machine Core I, energy storage).

| Component | Recipe per unit | Mods | Inputs per unit | Per module |
|---|---|---|---|---|
| Polymer Plate | 2 Industrial Foregoing plastic + 1 iron plate | IF | 3 | 400 (1,200) |
| Energy Lattice | 1 AE2 energy cell + 1 Integrated Dynamics energy battery + 2 Osmium Lattice | AE2, ID, Mekanism chain | 4 | 400 (1,600) |
| Machine Core Pack | 1 Oritech Machine Core II + 1 Pneumatic Craft pressure tube + 2 Drive Core | Oritech, PNC, Create chain | 4 | 400 (1,600) |
| Growth Matrix | 8 tier-1 essences + 4 crops from an IF plant gatherer + 1 Charged Lens | Mystical Agriculture, IF, AE2 chain | 13 | 200 (2,600) |
| **Relay Core** (flagship) | 2 Polymer Plate + 2 Energy Lattice + 2 Machine Core Pack + 1 Growth Matrix | 6 mods | 7 | **200** |

Total about 7,000 inputs. A single Mekanism or Oritech line cannot feed it: Energy Lattice and Machine Core Pack need at least three lines and a shared logistic network, the first moment the player must plan.

Milestones of stage 2 ask 20 to 100 Polymer Plate, Energy Lattice or Machine Core Pack plus the intermediate of their mod (for example Mekanism: 16 enriched alloys; Oritech: 8 machine cores).

### Stage 3: Matrix Core

Needs the Assembler (2 to 1). The flagship is a three-step chain, each step an Assembler.

| Component | Recipe per unit | Mods | Inputs per unit | Per module |
|---|---|---|---|---|
| Pressure Frame | 2 Pneumatic Craft compressed iron (Pressure Chamber) + 2 Polymer Plate + 1 Oritech foundry alloy | PNC, IF, Oritech | 5 | 700 (3,500) |
| Logic Module | 1 Pneumatic Craft PCB + 1 Integrated Dynamics logic card + 1 AE2 logic processor + 1 Drive Core | PNC, ID, AE2, Create | 4 | 700 (2,800) |
| Power Pack | 2 Energy Lattice + 1 Mekanism basic energy cube + 1 Just Dire Things ferricore ingot | Mekanism, JDT, AE2/ID chain | 4 | 700 (2,800) |
| Mob Matrix | 4 Industrial Foregoing mob drop item + 2 tier-2 essences + 1 JDT ferricore ingot | IF, Mystical Agriculture, JDT | 7 | 700 (4,900) |
| Control Frame (step 1) | 1 Pressure Frame + 1 Logic Module | | 2 | 700 |
| Living Core (step 2) | 1 Power Pack + 1 Mob Matrix | | 2 | 700 |
| **Matrix Core** (flagship) | 1 Control Frame + 1 Living Core | 8 mods | 2 | **700** |

Total about 14,000 inputs. Eight mods feed one flagship, and every part has two sources of failure. If one mod is missing the chain stops: the Elevator report shows which basic is behind.

Milestones of stage 3 ask 45 to 250 basics. Stage 3 is where the module becomes a real line: 700 flagships in 5 hours needs about 2.5 flagships a minute, so at least 4 Assemblers and a belt per basic.

### What to check before using the draft

- `make progression-check` on the generated recipes: every flagship craftable only after its stage opens (rule 8 of spec 017), no component takes an item that its milestone unlocks.
- A balance playtest of stage 3: the time column above is the target for the first run.
- Lines per stage: 1 at stage 1, 3 at stage 2, 5 at stage 3, so production lines scale by count and not by speed.

## Questions for Brian

1. Rebalance the stage sizes of the curve (about 12, 24, 28, 28, 26, 24, 20, 16, 12, 10, 8) and merge the 7 "beginning" cards, or keep the 11 stages as they are?
2. Solo versus team: fixed module counts with automation as the equaliser, or counts that scale with the team?
3. Replace the fix batch Q6 rule (16 flagships, 4 times per stage) by the load rule (about 2.3 times per stage, 3,000 at stage 1, 12 million at stage 11)?
4. Magic branch: which mods are its graphs (Forbidden Arcanus, Mystical Agriculture moved to magic, others) and from which stage?
5. Delivery items: each milestone asks 1 or 2 Arffornia basics plus 1 intermediate of its own mod, as in Q2, or only Arffornia basics?
