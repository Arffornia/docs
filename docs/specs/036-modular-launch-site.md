# 036 · Modular launch site

| | |
|---|---|
| **Status** | Proposed. Direction from the owner's review of 2026-12-24 (points D1 to D4). Choices below: agent, under the owner's delegation of 2026-12-21, reversible. One question for the owner: [Q1](#question-for-the-owner) |
| **Milestone** | M3 · Gameplay foundations. Step 1 is made for the private beta |
| **Repos** | Arffornia_Mods (site, modules, tutorial), Arffornia_Assets (cut of the ground model), docs |
| **Related** | [025](025-space-elevator-and-builder.md) (Elevator, build phases) · [017](017-progression-model/spec.md) (stages) · [022](022-spectacular-multiblocks.md) · [ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md) · [large multiblocks research](../research/multiblock-state-of-the-art.md) (R1 to R7) · Code read: [Mods#310](https://github.com/Arffornia/Arffornia_Mods/pull/310) at `3af2df06` |

## Summary

The launch site covers 34 x 38 blocks on the first day and grows by itself to 80 x 41, while players build around it.
Its wheel, tanks and power hall appear on their own, and their ports take nothing.

This spec replaces it with **a launch pad that never gets wider, and small modules the player places**:

1. The **launch pad** is 24 x 26 blocks at every stage. Only its tower and rocket grow, upwards.
2. Four **ready-made modules**, each with one role: quay, return quay, fuel tank, power unit. One item, one click.
3. A module stands anywhere up to 48 blocks from the rocket. It **links by itself**: a team has one pad, so there is
   nothing to choose. The player's pipes, belts and cables plug into the module.
4. At most **one new kind of module per stage**. The first site is the pad and one quay.
5. **A missing module never blocks a goal.** The rocket keeps its smaller form.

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
| Cost, estimate | 1 night, and the problem stays | 7 to 9 nights | **5 nights**, the first one useful alone | 5 nights |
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

| Tier, opened with | Rocket | Tower | New module | Needed for this rocket |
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
| Fuel tank (Réservoir) | "Water in, fuel for the big flights." | 6 x 6 x 13 | 0 or 1 | a fluid pipe or a bucket, on its fluid port |
| Power unit (Groupe électrique) | "Energy for the biggest rocket." | 8 x 7 x 8 | 0 or 1 | energy cable, Create shaft, or furnace fuel |

| Module | What it shows when working | Resting or in trouble |
|---|---|---|
| Quay | piles slide out, the board counts `32 / 64` | board shows the next item wanted. No goal: "Choose a goal at the launch post" |
| Return quay | items come out from behind the curtain | curtain closed, board empty |
| Fuel tank | the outside gauge climbs with the real amount | gauge low. Looking at it: `Fuel tank · 12 / 16 buckets · linked` |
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

### When something is missing

| Case | What happens |
|---|---|
| No module of the tier yet | The rocket keeps its smaller form. The launch post lists what the next form needs |
| Tank or power below what a big flight takes | The post offers two buttons: **Launch without the boosters** and **Wait for the fuel**. The short flight exists today: boosters already stay on the tower for an ordinary delivery |
| Ordinary delivery | Takes no fuel and no energy, ever |
| The flight that opens a stage | Always the big one for the rocket the team has. It uses what is in the tank and never asks for more |
| No quay left | Goods can still be put in by hand from the launch post's screen |
| Module in a chunk that is not loaded | Unknown, not missing (rule R3). The rocket keeps its form. The post says "Fuel tank not in sight: go near it or keep its chunk loaded", and the flight offered is the short one |

The goal counts at the click in every case (ADR 0017). No milestone and no stage module ever depends on fuel, power or a
second quay, so the completability proofs do not change.

### Fuel and energy

| | Tier 3, one big flight | Tier 4, one big flight | The module holds |
|---|---|---|---|
| Fuel | 16 buckets | 32 buckets | 64 buckets |
| Energy | none | 200,000 FE | 400,000 FE |

- Starting values, to tune in playtests. A big flight and its loading take about 6 minutes, so 200,000 FE is about 27 FE
  a tick and 32 buckets about 90 mB a second if the team launches without a pause.
- **Fuel is water.** The tank splits it, says its guide page. Water needs no other mod, as the owner's rule on energies asks
  (2026-12-09). Other fuels can be added to the fluid tag later.
- **The power unit accepts several sources** at the same port position, like our machines: energy cable, Create rotation,
  or a firebox with furnace fuel. No mod is forced.
- The amount is taken at the click, on the server, together with the launch. A flight that waits behind another takes its
  share when it leaves, and flies without boosters if there is not enough.

### What is given at the start, and how it is said

The two tall tanks behind the tower and the ground pipes go away. The pad keeps one visible fluid system: the two hoses on
the tower that fill the rocket. It is part of the pad, always full, and the post says so once, when the pad is finished:

> **Starter fuel, given with the pad.** It refills by itself and is enough for this rocket. You will build your own tank at stage 3.

The first quay is given with build step 1. The return quay, the tank, the power unit and the extra quays are crafted at a
crafting table once their stage is open. Each recipe uses machine casings and the port the module carries, so the item
already tells what it does. Amounts are set with step 3, in line with the costs of spec 025.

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
| `QuayIntake`, `QuayHand`, `Want` | Kept. Called by the quay module, which finds its pad |
| `PlacedElevators` | A sister list, `SiteModules`: team, kind, position. The pad reads it, and never scans the world |
| `NoyauPort` | Kept. Reached through the quay |

## Player experience

![What the player sees and does](036-modular-launch-site/strip.en.svg)

The tutorial `first_steps` gains one step after the foundation: "Place your quay". Its hint gives the range, and the
buried line shows on the ground. The launch post's screen gets a **Site** page: one line per module, its state, and what the next
rocket needs.

## Migration

- Layout number 3. Only the production world is kept (owner, 2026-12-23), and it may hold sites of any earlier number.
- **A tower from before the rocket:** taken down and refunded, as Mods#310 already does.
- **A site of layout 2:** on load, cells outside the pad's box are cleared, by the same path that repairs a site today. Its
  quays become quay modules in the same place, so pipes keep working. A site at stage 3 or more gets a fuel tank item, at
  stage 4 a power unit item, at the launch post. Its rocket keeps its form until they are taken out.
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
| Goal completes with an empty tank, no tank, no quay | GameTest |
| Fuel is taken once for a flight, also for one that waited | Unit test on `RocketPad` |
| Layout 2 to 3 keeps items and quays | GameTest |
| A newcomer says where goods go and what comes next, from pictures only | `ux-evaluator`, French and English |

## Steps

One night is one night of agent work. These are estimates, not measures.

| # | Step | Done when | Nights |
|---|---|---|---|
| 1 | **Small site.** `bake.py` leaves out the wheel, tanks, depot, power hall, lamps, paths, fences, plots and the two side quays. The two front quays stay where they are. One launch post. The site only grows upwards | The site covers 24 x 30 at every stage. Existing tests pass. The demo walk is replayed with new pictures | 1 |
| 2 | **Quay as a module.** Item, preview, range, automatic link, buried line, fixed pick-up point for the crane, tutorial step, layout 3 | A quay 40 blocks away feeds a launch. First site: pad and one quay | 1.5 |
| 3 | **Fuel tank.** Rocket form follows the modules, two launch buttons, Site page | A team reaches tier 3 with water only | 1 |
| 4 | **Return quay** | Surplus leaves by a hopper | 0.5 |
| 5 | **Power unit and great wheel** | Tier 4 with each of the three sources | 1 |

**Private beta:** step 1 alone answers "too big", "too many zones" and "it grows on my base", without any new rule to
learn. Steps 2 and 3 are wanted before a team reaches stage 3. Until step 3, the boosters come with stage 3 by themselves.

The rocket's shape and the feet are being redone in parallel. They fit this spec as long as nothing solid leaves the
24 x 26 box: 12 blocks to each side of the rocket, 14 behind, 12 in front.

## Decisions

| # | Decision | Why | By |
|---|---|---|---|
| D1 | Option C, fixed pad and ready-made modules | See [Options](#options) | agent, delegation of 2026-12-21, from the owner's lead D4 |
| D2 | Automatic link, no tool | One pad per team leaves nothing to choose | agent, same |
| D3 | Range 48 blocks | Three chunks | agent, same |
| D4 | No rotation module | The power unit accepts rotation. The wheel was the zone nobody understood | agent, same |
| D5 | Water as the fuel | Never force another mod | agent, same |
| D6 | No lamp or path of our own | The pack has them, and the owner asked for them | agent, same |

### Question for the owner

**Q1. When the fuel or the power for a big flight is missing, may the rocket still leave?**

- **A. Yes, without its boosters (recommended).** Nobody is ever stuck, and modules earn a bigger rocket. The tradeoff:
  a team can ignore the tank and only lose the show.
- **B. No, it waits for the fuel.** The tank and the power unit become real factory goals, as in Satisfactory. A dry pipe
  then stops the team's progression, and the completability proofs must include fuel and energy.

Steps 1 and 2 are the same with both answers.

## Not verified

- Nothing here was built or tried in the game. Sizes come from the model of Mods#310.
- The fuel tank and power unit overhang their footprint by 0.2 block in today's model: a small trim is needed.
- Frame cost of the split mesh.
- The pictures are plans and diagrams, not screenshots.
