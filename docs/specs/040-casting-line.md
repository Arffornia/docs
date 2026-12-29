# 040 · Casting line

| | |
|---|---|
| **Status** | Proposed. The owner asked for the line on 2026-12-23 and wants this sheet and an animation before any code ([decision log](../decisions/log.md)). Every other choice here is an agent proposal, reversible. Nothing was built or played |
| **Milestone** | M3 · Gameplay foundations, **after the private beta** |
| **Repos** | Arffornia_Mods (blocks, items, recipes, tests), Arffornia_Assets (models), docs (this page, catalogue, checker) |
| **Related** | [002](002-machine-framework.md) ports · [028](028-first-arffornia-materials.md) steel and gears · [029](029-cross-mod-alternatives.md) alternative recipes · [038](038-bell-and-great-wheel.md) next machines · spec 032 budgets ([docs#196](https://github.com/Arffornia/docs/pull/196), not merged) |
| **Data** | [`recipes.jsonl`](040-casting-line/recipes.jsonl), [`items.jsonl`](040-casting-line/items.jsonl), [`machines.json`](040-casting-line/machines.json) |

## Summary

Molten steel pours into a mould that rides a Create belt. The mould is dipped in oil or water, or cools on the belt. A
hammer knocks it open, the part hops out, and the mould goes round again.

Three new blocks, three moulds, one new fluid. The furnace is the Smelter players already have. Belts and depots are
Create's own. The line makes parts that the Assembler already makes, with other materials. It is never required and never
faster.

## The player's story

| # | Moment | What the player sees and does |
|---|---|---|
| 1 | **The first pour** | They put a mould on a depot under the tap. A thread of white metal falls, the mould fills and glows. They pick it up |
| 2 | **The first dip** | They set it on the trough. It sinks, the water boils, steam goes up, a black mould comes back. One click with the Wrench and a crusher jaw falls out |
| 3 | **The belt** | They replace their own hands with a belt, and the depot with the hammer. The first part arrives with nobody near it |
| 4 | **The loop** | Empty moulds come back to the tap. The player adds a second trough and mixes gear, jaw and frame moulds on one belt. Each takes its own bath |
| 5 | **The bottleneck** | Frames wait under the hammer, still red. The player reads it by eye, makes the belt longer, and the line runs smoothly |

**Why it beats a slot and a progress bar.** The state of the work is on the object: colour says hot, steam says dipped,
black says ready. A jam is a place, not a status line. Every improvement is a change to the building: a longer belt, a second
tap, a better loop. No screen is opened.

## The parts

| Part | Size | What it does | Power |
|---|---|---|---|
| Smelter, existing | 3 x 3 x 3 | A new recipe melts blister steel. The metal waits in its 4,000 mB tank, behind the fluid output port | Firebox or rotation, as today |
| Molten channel, existing | 1 block, up to 8 in a row | Leads from the port to the tap. Today it is only drawn by the Alloy Furnace | None |
| **Casting Tap**, *Bec de coulée* | 1 block | Pours one mould's worth, 40 ticks, then waits until 200 ticks after the start of the pour | None |
| **Quench Trough**, *Bac de trempe* | 1 block, in line with the belt | The mould enters on one side, sinks for 60 ticks, leaves on the other. Tank of 1,000 mB, filled by bucket or pipe | None |
| **Knock-out Hammer**, *Marteau de démoulage* | 1 block, shaft through it | Opens a ready mould in 40 ticks. The part goes out through its front, the mould stays on the belt | 32 RPM, 4 SU per RPM, like the kinetic port |
| **Moulds**: gear, jaw, frame | Items, stack of 1 | Say which part is cast. Not consumed | |
| Belt, depot, funnel | Create | Carry and hold | Rotation for the belt |

### Heights

Create looks for a processing block **two blocks above the belt**, with nothing solid in between. The tap and the hammer
follow this rule, so they behave like a spout and a press.

```text
y=2   Smelter port ─ channel ─ tap ┐        hammer ─ shaft
y=1   Smelter foot        (air, metal falls)  (air, head falls)
y=0   one row of bricks ....... belt ─ trough ─ belt ─ belt → loop
```

The Smelter's fluid port sits in its middle layer. **The Smelter must therefore stand one block above the belt's floor.**
Ponder, the guide and the first pour must show that step. A Smelter on the ground still works if the belt runs in a trench.

### What the player may rearrange

- The tap stands against any fluid output, or at the end of 1 to 8 channels, corners allowed.
- Troughs go anywhere between tap and hammer, in any order. A mould slides across a bath that is not its own.
- Air cooling is a length of belt. A belt at 32 RPM moves 1.3 blocks a second, so 400 ticks take 27 blocks, or 13 at 16 RPM. A loop or
  a short wait under the hammer does the same.
- Several taps on one belt, several belts on one Smelter, a depot in place of any belt.
- The hammer's front can face a depot, a belt, a chest or a funnel. The Wrench turns it.

It is **not** a multiblock definition: no controller, no plan to complete, no Wrench to form it. The freedom of layout is the
game here.

### What is reused

Class names were read in `create-1.21.1-6.0.6.jar` with `javap`. Ours were read on Mods `main` f9afc047.

| Need | Reuse |
|---|---|
| Stop an item under a block | `BeltProcessingBehaviour`, with `whenItemEnters` and `whileItemHeld`. They return `ProcessingResult.PASS`, `HOLD` or `REMOVE`. Works the same on belts and depots |
| Change the item on the belt | `TransportedItemStackHandlerBehaviour.handleProcessingOnItem` with `TransportedResult.convertTo` |
| Example to follow for the tap | `SpoutBlockEntity` (`onItemReceived`, `whenItemHeld`) |
| Example to follow for the trough | `ItemDrainBlockEntity`: one held `TransportedItemStack`, one `ItemDrainItemHandler` per side, `DirectBeltInputBehaviour` in, `SmartFluidTankBehaviour` for the bath |
| Example to follow for the hammer | `PressingBehaviour` and its `PressingBehaviourSpecifics`; `KineticBlockEntity` for the shaft |
| Give the part away | `DirectBeltInputBehaviour.handleInsertion` on a belt or depot, else the NeoForge item capability |
| Say what is wrong | `IHaveGoggleInformation`, and Jade in the same words |
| Our side | `PortFluidHandler` behind the port, `MachineRecipe`, `KineticDrive` numbers, `MoltenChannelBlock.MOLTEN`, `MachineRecipeCategory` for JEI, `CreateCompat` to register the blocks |

The three blocks live under `compat/create/` and exist only with Create, like the kinetic input port. No other class names Create.
The existing `create:filling` recipe type is not used: it returns a fixed item and cannot write the state of a mould.

## States

One data component on the mould item, `arffornia:casting`:

```json
{"poured_at": 123456, "dipped": false}
```

The recipe follows from the mould item, so it is not stored. `poured_at` is the world's game time.

| State | How it is known | Colour | What acts on it |
|---|---|---|---|
| Empty | No component | Bare clay | The tap |
| Filled, hot | Component, not ready | White, then orange over the first 400 ticks | Its own trough, or time |
| Ready, dipped | `dipped` is true | Black, with 40 ticks of steam | The hammer |
| Ready, air cooled | Air recipe, and 400 ticks have passed | Dark grey | The hammer |
| Unmoulded | Component removed, part created | Bare clay | Back to the tap |

A steel gear that never met oil **stays hot**, however long it waits. Nothing cracks and nothing is lost.

### Server and client

| The server holds | The client only draws |
|---|---|
| The component, the recipe, the metal drained, the bath level | The thread of metal, sparks, steam, bubbles |
| One tick counter in the tap, the trough and the hammer | How deep the mould sinks and where the hammer head is, from that counter |
| The result, in one step at the end of each action | The colour of a mould, from `poured_at` and its own clock. **No packet while it cools** |

The colour uses one item property with five baked models. `BeltRenderer` already passes the level to
`ItemRenderer.getModel`, so it also works on a belt.

### Exact order of one part

1. An empty mould arrives. The tap holds it if a full pour is ready, or waits with it if not.
2. After 40 ticks, in **one server step**, the tap drains the exact amount and writes the component. If the amount is no longer there, nothing is
   drained and nothing is written.
3. The trough takes the mould from the belt. At tick 60 it drains the bath and sets `dipped`.
4. The hammer holds any full mould. At its tick 20 it first simulates the insertion of the part, then in one step inserts it and clears the component.

### When something goes wrong

| Case | What happens |
|---|---|
| Chunk unloads | Create saves the belt's items, our blocks save their counter and the trough its mould. Air cooling goes on, since it is a date. Pours and dips resume |
| Line across two chunks | A block acts only on a mould that is loaded. The tap checks `isLoaded` on each channel and never loads a chunk |
| Belt, trough or hammer broken | The mould drops with its component and keeps its metal. The liquid of a broken trough is lost, as with Create's item drain |
| Tap or channel broken in a pour | No metal was drained yet. The mould is still empty |
| Mould taken by hand in a pour | Same: the pour stops and costs nothing |
| Hot mould on the ground or in a chest | It keeps its state and goes on cooling. Lava and despawn destroy it, as any item |
| Output full, or nothing in front of the hammer | The hammer holds the mould, the belt stops behind it, the tank fills, and the Smelter stops with its usual "output full". No part is thrown on the ground |
| Bath empty | The trough keeps the mould and says which liquid it wants |
| Full mould that missed its bath | The hammer holds it, still glowing: "needs oil". The player takes it by hand |
| No rotation | The hammer holds. By hand, the Wrench opens a ready mould on a depot or in the other hand |
| Two players on one line | All changes run on the server thread. If one takes the mould first, the other's action finds none and does nothing. Claims protect the blocks as usual |

## First three recipes

One metal, molten crucible steel, 90 mB for one ingot. No bucket and no block: it lives in tanks, channels and pipes, like
our steam.

| Recipe | Metal | Cooling | Result | Real reason |
|---|---|---|---|---|
| `smelter/molten_crucible_steel` | 2 blister steel, 1 sand → 180 mB, 200 t, 2,000 FE | | | A cover of molten glass keeps the air off crucible steel |
| `casting/crusher_jaw` | 180 mB | **Water**, 100 mB | 1 crusher jaw | Jaws are quenched in water to stay tough. The pivot is cast with the jaw, so no gunmetal |
| `casting/steel_gear` | 180 mB | **Oil**, 25 mB | 1 steel gear | Oil cools slower than water, so teeth do not crack. The hub is cast too, so no cogwheel |
| `casting/pressure_frame` | 540 mB | **Air**, 400 t | 1 pressure frame | A thick piece must cool slowly. In one piece it has no joint, so no polymer plates |

**Oil** is a fluid tag, `arffornia:quench_oil`: our wood tar, plus `#c:plantoil`. The demo pack has no plant oil, so tar must work.

The sand is there on purpose. Two blister steel and a clay ball already make ingots, and the Smelter has no recipe choice on
its screen. Different inputs keep the two apart.

### Against today's route, for one part

Steel is counted back to iron. Machine time adds all machines, one craft after the other. Coal counts the fireboxes only.

| Part | Route | Materials | Machine time | Coal |
|---|---|---|---|---|
| Steel gear | Today | 3 iron, 1.5 charcoal, 1 Create cogwheel | 500 t | 0.31 |
| | Line | **2 iron, 1 charcoal**, 1 sand, 25 mB tar | 620 t | 0.26 |
| Crusher jaw | Today | 2 iron, 1 charcoal, 1 clay, **1 gunmetal** | 625 t | 0.39 |
| | Line | 2 iron, 1 charcoal, 1 sand, 100 mB water | 600 t | 0.25 |
| Pressure frame | Today | **3 iron**, 1.5 charcoal, 1.5 clay, 1 gunmetal, 6 paper, 200 mB tar | 1,385 t | 0.87 |
| | Line | 6 iron, 3 charcoal, 3 sand | 1,400 t, and 400 t on the belt | 0.75 |

- **Rate.** One tap gives at most one part per 200 ticks, like one Assembler. One Smelter feeds one gear or jaw per 200 ticks,
  and one frame per 600.
- **Where it matters.** The stage 2 module needs 82 gears: the line saves 82 iron and 82 cogwheels. Stage 3 asks up to 46
  frames in its milestones and 32 in its module: the line spares 468 paper, for 234 more iron.
- **The jaw is the lesson.** Few are needed: two for an Enrichment Chamber, one for the Great Wheel Press.

No shipped recipe changes. The three are alternatives of `assembler/steel_gear`, `assembler/crusher_jaw` and
`assembler/pressure_frame` under spec 029.

### Gains

By hand with the prices of spec 029 (iron 1, sand 1): gear 5.3 / 4.3 = **1.23**, jaw 5 / 4 = **1.25**, frame 15.4 / 12 = **1.28**. All three sit
in the band for a skipped step, 1.00 to 1.50.

`alternatives.py` was run on 2026-12-25 on both committed dumps, on a copy with the two changes of
[Rules to amend](#rules-to-amend):

| Dump | Completable without alternatives | Errors | Jaw | Frame | Gear |
|---|---|---|---|---|---|
| Demo pack | 43 of 43 | 0 | 1.49 | 1.27 | **0.60** |
| Full pack | 369 of 369 | 0 | 1.20 | 1.30 | **0.53** |

**The gear fails its band on the dumps.** Spec 029 names the cause: the checker prices iron near zero, while sand counts as 1. The gear
is the recipe that saves iron. It ships only once that price is fixed (029, item a3b) and its gain is 1.00 or more. If the fix
does not get there, its amounts are tuned again first. The jaw and the frame do not wait for it.

The three open at stage 2, with *Crush It, Polish It*: the trough is built on a `create:item_drain`, which that milestone opens. No new
lock is added.

### Crafting

| Result | Recipe |
|---|---|
| Casting Tap | 3 crucible steel ingots, 1 molten channel, 1 lever |
| Quench Trough | 4 crucible steel ingots, 1 `create:item_drain` |
| Knock-out Hammer | 1 `create:shaft`, 1 Machine Core Pack, 1 iron block |
| Each mould | 4 bricks, 4 clay balls, 1 part of that kind as the pattern |

The mould costs one part made the ordinary way. The player learns the Assembler first, then casts.

### Recipe format

`MachineRecipe` gets one optional object, `casting`: `mould`, `cooling` (`dip` or `air`) and `ticks`. A dip takes the second fluid of
`fluid_ingredients` as its bath. Two limits of today's codec must be relaxed: `ingredients` may be empty when `casting` is present, and `results`
may be empty when `fluid_results` is not.

### Rules to amend

Spec 029 does not allow this machine as written. Both changes go in the same PR as the recipes.

| Rule | Today | Change |
|---|---|---|
| `route.base` | The base recipe is in the **same** machine | It may be in another Arffornia machine. The automatic choice between base and alternative stays inside one machine |
| M1, `machine_forces_mod` | Every machine has a neutral drive | A machine whose recipes are **all** alternatives may need a mod. New catalogue field `needs_mod` |

## Cost and limits

Targets, not measurements. `make perf` must confirm them before merge.

| Item | Budget for one line: 1 tap, 2 troughs, 1 hammer, 7 moulds |
|---|---|
| Server | 5 µs per working block and tick, 0.5 µs at rest. No tick for a mould that cools. Create's belts not counted |
| World reads | Up to 8 channels, once per pour. Never a search per tick |
| Packets | About 6 belt updates and 6 block updates per part. A belt resends **all** its items at each change: about 1.5 KB for 7 moulds before compression, by calculation. Near 1 KB/s for one player nearby at full rate |
| Channels | `MOLTEN` changes when the metal arrives and after 400 ticks without a pour, not at each pour. Each change rebuilds a chunk mesh |
| Models | Tap 35 cubes, trough 45, hammer 60, mould 12. Fixed parts are block models. Moving parts: 30 cubes at most for the line |
| Faces | At most 180 moving and 504 on the moulds, so under 700 redrawn per frame. The Smelter alone has 235 cubes |
| Particles | None beyond 32 blocks. At most 4 per tick for one block |

**Limits.** 8 channels per tap, one pour per 200 ticks per tap, and **4 working taps per chunk** (server setting). Beyond that a tap says so and
waits. Four taps make 24 parts a minute, far above what a stage 2 or 3 team needs. Keep one belt to 8 moulds: past that, packets
grow with the square of the count. The guide says it, the code does not enforce it.

## What we do not do

- No molten version of every metal, no molten bucket, no metal poured on the ground.
- No mould wear, no failed castings, no random result, no ruined piece.
- No faster part than the Assembler, no upgrade card.
- No belt of our own, no moving arm. Create has both.
- No version without Create. The Assembler already serves those players.
- No milestone that asks for the line.
- No Alloy Furnace pour into moulds yet. Its own pour into a cauldron comes first (decision of 2026-12-24).

## Testing

`CastingLineGameTests`, with Create:

- `tapFillsAMouldOnADepotAndOnABelt`, `tapDrainsExactly180mB`, `tapWaitsForAFullPour`, `tapPoursOncePer200Ticks`
- `tapFollowsEightChannelsAndNotNine`, `fifthTapInAChunkWaits`
- `takingTheMouldMidPourCostsNoMetal`, `breakingTheTapMidPourCostsNoMetal`
- `jawIsReadyAfterWater`, `gearIsReadyAfterTar`, `gearSlidesAcrossWater`, `gearStaysHotWithoutOil`
- `frameIsReadyAfter400TicksWithoutABath`, `frameCoolsInAChest`
- `troughKeepsTheMouldWhenItsBathIsEmpty`, `breakingTheTroughDropsTheFilledMould`
- `hammerGivesThePartAndKeepsTheMould`, `hammerHoldsWhenItsOutputIsFull`, `hammerHoldsAHotMould`, `hammerNeeds32Rpm`
- `wrenchOpensAReadyMouldByHand`
- `castingStateSurvivesSaveAndReload`, `threeMouldsOnOneLoopMakeThreeParts`
- `assemblerStillMakesTheThreePartsWithoutCreateLine`

Unit tests: codec round trip of `casting`, colour by age. By hand: the first pour in a real game, FR and EN, then a separate `ux-evaluator` who must
say what each stopped line is waiting for.

## Two nights

| Night | Step | Done when |
|---|---|---|
| Before | Three to four concepts for the tap, trough and hammer, picked by the owner on images | One is chosen |
| 1 | Fluid, component, moulds, recipe codec, Smelter recipe | Codec tests are green and the Smelter fills its tank |
| 1 | Tap and channels, on a depot then a belt | The tap tests are green |
| 1 | Trough, then hammer, with plain models | A loop makes the three parts in a GameTest |
| 2 | Broken, full, unloaded and two-player cases | All tests above are green |
| 2 | Final models, thread of metal, steam, sounds, goggles and Jade texts | Film of the loop, `make perf` within budget |
| 2 | JEI, Ponder scene, guide page, EN and FR. Catalogue entry and the two rule changes in docs | `make check` in both repos, evaluator verdict |

The models are the risk: if they are not ready, night 2 ends with plain ones and the PR stays a draft.

**To prove first, in the first hour.** That a belt with a corner loop returns moulds to its start without a brass funnel, and that a belt passes a
mould straight into the trough and out again. Both were read in Create's classes, not tried.

## Open questions for the owner

| # | Question | Advice |
|---|---|---|
| Q1 | The line exists only with Create. Is that fine, since the Assembler makes the same parts for everyone? | Yes. The belt is the whole point, and nobody is forced |
| Q2 | Do moulds last forever, or break after some uses? | Forever. Watching them come back is the best part, and wear would only be a chore |
| Q3 | Does hot metal hurt a player who touches it? | No at first: light, steam and sound only. Easy to add if it feels too tame |
