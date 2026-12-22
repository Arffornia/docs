---
type: explanation
status: draft
audience: [admin, contributor, player]
owner: docs-agent
reviewed: 2026-12-22
---

# Create in the private demo: from one shaft to a factory that runs a railway

| | |
|---|---|
| **Status** | Proposed content. Every choice here: agent, under the owner's delegation of 2026-12-21, reversible, except the lock on the flywheel, Q2 of [Choices for the owner](#choices-for-the-owner), which waits for him |
| **Scope** | Create only. AE2 and Ars Nouveau have their own page; this one touches them only at the bridges |
| **Versions** | Create 6.0.6. The demo pack installs **no Create addon**. The full pack also has Crafts & Additions, Encased, Bells & Whistles, Railways Navigator, Central Kitchen, Integrated Farming and Dragons Plus. Nothing below needs them |
| **Sources** | Recipe dump of the demo pack, 2026-12-22, for the checker and the gains; full pack dump of 2026-12-16 for the reading of recipes, Arffornia recipes of Mods `main`, class files of the Create jar, the checker of docs#205 at commit [`8889733`](https://github.com/Arffornia/docs/commit/8889733adbf72e942af8ca6a1ac7676bbb598130) |
| **Related** | [017](../../specs/017-progression-model/spec.md), [025](../../specs/025-space-elevator-and-builder.md), [026](../../specs/026-noyau-stage-1.md), [028](../../specs/028-first-arffornia-materials.md), [029](../../specs/029-cross-mod-alternatives.md), spec 033 server life ([docs#204](https://github.com/Arffornia/docs/pull/204)) |

## Summary

Create players do not want items. They want a reason to build the next machine. Here the Space Elevator is that
reason. **From chapter 4 on, each delivery is the product of a line the player has just built.** Before that a patient
player can still make most of it by hand, and the page says where.

| Ch. | Name | Stage | New mechanic | Proud moment |
|---|---|---|---|---|
| 1 | A river that works | 1 | Rotation, speed, stress | The first press that runs with nobody near it |
| 2 | The crusher hall | 2 | Crushing, washing, bulk flow | Raw ore goes in at one end, clean nuggets come out at the other |
| 3 | Tubes and pipes | 2 | Fluids, filters, contraptions | A saw arm that fells a forest |
| 4 | Fire | 3 | Heat, steam, brass | The boiler catches and every shaft in the base speeds up |
| 5 | Clockwork | 3 | Deployers, assembly in sequence | A Precision Mechanism made without a hand on it |
| 6 | The railway | 4 | Tracks, stations, signals, schedules | The first train that leaves on time by itself |
| 7 | The sorting office | 4 | Packages, stock links, gauges | A gauge drops, and a workshop across the base starts |
| 8 | The great regulator | 4 | Everything at once | The Elevator fills and nobody touched an item |

**Total, estimate:** about 40 h 30 solo, 17 h for a team of four. Stage 4 alone is 22 h solo, far above the pacing curve of
2026-11-28: it holds the end of the demo, and its first chapter alone is 6 h. At 8 to 10 h a week that is four to five weeks solo.

The common order, the threshold, the chosen bridges and the one task list are in the [demo journey](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md).
Where this page and that one differ, that one is right.

**Checker result: 43 of 43 milestones and 3 of 3 modules** for the three paths together, on the recipes of the real demo pack.
See [Checker result](#checker-result).

**That needs the demo pack of Provisioning#83.** With the recipe scripts of the full pack, plates and brass come out as items
of mods that are not installed: Create's scripts alone leave 30 of the 43 milestones, and stage 3 cannot be passed.

## What is wrong with the Create path today

| # | Problem | Proof | Fix here |
|---|---|---|---|
| P1 | **No brass in the demo.** Pack scripts rewrite Create outputs to items of mods the demo does not install | `create:mixing/brass_ingot` gives `railcraft:brass_ingot`. Brass pressing gives `railcraft:brass_plate`; iron, copper and gold give `immersiveengineering:plate_*`. Zinc washing and wheat milling are hit too. With those recipes removed, 13 of 43 milestones fall | T1, **done** (Provisioning#82, #83) |
| P2 | The Spout needs AE2, which needs Occultism | `create/spout` requires `ae2/energy_cell` | Requires `create/fluid_pipe` |
| P3 | The Spout asks for 18 Copper Backtanks, 216 copper ingots for armour nobody wears | generator output | Asks for Pressure Frames and blaze cake bases |
| P4 | Crushing is at stage 2 and washing at stage 3. The loop every Create player builds is cut in half | `create/encased_fan` at stage 3 | Moved to stage 2 |
| P5 | Nothing after stage 3. Steam, arms, trains and gauges are in no milestone, so they are free or ignored | tree, stages 4 and 5 | Five new milestones |
| P6 | Four Create milestones out of 12, at stage 2 and at stage 3, cannot pass a threshold of 0.8 or 0.6 | rule 6 of spec 017 | Threshold 0.4, see [Choices](#choices-for-the-owner) |

## The arc

Times are **estimates** for a first-time player: building, learning and mistakes included, for that chapter only.
Nothing was played. Deliveries are fixed: they never grow with the team.

Rates used below, read in the class files at the speed given:

| Machine | Rate | Stress |
|---|---|---|
| Mechanical Press | 40 per min at 64 RPM, 75 at 128 | 8 SU per RPM |
| Mechanical Mixer | 14 mixes per min at 64 RPM, 17 at 128 | 4 SU per RPM |
| Deployer | About 25 ticks a use at 64 RPM, estimate | 4 SU per RPM |
| Crushing Wheels, the pair | About 170 raw iron a minute at 64 RPM, dropped as full stacks. Single items are far slower | 16 SU per RPM: 1,024 SU at 64 RPM |
| Water Wheel, Large Water Wheel | 8 and 4 RPM | Give 256 and 512 SU |
| Steam Engine | Up to 18 on one boiler | Gives 16,384 SU each |
| Arffornia Assembler, Smelter | One craft each 10 s | A Kinetic Input Port takes 128 SU at 32 RPM |

### Chapter 1 · A river that works (stage 1)

**The moment.** You walk away from the river and the press keeps going.

The three milestones are the tutorial's and do not change.

| Milestone | Key | Delivery | Opens |
|---|---|---|---|
| First power | `tutorial/first_power` | 4 `arffornia:drive_core`, 32 `create:andesite_alloy` | `create:hand_crank` |
| Water power | `tutorial/water_power` | 16 `arffornia:tarred_plank`, 4 `create:shaft` | `create:water_wheel` |
| First automation | `tutorial/first_automation` | 8 `arffornia:drive_core`, 8 `arffornia:osmium_lattice`, 1 `create:shaft` | `create:mechanical_press`, `create:mechanical_mixer` |

**Mechanic.** Speed and stress are two different things. A water wheel turns at 8 RPM and a mixer wants 30. Two
steps from `create:large_cogwheel` to `create:cogwheel` make 32.

**Build: the river works.** It comes as a schematic in the pack, as do the main builds of chapters 2 to 5: put it on the
ground as a ghost with a `create:schematic_table`, then fill it in by hand. Two water wheels, one shaft, one press, one mixer. At 32 RPM the press takes 256 SU and
the mixer 128. The wheels give 512. The player sees the numbers through `create:goggles`, which spec 033 puts in the
Workshop kit.

**Why it is fun.** The mixer makes 2 `arffornia:drive_core` from 3 alloy and 2 plates. By hand it is 2 alloy and 1
plate for one. The first machine is already worth its place.

| Time | Solo | Team of 4 |
|---|---|---|
| The three milestones | 2 h | 45 min |

### Chapter 2 · The crusher hall (stage 2)

**The moment.** You drop a stack of ore on a belt, climb the stairs, and watch it fall as nuggets, redstone and quartz.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| Crush It, Polish It | `create/crushing_wheel` | 1 `arffornia:energy_lattice`, 1 `arffornia:machine_core_pack`, 128 `create:andesite_alloy` | 128 mixes: 11 min of one mixer at 32 RPM. By hand it is 256 andesite and 256 nuggets | `create:crushing_wheel`, `create:millstone`, `create:sand_paper`, `create:item_drain` |
| Big Fan of This | `create/encased_fan`, moved from stage 3 | 1 `arffornia:machine_core_pack`, 64 `create:crushed_raw_iron` | One stack through the crushers just built | `create:encased_fan` |

**Mechanic.** Things fall. Crushers work on whole stacks, so a hopper drop beats a neat belt of single items. A fan
through water washes, through fire smokes, through lava smelts, through soul fire haunts.

**The recipe.** Create's own Crushing Wheel needs Mechanical Crafters, which open in chapter 5. Here it is a
crafting table recipe: 6 andesite alloy, 2 planks, 1 stone for one wheel. The guide must say so, because every wiki
says otherwise.

**Build: the hall.** Four levels, top to bottom: ore chest, crushers, washing curtain, one mixed chest. Sorting waits
for the Brass Funnel of chapter 4: an andesite funnel cannot filter. Crushers and one fan take 1,152 SU at 64 RPM:
three large water wheels. They turn at 4 RPM, so 64 needs four doublings of large cogwheel to small. A
`create:rope_pulley` between the levels makes it a place to visit, and brass turns it into a real elevator in chapter 4.

**Why it is worth it.** Not for raw iron: crushed and washed it gives one ingot, like a furnace. **Ore blocks** give
1.75, so Silk Touch pays. The rest is what no furnace gives: redstone three times in four from iron, quartz one time
in two from gold. And the stage 2 module needs 41 `create:crushed_raw_osmium`, which only this kind of machine makes
in bulk.

| Time | Solo | Team of 4 |
|---|---|---|
| Crush It, Polish It | 2 h | 45 min |
| Big Fan of This | 2 h | 45 min |

### Chapter 3 · Tubes and pipes (stage 2)

**The moment.** The saw arm swings round and a whole tree drops into the chest.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| Tube Amp | `create/electron_tube` | 4 `arffornia:polymer_plate`, 1 `arffornia:energy_lattice`, 12 `create:polished_rose_quartz` | 12 quartz and 96 redstone, side products of the hall. Polishing is by hand, so 12 and no more | `create:electron_tube`, `create:mechanical_saw`, `create:transmitter`, `create:chute` |
| Copper Veins, today *Fluid Pipe* | `create/fluid_pipe` | 4 `arffornia:polymer_plate`, 1 `arffornia:energy_lattice`, 16 `create:copper_casing` | Copper clicked onto stripped logs, the way every casing is made | `create:fluid_pipe`, and gives one lit `create:blaze_burner` |

**No Nether needed yet.** Crushed diorite gives quartz one time in four, so 12 quartz is about 48 diorite. Washing
gold gives more.

**Build: the forester.** A `create:mechanical_bearing` turns an arm with two `create:mechanical_saw` and a chest. A
`create:portable_storage_interface` takes the logs off. `create:super_glue` holds the arm together and needs a slime
ball. Create has its own: `create:dough` and lime dye. The player replants by hand until the Deployer of chapter 5
rides on the arm. The same arm with `create:mechanical_harvester` cuts sugar cane, which chapter 7 eats by the stack.

| Time | Solo | Team of 4 |
|---|---|---|
| Tube Amp | 1 h | 30 min |
| Copper Veins | 1 h 30 | 30 min |

**Unlocks next: the stage 2 module**, 41 `arffornia:relay_core`. That is 75 min of one Assembler. A second Assembler
on the water wheels, through an `arffornia:kinetic_input_port`, halves it for 128 SU.

### Chapter 4 · Fire (stage 3)

**The moment.** The gauge on the boiler climbs, the first piston moves, and the whistle goes off.

**The first fire is a gift.** Brass needs heat. *Copper Veins* gives the team one lit `create:blaze_burner`: enough for the
first brass and a level 1 boiler. **Nobody has to enter a fortress to finish the Create path.** More fire is a choice: an
`create:empty_blaze_burner` is 4 plates and netherrack, and catches the blaze it is used on. Bring three.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| Full Steam Ahead | `create/steam_engine`, **new** | 6 `arffornia:pressure_frame`, 16 `create:fluid_tank` | 3 min of Assembler, 3 of Smelter. The same 16 tanks are the size of a level 4 boiler, so the player learns to make them in bulk | `create:steam_engine` |
| Spout | `create/spout` | 2 `arffornia:pressure_frame`, 32 `create:blaze_cake_base` | Netherrack through the crushers, then egg, sugar and flour under the press: 1 min of press at 64 RPM | `create:spout` |

**Lava without buckets.** A `create:hose_pulley` over a Nether lava lake fills tanks for as long as the lake is large.
Sturdy sheets need it, and each train takes one railway casing.

**Mechanic.** A boiler has three limits and shows the lowest: size, water and heat. One level needs 4 tanks, 10 mB of
water a tick and one burner. Blaze cakes count double, and only the Spout makes them.

**Build: the steam hall.** Four tanks and one burner make a level 1 boiler: 16,384 SU, as much as 32 large water
wheels. A full one is 72 tanks, 9 burners on blaze cakes and 18 engines: 294,912 SU. Few bases need it. Everyone
wants it.

**Why it is fun.** Until now stress was a budget. After this chapter it is a view.

| Time | Solo | Team of 4 |
|---|---|---|
| The first brass. The trip, if wanted, comes on top | 1 h | 30 min |
| Full Steam Ahead | 2 h | 1 h |
| Spout | 2 h | 45 min |

### Chapter 5 · Clockwork (stage 3)

**The moment.** A gold sheet goes round the belt five times and stops being a gold sheet.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| Give Me a Hand | `create/deployer` | 2 `arffornia:machine_core_pack`, 32 `create:brass_casing` | 32 brass: 16 heated mixes, about 1 min of mixer. The last 32 casings the player clicks by hand, since the Deployer then does it | `create:deployer`, `create:mechanical_crafter` |
| Clockwork Arms | `create/mechanical_arm`, **new** | 4 `arffornia:machine_core_pack`, 4 `arffornia:pressure_frame`, 16 `create:precision_mechanism` | About 20 tries at 80 % success. One line of three deployers makes 4 a minute, estimate | `create:mechanical_arm`, `create:rotation_speed_controller` |

**Mechanic.** Assembly in sequence. A mechanism is a gold sheet plus five rounds of cogwheel, large cogwheel and iron
nugget. A failed try is not lost: it comes out as salvage, and the loop needs a filter to throw it out.

**Build: the clock loop.** A belt in a ring, three deployers, a `create:brass_funnel` that lets only finished
mechanisms leave. Then a Mechanical Arm in the middle that feeds all three. It is the first build that people film.

| Time | Solo | Team of 4 |
|---|---|---|
| Give Me a Hand | 2 h | 45 min |
| Clockwork Arms | 3 h | 1 h 15 |

**Unlocks next: the stage 3 module**, 32 `arffornia:matrix_core`. This is where a Create player meets the rest of the
demo. A Matrix Core holds AE2 silicon and fluix, Mystical Agriculture inferium and a Mekanism clump. **It is the
largest place where the Create path is not pure**; see [Never forced](#never-forced).

### Chapter 6 · The railway (stage 4)

**The moment.** You sit on the platform with a friend. The train comes in, loads, whistles, and goes. Nobody drove.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| All Aboard | `create/track_station`, **new** | 12 `arffornia:pressure_frame`, 256 `create:track` | Two deployers and a press make about 40 tracks a minute: 7 min, 57 iron | `create:track_station`, `create:track_signal` |

**What a train needs, and nothing tells you:** bogeys placed at the station on a track, the wagons held by
`create:super_glue`, one `create:controls`, a seat in front of it, and a **driver**: any mob on the seat, or a Blaze
Burner. The player hands the driver a `create:schedule`. The controls cost one mechanism and one railway casing. This
is the page of the guide that decides who goes on. **The railway is a side branch**: chapter 7 does not need it, only
the Great Regulator does. A player who hates trains can still build the sorting office.

**Mechanic.** Stations and schedules, then signals that cut the line into blocks so two trains never meet.

**Build: the ore line.** A mine too far for a belt, 200 blocks or more, and a train that waits until it is full. The
track line stays on: the player lays more than the milestone asked. Where a hill is in the way, a bore: a row of
`create:mechanical_drill` on a moving arm.

**Why it is fun.** It is the first build other teams see. A line can pass by a neighbour, and spec 033's team dock
gives it a place to go.

| Time | Solo | Team of 4 |
|---|---|---|
| All Aboard, and a first line | 6 h | 2 h 30 |

### Chapter 7 · The sorting office (stage 4)

**The moment.** You take 64 brass from a chest. Across the base, a mixer starts.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| Return to Sender | `create/display_board`, moved from stage 2 | 24 `arffornia:polymer_plate`, 128 `create:cardboard` | 512 bamboo or sugar cane: the forester's second job. 128 pulp mixes with piped water are 9 min of one mixer | `create:stock_link`, `create:display_board` |
| The Factory Orders for Itself | `create/factory_gauge`, **new** | 12 `arffornia:machine_core_pack`, 12 `arffornia:energy_lattice`, 32 `create:precision_mechanism` | 40 tries: 8 min of the chapter 5 line. 8 min of Assembler | `create:factory_gauge` |

`create:packager`, `create:package_frogport`, `create:chain_conveyor` and `create:stock_ticker` have no lock of
their own. Without a Stock Link they only move boxes. A frogport needs a slime ball too. Boxes that travel by train go
through a postbox at the station, for example `create:white_postbox`.

**Mechanic.** Three ideas. A box has an **address**, and only the frogport with that name takes it. A Stock Link makes a chest visible to the whole network. A gauge says *keep this many* and
sends the order when there are fewer.

**Build: the gauge wall.** One board of gauges beside a `create:display_board`: brass, tubes, casings, mechanisms.
Each gauge is a workshop. Reading the wall is reading the factory.

| Time | Solo | Team of 4 |
|---|---|---|
| Return to Sender | 3 h | 1 h 15 |
| The Factory Orders for Itself | 3 h | 1 h 15 |

### Chapter 8 · The great regulator (stage 4, the endgame)

**The moment.** The train arrives, the boxes ride the chain, the capsule fills. You are still on the balcony.

| Milestone | Key | Delivery | Why these | Opens |
|---|---|---|---|---|
| The Great Regulator | `create/flywheel`, **new** | 48 `arffornia:pressure_frame`, 32 `arffornia:machine_core_pack`, 128 `create:precision_mechanism` | See the table below. Three products from three workshops | `create:flywheel` |

| Part | Work behind it | One line | Three lines |
|---|---|---|---|
| Mechanisms | 160 tries, 160 gold, 800 cogwheels of each size | 32 min | 11 min |
| Frames and packs, Assembler | 240 crafts | 40 min | 14 min |
| Frames and packs, Smelter | 192 crafts | 32 min | 11 min |

**It can be cheated, and that is fine.** The delivery is 208 items: four stacks. One player can carry them from the
workshops to the capsule. The milestone rewards the workshops. The network is rewarded by *Hands off*, task T8.

The flywheel does nothing but turn. It is a trophy: large, brass, and seen from far away. The real rewards are the
Create title and the achievement of task T8. Locking a trophy departs from a rule of 2026-11-08; see the open question of
the [demo journey](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md#open-for-the-owner).

**Three finals, in order.**

1. **Goods to the Elevator by rail.** See [Signature builds](#signature-builds).
2. **The hands-off launch.** From the choice of a goal, no player touches an item until the launch. The AE2 page has
   the same finish line, reached another way. An achievement, not a milestone.
3. **The weekly contract.** Spec 033 asks one shared goal a week. A factory with gauges answers it in one evening and
   can go on doing so. This is what keeps a finished factory alive.

| Time | Solo | Team of 4 |
|---|---|---|
| Delivery and the rail terminal | 10 h | 4 h |

## Where Arffornia enters

| Arffornia thing | What Create does with it | State |
|---|---|---|
| `arffornia:assembler_controller`, Smelter, Alloy Furnace | Driven by a shaft through `arffornia:kinetic_input_port`: 32 RPM, 128 SU. Same craft time as with fire | Works |
| `arffornia:drive_core` | The mixer makes it cheaper than hands do | Works |
| `arffornia:steel_gear` | Needs a `create:cogwheel`. Every Machine Core Pack holds one | Works |
| Forge Press and Reaction Vat of spec 031 | A natural customer for steam hall rotation | Planned, not used by any milestone here |
| Capsule port of the Space Elevator | Accepts from belts, funnels and packagers what the goal and the next build phase still need (Mods#269). A gauge can read what is inside | Limit tested on the item handler. Hopper, belt, packager and gauge not tested |
| Same port, when the goal is full | Refuses the surplus, so a belt should stop | Refusal tested (Mods#269), belt not |
| Launch by redstone | Closes the hands-off loop | **Missing**, T3 of the AE2 page |
| Noyau port | Takes the module by hand, hopper or pipe, and opens the stage | Works (Mods#269) |

## Bridges to AE2 and Ars Nouveau

Optional recipes under spec 029: never faster, never needed. Gains computed by `alternatives.py` with the five chosen
bridges, C2 to C5 and the Ars power pack, on the dump of the demo pack: **0 error**. C2 and C5 are below 1.1, "not worth a setup": they need new
amounts before they are built, proposed in the demo journey. The full list, with AE2 and Ars Nouveau, is in the [demo journey](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md).

| # | Recipe | Inputs → output | Gain | What is seen in the world |
|---|---|---|---|---|
| C1 | `create:mixing/compat/ae2/fluix_crystal`, already in Create | 1 redstone, 1 `ae2:charged_certus_quartz_crystal`, 1 quartz, 250 mB water → 2 `ae2:fluix_crystal` | None, it saves clicks | A mixer on a water pipe that feeds the network |
| C2 | `assembler/energy_lattice_cell`, **new**, shared with the AE2 page | 1 `ae2:energy_cell`, 4 `arffornia:osmium_lattice`, 1 copper → 2 `arffornia:energy_lattice`, 400 t, **rotation at 64 RPM** | 1.06 | A geared-up shaft from the steam hall into the Assembler |
| C3 | `assembler/machine_core_pack_silicon`, **new** | 3 `arffornia:drive_core`, 2 `arffornia:steel_gear`, 6 `arffornia:waxed_wire`, 3 `ae2:silicon` → 2 `arffornia:machine_core_pack`, 400 t | 1.27 | A millstone grinds certus, a fan through lava smelts it to silicon, on the same belt |
| C4 | `assembler/waxed_wire_magebloom`, 029 E4, stage 3, shared with the other two pages | 2 copper, 1 `ars_nouveau:magebloom_fiber`, 2 honeycomb → 8 `arffornia:waxed_wire`, 400 t | 1.20 | A magebloom field cut by a harvester arm |
| C5 | `assembler/pressure_frame_gem`, **new** | 3 `arffornia:polymer_plate`, 4 `arffornia:crucible_steel_ingot`, 2 `arffornia:gunmetal_ingot`, 2 `ars_nouveau:source_gem` → 2 `arffornia:pressure_frame`, 400 t | 1.08 | Imbuement chambers fed by a Mechanical Arm |

C5 has the most to give, once its amounts are right: the Great Regulator alone asks for 48 frames.
**Measured on the dump of the real demo pack, the material saving on parts is 3 % at stage 2, 17 % at stage 3 and 18 % at
stage 4.** Spec 029 wants 10 to 40 %.

## Signature builds

**1. The Elevator terminal.** A freight station at the foot of the Space Elevator. The train brings boxes,
`create:package_frogport` lifts them onto a chain, a packager opens them against the capsule port, and a
`create:display_board` shows the counts, read from a gauge by a `create:display_link`. The station hall is planned with
a `create:schematicannon`, which has no lock, so a team can share the plan. The screenshot has the rails, the smoke and the Elevator in one frame. No
other server has the Elevator.

**2. The machine row on one shaft.** A steam hall, and one long brass shaft along a wall with six Arffornia machines
on Kinetic Input Ports. A flywheel at the end. Six ports take 768 SU, so a level 1 boiler runs the row with a lot to
spare. It looks like a 19th century mill, which is what it is.

**3. The open day line.** Spec 033 plans an evening where teams visit each other's factories. A small train loop with
a stop in each workshop, a Display Board per stop and a whistle at the gate. The factory becomes the ride.

## Tasks

Sizes as in the plans: S under one agent night, M one night, L two or three. Tasks named "AE2 T2" live on the AE2
page and are not repeated. The order to build them in is in the [demo journey](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md).

| # | Task | Repo | Size | After | Priority |
|---|---|---|---|---|---|
| T1 | **Remove the recipe overrides that name absent mods in the demo pack**: brass, plates, nuggets, wheat flour, mechanism leftovers, `#chipped:andesite`, and Mekanism dusts and ingots. Test: no recipe in the demo gives an item that is not installed | Provisioning | M | | **Done**, Provisioning#82 and #83 |
| T1b | Give one lit `create:blaze_burner` to the team when *Copper Veins* is done, once | Mods, Website | S | | **Must** before chapter 4 |
| T2 | Elevator: Noyau port and refusal of surplus, **done** (Mods#269). Redstone launch | Mods | | AE2 T3 | Should |
| T3 | The 12 milestones of this page in the tree, FR and EN | docs, Website | M | docs#205 | **Must** |
| T4 | Eight guide pages FR and EN: one picture, one build to copy, one "if it does not turn" box. Chapters 1 to 5 first. They must cover: the wheel recipe, glue and slime, gear doublings, catching a blaze, the train's driver, box addresses. Chapters 1 to 5 ship their build as a schematic | Mods | M | T3 | **Must** |
| T5 | GameTest: hopper, belt, funnel, packager and gauge against the capsule port | Mods | S | AE2 T2 | **Must** before chapter 8 |
| T6 | Chunk loading for mines, farms and stations. Trains themselves run in unloaded land, their cargo stops do not. FTB Chunks is set to 25 force-loaded chunks, and loading while offline needs a permission | Provisioning, Playtest | S | | **Must** before chapter 6 |
| T7 | Recipes C2 to C5, C2 and C5 with the new amounts of the demo journey | Mods | S | 029 items a4 and a5 | Should |
| T8 | Achievements *On time* and *Hands off*, and a Create title at the Station, FR and EN | Mods, Website | S | T5 | Should |
| T9 | Checker: count heat, and drop a recipe whose output is from a mod that is not installed | docs | M | docs#205 | Should |
| T10 | Performance: 3 trains, 2 crusher halls and a gauge wall on the test server, against spec 032 | Playtest | S | T1 | **Must** before chapter 7 |
| T11 | Playtest in game: every rate marked estimate, one full delivery by train | Playtest | M | T1, T3 | **Must** |

## Boring, confusing or grindy, and the fix

| Part | Why it hurts | Fix |
|---|---|---|
| Polishing rose quartz | Hold the button, 12 times | 12 and never more by hand. A Deployer with sand paper does it from chapter 5 |
| 32 brass casings by hand | 32 clicks | One time only, and the milestone opens the machine that ends it |
| The blaze trip | A beginner with a wooden sword dies in a fortress | *Copper Veins* gives the first lit burner, so the trip is a choice. The guide says when, with what and how many |
| Precision Mechanisms | 1 in 5 fails and jams the belt | The guide shows the filter first. Salvage is normal, not a mistake |
| 128 mechanisms in chapter 8 | 800 cogwheels of each size: about 600 logs and 400 alloy | The forester and a cogwheel deployer line. By hand it is awful, on purpose, and the page says so |
| Cardboard | 512 bamboo | The harvester arm of chapter 3 |
| Boiler water | A boiler that dies for lack of water looks broken | Guide box: three limits, read the lowest with goggles |
| Trains | The hardest thing in Create to learn alone: glue, seat, driver, schedule | A guide page with one build to copy. First line has one train and no signal |
| Slime | Glue and frogports need it and nobody says where it comes from | Dough and lime dye, on the guide page |
| 41 Relay Cores | 75 min of one Assembler | A second Assembler on the shaft. If the playtest finds it long, lower the module before anything else |
| Lost iron | 64 crushed iron go up in the capsule | 64, not more |

**What stays hard.** Chapter 6 is a wall for a beginner, and it can be skipped. A solo player who stops at chapter 5 has still built a
steam factory, and nothing later is needed to enjoy it.

## Never forced

- Every bridge has a base recipe with fire, and no Create milestone asks for an AE2 or Ars item.
- The **modules** do cross mods. The stage 3 module needs AE2, Mystical Agriculture and Mekanism parts. In a team
  that is what teammates are for. A solo Create player must touch them: *Ore, Tripled*, a Mekanism milestone of
  stage 3, is needed by every team. We keep it: it is one meeting, not a path.
- Others need Create too: Drive Cores need andesite alloy and Machine Core Packs need a cogwheel. A water wheel and a
  mixer are enough.
- Create mechanical crafters ignore milestone locks, decision G1 of the owner. From chapter 5 one crafter can make a
  locked station or gauge early. The AE2 page asks the same question as its Q1. The deliveries still have to be made.

## Checker result

Checked as part of the [common order](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md#checker-result), with the scripts of docs#205 at commit [`8889733`](https://github.com/Arffornia/docs/commit/8889733adbf72e942af8ca6a1ac7676bbb598130) and the recipe dump of the real demo
pack (2026-12-22, Provisioning#83). This page has no order of its own any more, so it has no run of its own.

| Check | Result |
|---|---|
| **The three paths together**, all recipes and base recipes only | **43 of 43 milestones, 3 of 3 modules** |
| Same, magebloom not counted as found in the world | 43 of 43, 3 of 3 |
| Same, with the five bridges added | 43 of 43, 3 of 3. 5 of 5 bridges run |
| `progression_check.py` | 0 error, 0 warning |
| Leaks, items never craftable, missing links | 0, 0, 0 |
| Ordered walk, each stage opened only by its module | Reaches the last milestone |
| Full pack scripts kept, simulated on the 16 Dec dump: `create:` recipes with an absent result removed | 30 of 43, 2 of 3. Falls: 5 of Create, 5 of AE2, 2 of Ars, 1 of Mekanism, and the stage 3 module |

Two things to know about the green lines:

1. `mekanism/purification_chamber` at stage 3 and a module of 32 Matrix Cores are part of the common order. Without the
   chamber the module can be made too early, and the checker refuses it.
2. The checker does not know heat, blazes, the Nether, stress, water or time. Those were ordered by hand.

**In the full pack**, an earlier version of this path passed 399 of 402 on the 16 Dec dump. Three milestones of other mods
need a new link there: `forbidden_arcanus/deorum_nugget` to `ae2/energy_cell`, `fargostalismans/talisman_base_advanced` and
`talisman_base_ultimate` to `create/spout`. Not run again: the demo comes first.

??? note "The twelve milestones, to replay the check"

    | Key | Stage | Requires |
    |---|---|---|
    | `create/crushing_wheel` | 2 | `tutorial/first_automation` |
    | `create/encased_fan` | 2 | `create/crushing_wheel` |
    | `create/electron_tube` | 2 | `create/crushing_wheel` |
    | `create/fluid_pipe` | 2 | `create/crushing_wheel` |
    | `create/steam_engine` | 3 | `create/fluid_pipe` |
    | `create/spout` | 3 | `create/fluid_pipe` |
    | `create/deployer` | 3 | `create/electron_tube`, `create/fluid_pipe` |
    | `create/mechanical_arm` | 3 | `create/deployer` |
    | `create/track_station` | 4 | `create/mechanical_arm`, `create/spout` |
    | `create/display_board` | 4 | `create/deployer`, `create/fluid_pipe` |
    | `create/factory_gauge` | 4 | `create/display_board`, `create/mechanical_arm` |
    | `create/flywheel` | 4 | `create/factory_gauge`, `create/track_station`, `create/steam_engine` |

    Deliveries are those of the chapter tables.

## Player text

One line per milestone on the graph. Existing titles stay unless marked.

| Key | EN | FR |
|---|---|---|
| `create/crushing_wheel` | **Crush It, Polish It.** Two big wheels that find in ore what a furnace burns | **Broyer et faire briller.** Deux grandes roues qui trouvent dans le minerai ce qu'un four brûle |
| `create/encased_fan` | **Big Fan of This.** Blow through water to wash, through fire to cook | **Fan de la première heure.** Souffler à travers l'eau pour laver, à travers le feu pour cuire |
| `create/electron_tube` | **Tube Amp.** Machines that can choose | **Lampe électronique.** Des machines qui savent choisir |
| `create/fluid_pipe` | **Copper Veins**, new. Water where you want it | **Veines de cuivre**, nouveau. L'eau là où tu la veux |
| `create/steam_engine` | **Full Steam Ahead.** Light the burner and stop counting stress | **À toute vapeur.** Allume le brûleur et arrête de compter le stress |
| `create/spout` | **Pour It On**, new. Fill, glaze and make blaze cakes | **À verse**, nouveau. Remplir, napper et faire des gâteaux de blaze |
| `create/deployer` | **Give Me a Hand.** A brass hand that never gets tired | **Un coup de main ?** Une main de laiton qui ne fatigue jamais |
| `create/mechanical_arm` | **Clockwork Arms.** Precision, five rounds at a time | **Des bras d'horloger.** La précision, cinq tours à la fois |
| `create/track_station` | **All Aboard.** Your mine is far away. Not any more | **En voiture !** Ta mine est loin. Plus maintenant |
| `create/display_board` | **Return to Sender.** Every chest can answer the network | **Retour à l'envoyeur.** Chaque coffre répond au réseau |
| `create/factory_gauge` | **The Factory Orders for Itself.** Say how many to keep. It does the rest | **L'usine passe commande.** Dis combien garder. Elle fait le reste |
| `create/flywheel` | **The Great Regulator.** Three workshops, one delivery, no hands | **Le grand régulateur.** Trois ateliers, une livraison, aucune main |

## Changes needed elsewhere

Not made here. This page edits no generator, checker or shared spec.

| Where | Change |
|---|---|
| Generator | A way to pin a graph by hand, as the AE2 page asks. Without it the next run overwrites this page |
| Generator | `create/spout` never behind `ae2/energy_cell` |
| `slice-2026-12.json` | Stages 3 and 4 kept for Create, `mekanism/purification_chamber` and the module of 32 Matrix Cores, same as the AE2 page |
| Checker | T9 |
| Spec 029 | C3 and C5 |
| Full tree | The three links of [Checker result](#checker-result) |

## Choices for the owner

| # | Question | Recommendation |
|---|---|---|
| Q1 | How much of a stage must a team finish? Stages 2 and 3 have 12 milestones each, so 0.6 asks for 8. Create has 4 in each | **0.4 for the demo, at stages 2 and 3**: 5 of 12. A Create fan does their whole path and one more; at stage 3 that one is *Ore, Tripled*, which the module needs anyway. At 0.6 they need four milestones of other mods in each. Taken by the agent, under the owner's delegation of 2026-12-21, reversible |
| Q2 | The last reward: a flywheel, or something only this server has? | **Flywheel now, and the Create title of T8.** A unique trophy block is a good later asset, once players reach it. Whether an end prize may be locked at all is **open**: it waits for the owner, in the [demo journey](https://github.com/Arffornia/docs/blob/main/docs/game-design/demo/index.md#open-for-the-owner) |
