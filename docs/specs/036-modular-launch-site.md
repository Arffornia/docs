# 036 · Modular launch site

| | |
|---|---|
| **Status** | Proposed. Direction from the owner's review of 2026-12-24 (points D1 to D4). The owner also decided that a rocket without enough fuel waits, and accepted the feet of the site, and answered Q2 on 2026-12-25: fuel from the boosters on, if it is logical and useful elsewhere ([Rocket fuel](#rocket-fuel)). Other choices: agent, under the owner's delegation of 2026-12-21, reversible. One question for the owner: [Q3](#question-for-the-owner) |
| **Milestone** | M3 · Gameplay foundations. Step 1 is made for the private beta |
| **Repos** | Arffornia_Mods (site, modules, tutorial), Arffornia_Assets (cut of the ground model), docs |
| **Related** | [025](025-space-elevator-and-builder.md) (Elevator, build phases) · [017](017-progression-model/spec.md) (stages) · [022](022-spectacular-multiblocks.md) · [035](035-gas-port.md) (gas port) · [ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md) · [large multiblocks research](../research/multiblock-state-of-the-art.md) (R1 to R7) · Code read: [Mods#310](https://github.com/Arffornia/Arffornia_Mods/pull/310) at `3af2df06` |

!!! note "Main has moved since this was written"
    The measures below come from an earlier version of the rocket. On `main` the site covers 24 x 30 blocks at every
    stage and only grows upwards.

## Summary

The launch site covers 34 x 38 blocks on the first day and grows by itself to 80 x 41, while players build around it.
Its wheel, tanks and power hall appear on their own, and their ports take nothing.

This spec replaces it with **a launch pad that never gets wider, and small modules the player places**:

1. The **launch pad** is 24 x 26 blocks at every stage. Only its tower and rocket grow, upwards.
2. Four **ready-made modules**, each with one role: quay, return quay, fuel tank, power unit. One item, one click.
3. A module stands anywhere up to 48 blocks from the rocket. It **links by itself**: a team has one pad, so there is
   nothing to choose. The player's pipes, belts and cables plug into the module.
4. At most **one new kind of module per stage**. The first site is the pad and one quay.
5. **Without enough fuel or energy for the flight, the rocket does not take off. It waits.** Only flights with boosters
   ask for the team's own fuel. Every other flight uses starter fuel that comes with the pad and refills by itself.

## The problem, measured

Columns are ground cells the site occupies, counted in `arffornia/rocket/site.txt`, paving included.

| Stage | Box today | Columns today | What appears | Does its new port work? |
|---|---|---|---|---|
| 1 | 34 x 38 | 1,177 | pad, 2 quays, two tanks 11 blocks high behind the tower, floodlights, paths, fences | quays yes |
| 2 | 48 x 38 | 1,389 | wheel and its rope | no |
| 3 | 62 x 41 | 1,991 | fuel depot, 2 quays, more paths | quays yes, fluid no |
| 4 | 80 x 41 | 2,265 | power hall, pylon, reserve tank | no |

![The site today, to scale](036-modular-launch-site/today.en.svg)

- **Growth is the trap.** `SpaceElevatorBlockEntity.grow` adds cells at each stage. If a player built there, the site
  stays small and the team gets a message. Placing the kit only checks the first size.
- **The look promises what the game does not do.** Goals only ask for items (`Want`), so the wheel, the depot and the
  power hall are decor that looks like a duty.
- **The pad itself is not the problem.** Of 4,488 part blocks at stage 1, 4,045 (90 %) already stand in the
  24 x 26 box. The excess is around it, not in it.

## How other games do it

| Game | What it does | What we take | Source |
|---|---|---|---|
| Satisfactory, Space Elevator | One fixed size, 48 x 54 m, for the whole game. Six belt inputs. One per world. It can be dismantled and moved without losing progress | A landmark never changes its footprint | [wiki](https://satisfactory.wiki.gg/wiki/Space_Elevator) |
| Satisfactory, train station | Separate platforms (freight, fluid, empty) snap to the station. A platform apart from it stops working and its power icon goes dark | One platform, one role. A visible "not linked" state | [wiki](https://satisfactory.wiki.gg/wiki/Freight_Platform) |
| Galacticraft | A 3 x 3 pad. The fuel loader and the cargo loader go against its sides | A tiny start, and roles in separate blocks | [pad](https://wiki.micdoodle8.com/wiki/Rocket_Launch_Pad), [loader](https://wiki.micdoodle8.com/wiki/Fuel_Loader), read through search extracts: the site did not answer |
| Advanced Rocketry | The fuelling station is linked to a rocket with a linker tool, 10 blocks at most, and unlinks at lift-off | Range instead of contact. Not the tool, nor the relinking | [TileFuelingStation](https://github.com/zmaster587/AdvancedRocketry/blob/1.12/src/main/java/zmaster587/advancedRocketry/tile/infrastructure/TileFuelingStation.java) |
| Create, stock network | A new block joins a network when its item is clicked on a linked block. Without that it starts a new network | Say "linked" at placing. The extra click is needed only because one player can own several networks | [LogisticallyLinkedBlockItem](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/content/logistics/packagerLink/LogisticallyLinkedBlockItem.java) |
| Immersive Engineering | Fixed templates, formed with the hammer. Wires join machines at up to 16 or 32 blocks | Fixed small machines, joined over a distance | [TemplateMultiblock](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/api/java/blusunrize/immersiveengineering/api/multiblocks/TemplateMultiblock.java), wires in spec 034 ([docs#222](https://github.com/Arffornia/docs/pull/222)) |
| Mekanism | The player chooses the size of a tank, up to 18 x 18 x 18, and puts valves in its walls | Freedom of size suits storage. It teaches nothing about a role | [CuboidStructureValidator](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/CuboidStructureValidator.java#L34) |
| GregTech Modern | A hatch takes the place of a casing in the shape, with a minimum count of casings | Good for experts. A newcomer must read a plan first | [GCYMMachines](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/common/data/machines/GCYMMachines.java) |

No example here grows sideways by itself.

## Options

| | A. Reserved maximum zone | B. Everything free, linked with the Wrench | C. Fixed pad and ready-made modules | D. Modules that touch the pad |
|---|---|---|---|---|
| Idea | Today's site. The kit shows and keeps the 80 x 41 zone | Small core. Post, crane, pipes and modules are blocks the player builds and links one by one | Pad of 24 x 26. Four modules placed in one click, linked by range | Same modules, stuck to the pad's sides |
| A new player understands | Poor. The biggest thing they own on day one, mostly empty and unexplained | Poor. Many blocks, link order, silent errors | **Good.** One module, one role, one at a time | Good |
| Building freedom | Worst. 3,280 blocks of ground kept from the start | **Best** | Good. Only the pad is imposed | Medium. The ring round the pad must stay free |
| Mod updates | Worst. A bigger idea breaks the promise of the zone | Good | **Good.** A new idea is a new module, the pad does not move | Medium. The sides run out |
| Code kept | **Nearly all** | About half. Quays, crane and flight assume fixed places | **Most.** Flight, queue, screen, land checks, quay intake, preview | Most |
| Cost, estimate | 1 night, and the problem stays | 7 to 9 nights | **5.5 nights**, the first one useful alone | 5.5 nights |
| Performance | Worst. All of it drawn all the time | Unknown. Many block entities | **Better.** Modules are culled one by one | Better |
| Claims | One big check, and a growth that can enter a neighbour's land | One check per block | **One check per item, always with a player there** | One check per item |
| Break and move | All or nothing | Piece by piece | **A module moves in ten seconds** | A module moves, round the pad only |

**Recommendation: C.** It is the owner's lead with one difference: the player places finished modules instead of
building them. The choice of place stays with the player, and the first hour keeps only two objects to understand.
The tradeoff against B is that nobody designs their own quay. D is a good variant to come back to if playtests show
that players lose their modules.

## Design

### Tiers

![The proposal at its four tiers, to scale](036-modular-launch-site/tiers.en.svg)

The example base is only there for scale. Every module can stand elsewhere.

| Tier, opened with | Rocket | Tower | New module | Needed for this rocket, and for its flights with boosters |
|---|---|---|---|---|
| 1, stage 1 | short, one engine | 64 blocks | **Quay**, one given | pad and one quay |
| 2, stage 2 | longer, three engines | 72 | **Return quay**, optional | nothing more: it grows by itself |
| 3, stage 3 | two boosters | 80 | **Fuel tank** | a linked fuel tank |
| 4, stage 4 | one more segment | 96 | **Power unit** | a linked fuel tank and power unit |

Ground used at tier 4 with two quays: 788 columns, against 2,265 today. At tier 1: 648 against 1,177.

### Modules

![Footprint of each module](036-modular-launch-site/sizes.en.svg)

| Module (FR) | Role, as the game says it | Size, W x D x H | How many | The player plugs in |
|---|---|---|---|---|
| Launch pad (Pas de tir) | "The rocket leaves from here." | 24 x 26 x 64 to 96 | 1 per team | nothing |
| Quay (Quai) | "Goods for the rocket go in here." | 6 x 4 x 4 | 1 to 4 | hand, hopper, belt, pipe, AE2 bus into its blue item port |
| Return quay (Quai retour) | "What the rocket does not need comes out here." | 6 x 4 x 4 | 0 or 1 | hopper, belt or pipe on its orange item port |
| Fuel tank (Réservoir) | "Hydrogen in, fuel for the big flights." | 6 x 6 x 13 | 0 or 1 | a gas pipe or a gas tank held in hand, on its gas port |
| Power unit (Groupe électrique) | "Energy for the biggest rocket." | 8 x 7 x 8 | 0 or 1 | energy cable, Create shaft, or furnace fuel |

| Module | What it shows when working | Resting or in trouble |
|---|---|---|
| Quay | piles slide out, the board counts `32 / 64` | board shows the next item wanted. No goal: "Choose a goal at the launch post" |
| Return quay | items come out from behind the curtain | curtain closed, board empty |
| Fuel tank | the outside gauge climbs with the real amount | gauge low. Looking at it: `Fuel tank · 12 / 16 buckets for the next flight · linked` |
| Power unit | three columns light up row by row with the real charge | needle at rest |
| Any of them | a small lamp on its foot is lit | lamp off, and the reason when looked at |

**One control post, on the pad.** The launch post belongs to the pad and is the only place that opens the screen. It uses
the console validated on 2026-12-19. The separate module port beside it goes away: the quay takes the stage module's
items too and passes them to `NoyauPort.deliver`, so the crash-safe path to the website does not change. A remote launch
button may come later; it is not in this spec.

**The quay stores nothing.** It hands each item to the pad's storage, as `QuayIntake` does today. If the pad's chunk is
not loaded, the quay refuses and pipes back up. No item can be lost or doubled in between.

**The return quay** gives back `surplus`: what lies in the storage after the team changed its goal. Today only a button does.

### Linking and range

![Range of the modules](036-modular-launch-site/range.en.svg)

- **Range:** 48 blocks from the rocket's axis to the middle of the module, measured flat, and 32 blocks up or down. That
  is three chunks: far enough to put a quay in a workshop, near enough to stay loaded with the pad.
- **Link:** automatic, with the team's only pad. Placing says "Quay linked to your launch pad".
- **What is seen:** each module has a hatch at its foot, and so has the pad. The line between them is buried, so it never
  crosses a building. A coloured line shows on the ground while a player holds a module or the Wrench, for the players
  who hold it only.
- **Preview:** green when everything fits. Red names the reason: "Too far: 61 blocks, 48 at most", "3 blocks in the way",
  "This land belongs to another team", "Your team already has a fuel tank".
- **The crane** always picks goods up at the same hatch, inside the pad's box, front left. Goods go down at the quay and
  come up there. Today it reaches out to each quay, which only works with fixed quays.

### Which flights need fuel

One rule for the player: **the boosters burn your fuel.** The mod already sizes each flight, in `sizeOf` of Mods#310.

| Flight | Boosters | Fuel and energy |
|---|---|---|
| Any flight at stages 1 and 2 | no, the rocket has none | starter fuel, always there |
| Ordinary goal, from stage 3 | no, they stay on the tower | starter fuel, always there |
| Big goal, from stage 3: three kinds of item or more, or two goals or more depend on it | yes | 16 buckets. From stage 4: 32 buckets and 200,000 FE |
| Goal that opens a stage, from stage 3 | yes | same as a big goal |
| First flight after a module delivery opened a stage | yes, if the rocket has them | what its goal asks for, nothing more. The bigger show is a gift |

- In the tree of the private demo, 10 of the 12 goals of stage 3 are big, and 5 of the 12 of stage 4. The fuel tank is
  therefore the first thing to build at stage 3. That is what "it waits" means for the game, and [Q2](#question-for-the-owner)
  asks for it plainly.
- **The need follows the goal and the open stage, never the rocket's form.** Taking the tank down does not avoid the fuel.
- The goal list shows the need before the team picks a goal: "Boosters: 16 buckets".

### When the rocket waits

The goal's items stay aboard and the **Launch** button stays off. There is one button, and no way to leave without the
fuel. When the need is met, the button lights up and the team gets one message. The rocket never leaves by itself.

| Case | What the post says (EN / FR) |
|---|---|
| No fuel tank | "The rocket waits for its fuel. Craft a fuel tank and place it within 48 blocks." / « La fusée attend son carburant. Fabrique un réservoir et pose-le à moins de 48 blocs. » |
| Not enough fuel | "The rocket waits: fuel 12 / 16 buckets. Bring hydrogen to the tank: an Electrolytic Separator makes it from water." / « La fusée attend : carburant 12 / 16 seaux. Apporte de l'hydrogène au réservoir : un séparateur électrolytique en tire de l'eau. » |
| No power unit | "The rocket waits for energy. Craft a power unit and place it within 48 blocks." / « La fusée attend de l'énergie. Fabrique un groupe électrique et pose-le à moins de 48 blocs. » |
| Not enough energy | "The rocket waits: energy 140,000 / 200,000 FE. Burn coal in the power unit, or plug in a cable." / « La fusée attend : énergie 140 000 / 200 000 FE. Brûle du charbon dans le groupe électrique, ou branche un câble. » |
| Module in a chunk that is not loaded | "Fuel tank not in sight. Go near it." / « Réservoir hors de vue. Approche-toi. » It is unknown, not missing (rule R3) |
| Under each of these, when such a goal is open | "Meanwhile, a goal without boosters can leave." / « En attendant, un objectif sans boosters peut partir. » |
| Ready | "Fuel 16 / 16. Ready to launch." / « Carburant 16 / 16. Prête à partir. » |

- **Both needs missing:** two lines, one per need.
- **The goal counts at the click** (ADR 0017), and the click needs the fuel. So a waiting rocket is a goal not yet done.
- **Fuel is taken at the click**, on the server, in the same tick as the goal's items, and only once the goal is
  accepted. A refused goal costs nothing. One flight at a time, so no flight ever waits in the air for fuel.
- **Changing goal while waiting is free.** The items already given stay in the storage, or leave by the return quay if there
  is one.
- **Items go in as usual** while the rocket waits, so the wait is never lost time.
- **No quay left:** goods can still be put in by hand from the launch post's screen.

### Nobody is stuck for good

| Way to get stuck | Why it cannot happen |
|---|---|
| No tank or no power unit | Both are crafted at a crafting table as soon as their stage is open. No goal unlocks them, and no goal asks for them |
| Their recipe needs something behind a big goal | Forbidden. They use machine casings, ports and a firebox only. In the demo pack, the fuel tank's gas port needs the ore doubling goal, which every team has done by stage 2. All the rest can be made in a fresh world with no goal done (checked with `recipe_graph.py`) |
| No pipe, no cable | Hydrogen travels by hand: one Basic Chemical Tank carries 64 buckets, two to four flights. The separator takes its water from buckets. For the power unit, the firebox burns furnace fuel by hand: at 20 FE a tick, one flight takes 6.25 coal and 8 min 20 s |
| No way to make hydrogen yet | Proven for the demo pack, blocked today in the full tree. See [Nobody stays stuck](#nobody-stays-stuck) |
| Module lost, in lava for example | It is crafted again, as many times as needed. "One per team" counts placed modules |
| Starter fuel empty | It is not an amount to manage. The flight cycle already refuels the rocket before the post opens again, so it is full whenever the rocket stands ready. It runs on the world clock, also with nobody there |
| Module out of a loaded chunk | It is within 48 blocks. A player who walks to it loads it |
| Fuel taken, then a crash | Fuel, items and goal change in the same server tick. The recovery that keeps the goal's items safe today must cover the fuel too |
| A stage opened by a module delivery | Its gift flight asks for nothing more than its goal |
| A world that reached stage 3 before the tank existed | It receives a full tank, see [Migration](#migration) |

**Release rule:** a need ships in the same version as the module that meets it. Before step 3 no flight asks for fuel, before
step 5 none asks for energy. The amounts are data, and 0 turns a need off if a server gets into trouble.

### Proof that the tree can be completed

Some goals now depend on fuel and energy, so the completability check must include them. Step 3 adds to
`recipe_graph.py check`, run in CI by `progression-proof` and `slice-proof`:

| Check | Fails when |
|---|---|
| Every tree: the fuel tank and hydrogen with stage 3 open, for **every legal way to get there** and no goal of stage 3 done | the tank's item, the separator, hydrogen, a chemical tank or a wind generator cannot be made |
| Same for the power unit with stage 4 open | its item or one furnace fuel cannot be made |
| Both, with the alternative recipes left out | the base route is missing |
| Every goal that flies with boosters | it is counted as completable without the module and its input |
| Every goal and every stage module | it asks for a fuel tank or a power unit, or unlocks one |

The size rule moves to one place that the mod and the check both read, or the two will drift. Steps 1 and 2 change
nothing in the proofs.

### Fuel and energy

| | One flight with boosters, stage 3 | One flight with boosters, stage 4 and later | The module holds |
|---|---|---|---|
| Fuel | 16 buckets | 32 buckets | 64 buckets |
| Energy | none | 200,000 FE | 400,000 FE |

- Starting values, to tune in playtests. A big flight and its loading take about 6 minutes, so 200,000 FE is about 27 FE
  a tick and 32 buckets about 90 mB a second if the team launches without a pause.
- **What a module holds is at least one flight of the highest need.** A unit test checks it, or a rocket would wait for ever.
- **Fuel is hydrogen**, made from water by Mekanism's Electrolytic Separator. The tank accepts nothing else. The reasons, the
  numbers and the proof are in [Rocket fuel](#rocket-fuel). This replaces "fuel is water" of the first version.
- **The power unit accepts several sources** at the same port position, like our machines: energy cable, Create rotation,
  or a firebox with furnace fuel. No mod is forced.

### What is given at the start, and how it is said

The two tall tanks behind the tower and the ground pipes go away. The pad keeps one visible fluid system: the two hoses on
the tower that fill the rocket. It is part of the pad, always full, and the post says so once, when the pad is finished:

> **Starter fuel, given with the pad.** It refills by itself and is enough for every flight without boosters. Boosters come at stage 3, with a tank of your own.

The first quay is given with build step 1. The return quay, the tank, the power unit and the extra quays are crafted at a
crafting table once their stage is open. Each recipe uses machine casings and the port the module carries, so the item
already tells what it does. No goal unlocks these recipes. Amounts are set with step 3, in line with the costs of spec 025.

### What becomes decoration

| Today | Becomes |
|---|---|
| Lamps | Removed. Players use the lamps of the pack. The tower's own floodlights stay, so the pad is lit at night |
| Stone paths, kerbs, studs | Removed. The ground stays the player's |
| Fences, barriers, signs with a cross, staked plots | Removed. The preview and the launch post say what comes next |
| Strips on the ground that look like rails | Removed. In the model they are drains, `gr_drain`, which is probably what the owner saw |
| Great wheel | A decoration block, 8 x 7 x 5, "Great wheel: decoration, it does nothing". Step 5 |
| Tank garden, fuel depot, pylon | Not shipped. The reserve tank's model becomes the fuel tank, the power hall's becomes the power unit |

### Breaking and moving

- Breaking any block of a module takes the whole module down and drops one item, with its fluid or charge kept in it. One
  code path, guarded, so it drops once (rule R6). Pistons and contraptions cannot move it (R7).
- Moving is break and place. It is allowed at any time, even during a flight: the flight's size is frozen at the click.
- A tier that lost its module goes back to the smaller rocket when the rocket is at rest, and returns with the module.
  Flights with boosters wait until then.
- Only the owning team and operators can break a module.
- Breaking the launch post takes the pad down and refunds it, as today. The modules stay, unlit. A new pad in range links
  them again.

### Land and claims

- Each placement checks every cell with `SiteLand.problem`, for the player who clicks. Nothing else is ever added sideways.
- The pad still grows upwards. Its preview shows the final 96 blocks from the first day. A roof in the way stops the
  growth, never breaks, and the message gives the number of blocks and the place, as today.

### Updates of the mod

1. **The pad's box, 24 x 26, is a contract.** A test fails if any tier puts a cell outside it.
2. **A new function is a new module.** The pad does not change.
3. **A released module keeps its footprint.** A bigger one is a new item, and the old one keeps working.
4. **The needs of a tier are data.** A raised need applies to rockets not yet reached, never to one a team already has.
   It never goes above what the module holds.

### Performance

- The baked mesh is split in one mesh for the pad and one per kind of module. Copies of a quay share a mesh.
- A module out of view is not drawn. Today the whole ground is drawn with the tower.
- The rocket budget is 4 draws, 6 at most. A module costs one more draw while it is in view, so up to 5 more with
  two quays and one of each. The budget must say so. `/arffornia bench rocket` is run before and after step 2.
- Parts stay plain blocks. A module does not tick: it acts when items, fluid or energy arrive.
- Part blocks around the pad at stage 4 fall by about 2,000 (7,065 today, 4,988 over the pad's box).

### In the code

| Today | Change |
|---|---|
| `RocketMotion`, `RocketShow`, `RocketPad`, `LaunchQueue`, camera, smoke, sounds | Kept. The crane gets one pick-up point; the reference poses are baked again |
| `RocketSite`, `site.txt`, `bake.py` | One part for the pad, one per module kind |
| `ElevatorLayout` | Pad only. Tiers differ in height |
| `ElevatorSite`, `ElevatorPreview`, `SiteLand`, `SiteClaims`, `ElevatorClearance` | Kept, called with a module's cells too |
| `SpaceElevatorBlockEntity.grow` | Upwards only |
| `LaunchState`, `launchState`, `handIn` | Two more reasons to wait, fuel and energy, after `MISSING`. The same check on both sides. `handIn` takes the fuel with the goal's items |
| `QuayIntake`, `QuayHand`, `Want` | Kept. Called by the quay module, which finds its pad |
| `PlacedElevators` | A sister list, `SiteModules`: team, kind, position. The pad reads it, and never scans the world |
| `NoyauPort` | Kept. Reached through the quay |

## Rocket fuel

Added on 2026-12-25 after the owner's answer to Q2. Numbers come from the recipe dumps of 2026-12-22, and from the code and
the settings of Mekanism 10.7.14.79, the version of both packs. One bucket is 1,000 mB. Mekanism counts in joules: 2.5 J are 1 FE.

### When

The boosters come with stage 3, at tier 3 of the site. **Before that no flight ever asks for fuel.** The post says
"Starter fuel: full. It refills by itself." / « Carburant de départ : plein. Il se remplit tout seul. »

When stage 3 opens, the post adds one line: "Boosters burn hydrogen. Build a fuel tank for the big goals." /
« Les boosters brûlent de l'hydrogène. Construis un réservoir pour les gros objectifs. »

What a team of three owns by then, in the demo pack:

| Sure, whatever it skipped | Likely |
|---|---|
| Smelter, Assembler, Create press and mixer, heat generator, metallurgic infuser, enrichment chamber | ME storage, Create fluid pipe, crushing wheels, farm |
| Fluids: water, lava, wood tar | |

Ore doubling is sure because stage 2 asks for 6 goals of 7, and First storage network cannot be done without it.

### Which fuel

| | **Hydrogen from water** | Wood tar | Biodiesel from crops |
|---|---|---|---|
| Sense to a curious player | Strong: real rockets burn it | Weak: tar is glue here | Good for a truck |
| New machines | 1 separator, 1 or 2 generators | none, the Smelter makes it | squeezer, fermenter, refinery |
| What it teaches | electricity, gas, two products to use | nothing new since stage 1 | farming, three large machines |
| In both packs | **yes** | yes | no, full pack only |
| 16 buckets cost | 16 buckets of water, 3.2 MJ | 256 logs, 64 Smelter runs | about 100 sugar cane and 100 wheat seeds, 3.4 MJ, and a saltpeter catalyst |
| Used elsewhere | ore, power, jetpack | three Assembler parts, never burnt | generators, full pack only |
| Automated in one evening | yes, estimate | yes | doubtful |

**Hydrogen wins.** Tar has a real use, but it is always the same one, an ingredient, and one flight would take the tar of 160
polymer plates. Oil needs PneumaticCraft or Oritech, which the demo pack does not have.

### What else it is good for

The separator turns 2 mB of water into 2 mB of hydrogen and 1 mB of oxygen. Both have a use:

| Use | Numbers | When, demo pack |
|---|---|---|
| **Oxygen: more metal from ore** | The Purification Chamber gives 2 ingots per raw ore, against 4 for 3 in the Enrichment Chamber. It takes about 200 mB per raw ore. The oxygen left by one flight treats 40 raw ores: 80 ingots instead of 53 | stage 3, goal *Ore, Tripled* |
| **Oxygen: the module of stage 3** | Each Matrix Core needs one osmium clump, and only that chamber starts the clump chain. 32 cores take 16 raw osmium and 3.2 buckets of oxygen. Without a separator, that is 320 flint | stage 3, for every team |
| **Hydrogen: power** | 100 mB with 2 bio fuel give 100 mB of ethene, worth 2.82 MJ in the Gas-Burning Generator. The same 2 bio fuel give 0.14 MJ in a Bio-Generator: **20 times less** | from stage 2 |
| **Hydrogen: the jetpack** | 1 mB per tick of thrust. A full jetpack holds 24 buckets, 20 minutes | stage 4, goal *Ready for Take-off* |

Not counted: hydrogen burnt directly gives back exactly what it cost, 200 J per mB. That is a battery, not a source of power.

In the full tree the purification chamber and the jetpack also open at stage 3, but the chamber that makes ethene only at stage 6.

### Amounts

| Flight | Fuel | One separator at full speed, 400 J a tick | One wind generator at height 100, about 170 J a tick |
|---|---|---|---|
| Every flight at stages 1 and 2, ordinary goals later | 0 | | |
| Boosters, stage 3 | 16 buckets | 6 min 40 | about 16 min |
| Boosters, stage 4 and later | 32 buckets | 13 min 20 | about 31 min |

- **The tank holds 64 buckets:** four flights of stage 3 or two of stage 4. That is also one Basic Chemical Tank.
- **Two wind generators at height 150** run a separator at full speed. They burn nothing, which matters: early energy is hard
  for beginners. On charcoal alone one flight would take about 3,600 pieces, from what the robot player measured (8 give
  about 7,000 J).
- A flight with boosters and its loading take about 6 minutes, so one small factory keeps up with stage 3.
- **Opening stage 4** in the demo takes 5 goals of 12. Two have no boosters, so at least three flights burn fuel: 48 buckets, 20
  minutes of one separator. It runs while the team makes the parts.

### Nobody stays stuck

Checked with the code of `recipe_graph.py`, base recipes only. "Fuel in reach" means the separator, hydrogen, a chemical tank, a
wind generator, a cable, a gas pipe and a machine casing can all be made. Amounts and time are not part of this check.

| Tree | Question | Result |
|---|---|---|
| Demo | Every legal way to open stage 3: 6 or 7 goals of stage 1, then any 5 of stage 2 | 322 ways, fuel in reach in **all** |
| Demo | The 10 goals of stage 3 with boosters, on their own prerequisites | **10 of 10** |
| Demo, must fail | Without the ore doubling goal | fails, as it should |
| **Full tree today** | Stage 3 open, all earlier goals done | **not in reach.** The separator opens at stage 5, its core at stage 4 |
| Full tree, six items never locked | The 46 goals of stage 3 | 46 of 46, and all 369 goals still pass |

- The six items are the Electrolytic Separator, its core, the Basic Chemical Tank, the Energy Tablet, the Basic Universal Cable
  and the Basic Pressurized Tube, which the gas port is made from.
- **In the full tree every goal of stage 3 asks for three kinds of item, so all 46 count as big.** Nothing could leave without
  fuel. The size rule needs another threshold there before the need is turned on.
- Until both are done, the need stays at 0 in the full pack (D14).

### What to build, and when

**After the private beta.** Its three evenings end when stage 2 opens, so no beginner would see the fuel, and the
beta must not grow. A faster team that reaches stage 3 sees boosters that ask for nothing, as the release rule says.

| Order | Work | Nights |
|---|---|---|
| 1 | Quay as a module, step 2 of [Steps](#steps). It brings the placing, the range and the link that the tank reuses | 1.5 |
| 2 | Fuel tank with a gas port, the need at the launch, the texts, the check in CI, demo pack only. The gas port exists since Mods#297 | 2 |
| 3 | Full tree: six items never locked, another size rule, then turn the need on | 0.5 |

**Later, only if players ask:** the power unit of stage 4, step 5 of [Steps](#steps). Making hydrogen already costs energy, so the
second need may add nothing.

**Never:** fuel before the boosters, liquid oxygen as a second need, a fuel machine of our own, several fuels of different
quality, fuel that leaks or explodes, fuel sold in the shop.

## Player experience

![What the player sees and does](036-modular-launch-site/strip.en.svg)

The tutorial `first_steps` gains one step after the foundation: "Place your quay". Its hint gives the range, and the
buried line shows on the ground. The launch post's screen gets a **Site** page: one line per module, its state, and what the next
rocket needs.

## Migration

- Layout number 3. Only the production world is kept (owner, 2026-12-23), and it may hold sites of any earlier number.
- **A tower from before the rocket:** taken down and refunded, as Mods#310 already does.
- **A site of layout 2:** on load, cells outside the pad's box are cleared, by the same path that repairs a site today. Its
  quays become quay modules in the same place, so pipes keep working. A site at stage 3 or more gets a full fuel tank
  item, at stage 4 a full power unit item, at the launch post. Full means 64 buckets and 400,000 FE, two flights at
  stage 4. The first goal with boosters says where the item is.
- Storage, build phase, flight and goal are untouched.
- `level` on `RocketPad` stays in the save. It now means the rocket's form.

## Testing

| What | How |
|---|---|
| The pad's box is never left, at any tier | Unit test on `site.txt` |
| A site surrounded by blocks at one block's distance reaches tier 4 | GameTest |
| Placing: too far, blocked, foreign claim, second tank | GameTest, one per refusal |
| Quay with the pad's chunk unloaded refuses and loses nothing | GameTest |
| Break, explosion and `/setblock` drop one item with its contents | GameTest |
| Goal without boosters launches at stages 1 to 4 with no tank, an empty tank and no quay, twenty times in a row | GameTest |
| Goal with boosters: no tank, one bucket short, then full. The first two refuse and take no item and no fuel, the last launches | GameTest at stages 3 and 4, and the same for energy |
| Tank taken down, tank not loaded: the flight waits and the text says which | GameTest |
| Fuel is taken once, at the click, also with the crane still loading. A goal the server refuses takes nothing | GameTest |
| Hydrogen carried in a chemical tank and coal by hand are enough for a flight at stage 4 | GameTest |
| Without Mekanism no flight asks for fuel, and the server starts | CI start without Mekanism, as for the gas port |
| A stage opened by a module delivery: the next ordinary goal needs no fuel | GameTest |
| Changing goal while waiting loses nothing | GameTest |
| A module holds at least the highest need | Unit test on the data |
| The tree is completable with fuel and energy | `make progression-proof slice-proof`, with a fixture that must fail: a tank behind a big goal |
| Every waiting text fits, French and English | `mc-ui-check` |
| Layout 2 to 3 keeps items and quays | GameTest |
| A newcomer says where goods go and what comes next, from pictures only | `ux-evaluator`, French and English |

## Steps

One night is one night of agent work. These are estimates, not measures.

| # | Step | Done when | Nights |
|---|---|---|---|
| 1 | **Small site.** `bake.py` leaves out the wheel, tanks, depot, power hall, lamps, paths, fences, plots and the two side quays. The two front quays stay where they are. One launch post. The site only grows upwards | The site covers 24 x 30 at every stage. Existing tests pass. The demo walk is replayed with new pictures | 1 |
| 2 | **Quay as a module.** Item, preview, range, automatic link, buried line, fixed pick-up point for the crane, tutorial step, layout 3 | A quay 40 blocks away feeds a launch. First site: pad and one quay | 1.5 |
| 3 | **Fuel tank.** Rocket form follows the modules, waiting states, Site page, fuel in the completability check | A team goes from stage 3 to stage 4 with hydrogen carried by hand. The proof is green for the demo pack | 2 |
| 4 | **Return quay** | Surplus leaves by a hopper | 0.5 |
| 5 | **Power unit and great wheel** | A flight at tier 4 with each of the three sources, coal by hand included. The proof has energy | 1 |

**Private beta:** step 1 alone answers "too big", "too many zones" and "it grows on my base", without any new rule to
learn. Steps 2 and 3 are wanted before a team reaches stage 3. Until step 3, the boosters come with stage 3 by
themselves and no flight asks for fuel.

**The rocket's shape is open.** None of the four shapes shown on 2026-12-24 was chosen, and a new round is under way. It keeps a
core and two boosters, which is all this spec needs. The feet of the site are accepted. Both fit as long as nothing
solid leaves the 24 x 26 box: 12 blocks to each side of the rocket, 14 behind, 12 in front.

## Decisions

| # | Decision | Why | By |
|---|---|---|---|
| D1 | Option C, fixed pad and ready-made modules | See [Options](#options) | agent, delegation of 2026-12-21, from the owner's lead D4 |
| D2 | Automatic link, no tool | One pad per team leaves nothing to choose | agent, same |
| D3 | Range 48 blocks | Three chunks | agent, same |
| D4 | No rotation module | The power unit accepts rotation. The wheel was the zone nobody understood | agent, same |
| D5 | (superseded by D13) Water as the fuel | Never force another mod | agent, same |
| D6 | No lamp or path of our own | The pack has them, and the owner asked for them | agent, same |
| D7 | Without enough fuel or energy for the flight, the rocket does not take off. It waits | "If there is not enough fuel, well, it does not take off" | **owner**, 2026-12-24 (was Q1) |
| D8 | Feet of the site accepted. Two boosters and a core stay | Owner's choice on images | **owner**, 2026-12-24 |
| D9 | Starter fuel covers every flight without boosters, at every stage | A new team must never wait for something it cannot build yet | agent, delegation of 2026-12-21, reversible |
| D10 | Tank and power unit need no goal, only their stage | Otherwise fuel could lock itself | agent, same |
| D11 | The rocket never leaves by itself when the fuel arrives | The owner wants the launch to be a button | agent, same |
| D12 | Only flights with boosters ask for the team's fuel, so never before stage 3. The fuel must be logical and useful elsewhere | "If it is only from the boosters on, yes, why not ask players to build a fuel factory, if it is logical and if that fuel is used elsewhere too" | **owner**, 2026-12-25 (was Q2) |
| D13 | The fuel is hydrogen from water | The only chain of both packs with strong uses elsewhere, and the module of stage 3 already needs the oxygen made with it | agent, delegation of 2026-12-21, reversible, [Q3](#question-for-the-owner) open |
| D14 | The need is 0 in the full tree until its fuel chain opens by stage 3 | Today the separator opens at stage 5: every goal of stage 3 would wait for ever | agent, same |

### Question for the owner

**Q3. May the rocket need Mekanism from stage 3 on?** Your rule of 2026-12-09 says that a machine never forces another mod's
energy. Hydrogen comes from Mekanism only.

- **Yes (recommended).** The team already uses it: ore doubling cannot be skipped at stage 1, and the module of stage 3 asks for
  a Mekanism part made with oxygen. The fuel adds one machine to what they own.
- **No.** Then no fuel at all. Water poured in a tank, the first version, has no use elsewhere and teaches nothing.

**Q2, answered on 2026-12-25 (D12).** Which flights ask for the team's own fuel? Every flight with boosters, which was option A.
The other options were only the flight that opens a stage, and every flight from stage 3.

## Not verified

- Nothing here was built or tried in the game. Sizes come from the model of Mods#310.
- The fuel tank and power unit overhang their footprint by 0.2 block in today's model: a small trim is needed.
- Frame cost of the split mesh.
- Fuel, energy and firebox rates are starting values. Nobody has played them.
- The count of big goals comes from the pinned demo tree and the size rule of Mods#310, computed, not seen in the game.
- The completability check in CI does not read fuel or energy yet. The fuel results above come from a one-off run of its code.
- Hydrogen times come from Mekanism's code and default settings. Nobody has built this factory in the game, and "one evening" is
  an estimate.
- The pictures are plans and diagrams, not screenshots.
