# 022 · Spectacular multiblocks: the Particle Accelerator and variable-size test machines

| | |
|---|---|
| **Status** | Draft: owner answers applied (29 Nov 2026), five questions open |
| **Milestone** | M3 · Gameplay foundations (test machines); accelerator after the stage 7 content |
| **Repos** | Arffornia_Mods (framework, machines), Arffornia_Assets (models), docs |
| **Related** | Initiative [#30](https://github.com/Arffornia/docs/issues/30) · [002](002-machine-framework.md) (framework) · [003](003-machine-tier-plan.md) (machines) · [017](017-progression-model/spec.md) (stages) · Mods [#103](https://github.com/Arffornia/Arffornia_Mods/pull/103) (variable-size cuboids), [#106](https://github.com/Arffornia/Arffornia_Mods/pull/106) (Alloy Furnace), [#110](https://github.com/Arffornia/Arffornia_Mods/pull/110) (kiln rule) · Research: [large multiblocks](../research/multiblock-state-of-the-art.md) |

## Summary

Machine production is paused until there is a plan. This spec is that plan for the
**spectacular pieces**: a few big machines on a few big stages, not a showpiece per
machine. It has three parts.

1. **The Particle Accelerator**, the endgame showpiece: a ring of **pylons the player
   crafts, places and links with the Wrench**, with **detectors** set around it like the
   experiments on the CERN ring. Ring length and equipment decide what it can make.
2. **The Alloy Furnace**, the first variable-size machine, now built: two to four Smelter
   kilns joined to a crucible by molten-metal channels. Kilns unlock alloys and add output.
   They never change craft speed.
3. **Three short test machines**, each exercising one other aspect of variable size, to
   try before any art is made.

Every test machine uses the shipped framework (`MultiblockShape`, Wrench formation, ports,
GameTests). Art comes after the mechanics are fun.

## Goals

- One showpiece per big stage band (stages 2, 5, 8 and 11), each bigger than the last.
- Size is a player choice with a visible payoff (output, recipes, energy), never cosmetic.
- **No multiblock is near-infinitely upgradable.** Every scalable machine has explicit caps
  that protect progression balance (design rule below).
- Every rule is checkable by the server in bounded time; no machine ticks per block.
- A structure that spans unloaded chunks never ends up in a partial state, corrupts or
  dupes. Breaking any block never causes a bug.
- Test machines prove the framework before the 3D pipeline spends time on models.

## Non-goals

- Final balance numbers. They come from playtests.
- Final models. The Assets pipeline ([005](https://github.com/Arffornia/docs/pull/1)) makes
  them once Brian validates the mechanics.
- Spectacular versions of ordinary machines (Constructor, Assembler...). They stay fixed
  templates from spec 002.

## Reference: Oritech's particle accelerator

The owner's reference is the pack mod with "lots of orange machines" and a modular particle
accelerator: **Oritech** (`oritech-neoforge-0.17.3.jar` in
`Arffornia_Provisioning/config/server/modList.lock.json`; it is also in the hand-made graph).
It is a loose reference, not a model to copy. Brian rejected copies of Oritech's look.

What Oritech does ([docs](https://moddedmc.wiki/en/project/oritech/latest/docs/particle_accelerator)):

- A controller fires an item as a particle along **guide rings** placed in a line.
- A right-click on a guide adds a 45° turn.
- **Motors** add speed.
- The largest gap between guides grows with speed, up to 10 blocks.
- A turn that is too tight for the speed throws the particle out of the ring. It flies off,
  hurts entities and **breaks blocks** until its momentum runs out (up to 90 blocks at
  10,000 m/s).

What we keep:

- placed, modular parts;
- links that depend on speed and energy;
- a failure that hurts the world.

What we change:

- pylons linked with the Wrench, not lines of rings;
- detectors around the ring;
- a beam loss bounded to a few blocks (see the research note).

## Player experience: the Particle Accelerator

A team reaches stage 8 and unlocks the **Injector**. It builds a first ring of eight
pylons around its base, about 120 blocks long. With the Wrench in hand it clicks the
Injector, then each pylon in turn: a translucent guide beam snaps from one to the next.
Closing the loop on the Injector shows the ring's numbers: length, bends, energy ceiling.

It adds a **Spectrometer**, a detector that straddles one segment. It loads iron dust and
a plasma fluid into the Injector and starts a run. The ring **spins up**: a light pulse
chases around the pylons, faster each lap, with a rising hum. At full energy the beam
glows violet, the Spectrometer flashes with a lightning-like **collision**, and an event
display of particle tracks hangs over it for a second. Exotic dust drops into its output
port.

Later stages ask for more energy: the team extends the ring outward (relinking two
pylons), adds boosters, swaps guides for focus pylons, and builds more detectors. At
stage 11 the ring is several chunks wide and a dozen detectors run at once. A server
message announces the team's first discovery of a new particle. A team that wants more
throughput builds a second ring.

## Design: the Particle Accelerator

![Particle Accelerator, top view](022-spectacular-multiblocks/ring-top.light.svg#only-light)
![Particle Accelerator, top view](022-spectacular-multiblocks/ring-top.dark.svg#only-dark)

### Blocks

| Block | Size | Role | Crafted from (stage) |
|---|---|---|---|
| **Injector** | 3x3x3 template | Controller. Takes the beam material (items) and the beam medium (fluid), power, and stores the run state. Start and end of the ring. | stage 8 parts |
| **Guide pylon** | 1x3x1 (base, mast, head) | Bends the beam. A Mk tier sets the largest bend: Mk1 45°, Mk2 60°, Mk3 90°. | stage 8, 9, 10 |
| **Booster pylon** | 1x3x1 | Adds beam energy per lap, draws FE while the beam passes. | stage 8 |
| **Focus pylon** | 1x3x1 | Narrows the beam; each detector needs a minimum focus. | stage 9 |
| **Cooler pylon** | 1x3x1 | Takes a coolant fluid; without enough cooling, boosters above a threshold overheat and the run aborts. | stage 10 |
| **Detector** | 5x5x5 template with a beam hole through the middle | Straddles one segment; turns collisions into one product family. Several of one type are allowed. | one type per stage, 8 to 11 |
| **Beam Dump** | 3x3x3 template | Optional. A run that stops cleanly dumps the beam here and keeps half its energy for the next run. | stage 9 |

Pylons are single placed blocks with a small block entity (no ticker), not formed
multiblocks. They are cheap to move by breaking and placing them again. Like every formed
part, they refuse pistons and other movers (research rule R7).

### Ring rules

| Rule | Value | Why |
|---|---|---|
| Ring | Closed loop Injector → pylons → Injector, each pylon linked once in and once out | a clear "complete / not complete" state |
| Segment length | 4 to 24 blocks between linked pylons | short enough for a cheap line-of-sight check, long enough for big rings |
| Line of sight | each segment must be clear of solid blocks, except detectors on it | the beam is visible and readable |
| Level | all pylon heads within ±2 blocks of the Injector's beam height | keeps the ring a ring, and the check cheap |
| Bend | angle between two segments at a pylon ≤ its Mk rating | small rings need better pylons |
| Size | at least 4 pylons and 48 blocks; at most 64 pylons and a bounding box of 8x8 chunks (128x128 blocks, a ring of 100+ blocks across) | upper bound for the server budget below |
| One ring per Injector | a pylon belongs to one ring | no shared state between machines |
| Detectors | at most `min(12, ⌊L / 40⌋)` detectors, each on its own segment; a 120-block ring takes 3, a 480-block ring 12 | detectors scale with ring size and recipe needs, with a hard cap |
| Boosters | at most 16 per ring | caps the energy ceiling (below) |
| Rings per team | no limit; each ring is its own machine | throughput comes from building more rings, as in Satisfactory |

**Beam energy.** Each lap adds energy from every booster; losses grow with each bend.
The ceiling is

`E_max = Σ boosters × booster_gain × min(1, L / L_ref) − Σ bends × bend_loss`

where `L` is the ring length. A longer ring raises the ceiling; tight bends cost energy.
The ceiling is then clamped to `E_cap`, set 25 % above the highest stage 11 recipe, so
overbuilding past the last recipe gives nothing.
Each recipe asks for a **minimum energy**, a **detector type** and a **minimum focus**.
Spin-up time is `E_target / energy per lap × lap time`, with lap time `L / 64` seconds,
so a big ring takes longer to start but reaches higher recipes. Numbers live in the
`machine_stats` data map (spec 002) and recipes, so balance needs no release.

### Configuration with the Wrench

| Action | Effect |
|---|---|
| Wrench on Injector, then pylon, then pylon... | Links the next segment; the beam guide appears at once; an invalid link (too long, blocked, bend too sharp) shows a red guide and the reason in the action bar |
| Wrench on a pylon (sneak) | Opens the pylon screen: role (guide, booster, focus, cooler), boost level for a booster, colour tag, and its two links |
| Wrench on a segment's pylon, drag to another pylon | Re-routes the ring without breaking it (unlink + link in one action) |
| Wrench on the Injector (sneak) | Ring check: lists every problem with its position; the hologram (spec 002) highlights the pylons at fault |
| Break a pylon | The ring opens; a running beam is lost (see beam loss) |

```mermaid
sequenceDiagram
  participant P as Player (Wrench)
  participant I as Injector
  participant Y as Pylon
  participant R as RingValidator
  P->>I: use (link mode starts at the Injector)
  P->>Y: use on the next pylon
  Y->>R: checkSegment(previous, this)
  R-->>P: guide beam, or the reason in red (length, sight, bend)
  P->>I: use on the Injector to close the loop
  I->>R: validate whole ring (once)
  R-->>I: RingState(length, bends, boosters, focus, detectors)
  I-->>P: ring summary on the Injector screen
```

### A run

```mermaid
stateDiagram-v2
  [*] --> Open: ring not closed
  Open --> Ready: ring closed and valid
  Ready --> SpinUp: start, inputs and power present
  SpinUp --> Colliding: energy reaches the recipe minimum
  Colliding: Colliding<br/>one collision per cycle at each detector
  Colliding --> Dump: stop, or inputs run out
  SpinUp --> BeamLoss: power, cooling or ring lost
  Colliding --> BeamLoss: power, cooling or ring lost
  Dump --> Ready
  BeamLoss --> Ready: cool-down (30 s)
```

**Beam loss.** As in Oritech, a failed beam hurts the world, but only near the failure:

| Step | Rule |
|---|---|
| Where it exits | at the last pylon before the failure, along that pylon's outgoing segment; for a power or cooling loss, at the Injector |
| Distance | it travels at most **N = 8 blocks** (data map, code cap 16); if it hits nothing, it dissipates in sparks |
| What it breaks | the **first** non-air block on its line, with `destroyBlock(pos, true)` so drops are kept, then it stops; one block per loss, so no chain reaction |
| What it never breaks | unbreakable blocks (hardness < 0), any accelerator part, and blocks in another team's claim (a break event is fired as the ring's owner, so FTB Chunks protection applies); the beam stops there |
| Unloaded chunks | the trace stops at the first unloaded position and dissipates; it never loads a chunk |
| Entities | entities on the line take damage, as in Oritech |
| Cost | one trace of at most 16 block reads, only on a loss event |

The run's inputs are kept, because they are only taken at each collision. The run's energy
is lost.

### Chunks and unloading

The accelerator applies the research rules R3 to R5. The ring is an **abstract,
validated description** stored on the Injector: the pylon positions, the segments, a
`RingState` and a generation number. A beam does not move through the world, so the
pylons' chunks do not need to be loaded while the ring runs.

| Situation | Behaviour |
|---|---|
| Injector chunk unloaded | Nothing ticks, as in vanilla. The run state is saved on the Injector and resumes on load. |
| A pylon's chunk unloaded | The ring keeps running. Blocks in an unloaded chunk cannot change. |
| A pylon's chunk loads | The pylon compares its stored ring generation with the Injector's. If they differ, or the Injector is not loaded, it asks for revalidation on the Injector's next load or tick. No state is rebuilt from the half that happens to be loaded. |
| A detector's chunk unloaded | That detector is idle: no collision, no input taken, no output buffered. The other detectors keep working. |
| A block changes in a segment's line of sight | Its chunk is loaded by definition. The pylon or block update marks the segment dirty, and the Injector rechecks that one segment on its next tick. A blocked segment means beam loss. |
| Server stop mid-run | The Injector's saved state is the only state, so nothing is half-written (R8) |

So a running ring needs only the **Injector chunk and the detector chunks** loaded,
which is 13 chunks when each detector sits inside one chunk. The team force-loads them with FTB Chunks within its rank
limits (spec 009). Machines never take chunk tickets (spec 002).

### What it produces, by stage

Spec 017 has 11 stages. The accelerator spans stages 8 to 11; each stage adds one
detector and raises the energy needed.

| Stage | New detector | Products (examples) | Needs |
|---|---|---|---|
| 8 | **Spectrometer** | exotic dusts, ender lens, the first stage 8 Noyau part | ring ≥ 120 blocks, Mk1 guides, 2 boosters |
| 9 | **Calorimeter** | dense plasma cells (fluid), heat byproduct for generators | focus pylons, ≥ 200 blocks |
| 10 | **Quantum Trap** | quantum cores, the gate items of Stellaris rockets | Mk2 guides, coolers, ≥ 320 blocks |
| 11 | **Void Analyser** | void matter, the stage 11 Noyau capstone | Mk3 guides, one detector of each type running, ≥ 480 blocks |

Products are Arffornia items in the Exotic family of spec 003. They gate other mods'
keystones only through recipes, as spec 017 requires.

```mermaid
flowchart LR
  S2["Stage 2<br/>Alloy Furnace<br/>2-4 kilns"] --> S5["Stage 5<br/>Tunnel Kiln<br/>length = speed"]
  S5 --> S8["Stage 8<br/>Particle Accelerator<br/>ring + Spectrometer"]
  S8 --> S9["Stage 9<br/>+ Calorimeter<br/>focus pylons"]
  S9 --> S10["Stage 10<br/>+ Quantum Trap<br/>coolers, Mk2"]
  S10 --> S11["Stage 11<br/>+ Void Analyser<br/>capstone ring"]
```

### Visual and FX ideas

| Moment | Effect | Where |
|---|---|---|
| Linking | translucent guide beam from pylon head to pylon head, white, pulses once | client, from synced links |
| Idle ring | pylon heads glow softly in their role colour (guide grey, booster amber, focus cyan, cooler blue) | block model emissive layer |
| Spin-up | a light pulse chases around the ring, faster each lap; hum pitch rises | one renderer on the Injector |
| Full energy | beam colour by stage: violet 8, cyan 9, white-gold 10, black core with a white rim 11 | same renderer |
| Collision | lightning-like arcs inside the detector, a short flash, square Minecraft-style sparks | detector renderer and particles |
| Event display | a hologram of curved particle tracks over the detector for one second, like CERN event displays | client particles, capped |
| Beam loss | beam flare out of the ring, a short scorched trail, the hit block breaking, sparks along the ring, pylons dark for the cool-down | client from one loss packet; the break itself is server-side |
| First discovery | server message and a toast for the team: "first quantum core" | server event |

Models: pylons and detectors are GeckoLib models from the Assets pipeline; Brian's
earlier M1 feedback applies (thicker base, booster plus main ring, lightning, spin-up then
collision, a modular multiblock of placed pylons and stations).

### Server performance budget

| Item | Budget | How |
|---|---|---|
| Ticking | only the Injector ticks; pylons and detectors never tick | the run state is a few numbers on the Injector |
| Ring validation | on link, unlink, break and stale-generation load; never per tick; ≤ 64 pylons × 24 blocks of ray checks ≈ 1,500 block reads, about 0.2 ms once; a dirty segment rechecks alone (≤ 24 reads) | `RingValidator`, cached `RingState` |
| Per-tick cost while running | ≤ 0.02 ms per accelerator (energy maths, one recipe step) | no world reads in the run loop |
| Collisions | one event per detector per cycle (≥ 1 s), output into its port | capability cache per detector port |
| Chunks | the run needs the Injector and detector chunks only (see Chunks and unloading); unloaded positions are never read | spec 002, research R3 to R5; FTB Chunks within rank limits (spec 009) |
| Network | one packet on state change (open, ready, spin-up, colliding, beam loss), with the start tick; the client animates the pulse from it | no per-tick sync |
| Client | one renderer on the Injector draws every segment (≤ 64 quads strips), culled by the ring bounding box; ≤ 200 particles per detector event | `getRenderBoundingBox` covers the ring |
| Several rings | no per-team cap; each ring stays within the numbers above, so the cost grows linearly | the spark profile covers 5 rings |
| Proof | a spark profile of 5 stage 11 rings running on the preview server, attached to the PR | spec 002 rule |

The 8x8 chunk cap replaces spec 002's 2x2 cap (D9) for this machine only, as D9 already
allowed.

## Design: the Alloy Furnace (built)

Brian's idea: the tier 1 alloy branch is S1 kilns (the beehive Smelter) joined by
molten-metal channels. Two simple furnaces combined act as one alloy furnace. Combining
kilns is what enables alloys, and more kilns give more output. Craft speed never changes.
It is the first machine on the variable-size framework.

![Alloy Furnace, middle layer](022-spectacular-multiblocks/alloy-furnace-top.light.svg#only-light)
![Alloy Furnace, middle layer](022-spectacular-multiblocks/alloy-furnace-top.dark.svg#only-dark)

| Element | Rule |
|---|---|
| Kiln | an unformed Smelter (its exact 3x3x3 template), any orientation, its controller facing a channel |
| Alloy Crucible | the trigger; the Wrench forms the furnace from it |
| Molten Channel | a brick trough; runs level from the crucible, any path, up to 16 blocks |
| Kiln count | 2 to 4 kilns touching the channel network |
| Kilns per recipe | one kiln melts one metal: a recipe needs `max(2, ingredient count)` kilns |
| Output | `batch = ⌊kilns / kilns needed⌋` crafts run at once, in the recipe's time; inputs, results and energy scale with the batch; the batch is the largest the inputs and outputs allow |
| What each size gives | 2 kilns: two-metal alloys. 3 kilns: three-metal alloys too. 4 kilns: two crafts of a two-metal alloy at once |
| Caps | 4 kilns, so batch ≤ 2; 3 input slots, so ≤ 3 metals; craft time is fixed |
| Too small | a recipe that needs more kilns shows "Too small for this recipe" in the screen |
| Ports | every kiln keeps its input, output and energy ports; they all reach the one furnace inventory (3 inputs, 2 outputs, 40,000 FE) |
| Refusals | no channel, too many channel blocks, channels reaching a second crucible, a kiln incomplete, fewer than 2 or more than 4 kilns: each has its own chat message |
| Breaking | any block restores every other block and drops the furnace's contents |
| Look | drawn as the blocks it was built from; channels fill with glowing lava while it works, lava sparks pop from them |

Implementation (Mods PR): a new shape type `arffornia:linked_units` (`LinkedUnitsShape`)
finds units of a fixed pattern linked to a hub; `Formation.units` records how many.
`MachineBlockEntity.maxBatch(recipe)` tells the `RecipeProcessor` how many crafts may run at
once (Mods #110 replaced #106's craft-time hook). A running craft keeps its batch while
it still fits, so items arriving mid-craft do not restart it. Its definition is
generated from the Smelter's own pattern, so the two cannot drift apart. Recipes come
from the website datapack (machine `arffornia:alloy_furnace`); none ship in the mod.

Tests: GameTests build it at 2, 3 and 4 kilns. They check that it:

- forms and counts its kilns;
- makes an alloy fed through the kilns' ports;
- keeps the recipe time with 3 kilns, making one craft even when two sets of metals are
  loaded;
- makes two crafts at once in the recipe time with 4 kilns, and one craft with a single
  set;
- refuses a three-metal alloy on 2 kilns ("too small") and makes it on 3;
- refuses 1 kiln, an incomplete kiln, no channel and a shared channel;
- restores everything when a channel or a kiln brick is broken.

## Design: three more test machines

Each one isolates a different aspect of variable size. None needs art beyond simple
textures.

| Machine (stage) | Shape | Variable aspect | What it proves |
|---|---|---|---|
| **Tunnel Kiln** (5) | a straight line of 3 to 24 identical 3x3 kiln segments between an entry and an exit block | **length = residence time**: items ride through on an internal conveyor; throughput grows with length | 1D repeat; a machine that crosses chunk borders and must pause when one end unloads; a moving-items renderer |
| **Settling Tank** (3) | `arffornia:cuboid`, hollow, 3x3x3 to 9x9x9 of tank casing, glass allowed in faces | **volume = capacity**: fluid stored scales with the interior; slag settles out over time | the cuboid shape with fluids (first fluid port), capacity from size, glass faces as a frame option |
| **Heliostat Field** (6) | a receiver tower and 4 to 48 mirrors placed freely within 16 blocks, each with sky access and a clear line to the receiver | **count and placement**: heat from the mirrors, reduced by night and rain, capped per receiver | non-contiguous parts; periodic cheap revalidation; the same line-of-sight checks the accelerator needs (design below) |

The Heliostat Field is the dress rehearsal for pylons: free placement, line of sight,
revalidation budget. Build it before the accelerator.

### Heliostat Field

Mirrors focus sunlight on a **receiver** at the top of a tower. The receiver heats water
into steam, and a steam turbine turns the steam into FE.

| Element | Rule |
|---|---|
| Receiver | template block on a tower; takes water, gives steam; stores the mirror list (≤ 48 positions) |
| Mirror | placed block with a small block entity (no ticker): its receiver's position and the field generation. Linked with the Wrench, mirror then receiver. A mirror serves one receiver. |
| Mirror rules | within 16 blocks of the receiver; sky access (`canSeeSky` above it); a clear line from the mirror to the receiver (≤ 16 block reads) |
| Raw heat | `raw = Σ valid mirrors × mirror_heat × sun × weather` |
| Sun | `max(0, cos(sun angle))`: full at noon, 0 at night |
| Weather | clear 1.0, rain 0.4, thunder 0.1 (from `level.getRainLevel` and `getThunderLevel`) |
| **Hard cap per receiver** | `heat = H_cap × (1 − e^(−raw / H_cap))`: near-linear for a few mirrors, about 63 % of the cap when raw equals the cap, never above it. Stacking mirrors on one receiver has diminishing returns, then none. |
| Steam | `steam/t = heat × steam_per_heat`, with the receiver's tank as the buffer; the turbine has its own FE cap |
| Numbers | `mirror_heat`, `H_cap`, weather factors in the `machine_stats` data map, below the code caps |

Performance for whole fields:

| Item | Budget | How |
|---|---|---|
| Ticking | only receivers tick, once per second (20 ticks) | heat changes slowly |
| Sun and weather | one computation per second per level, shared by every receiver | a level-wide cache |
| Revalidation | each receiver rechecks **one mirror per second**, round-robin: sky and line, ≤ 17 block reads | a full field of 48 mirrors is rechecked every 48 s |
| Break | a broken mirror notifies its receiver at once through the stored position (if loaded) | no wait for the round-robin |
| Unloaded mirrors | a mirror in an unloaded chunk counts as **not valid** until it is loaded and checked again; never read, never "missing" | research rules R3 and R4 |
| Client | one renderer per receiver draws all its mirror heads, tilted to the client-side sun; culled by the field's bounding box; beyond 64 blocks, a static tilt | no per-mirror renderer, no packets for the tilt |
| Proof | spark profile of 20 full fields (960 mirrors) on the preview server | spec 002 rule |

## Design rule: explicit caps

Owner rule: **no multiblock may become broken by being near-infinitely upgradable.**
Every scalable machine has caps that protect progression balance.

1. The **code** sets the hard maximum for every scalable quantity. A data map may lower a
   number, never raise it above that maximum. The loader rejects such a value.
2. The payoff curve **flattens before the cap**, or has a clamp, so the last block added is
   never the best one.
3. Throughput beyond the cap comes from building **another machine**, as in Satisfactory.
4. Every cap has a GameTest at the cap, and one past it.

| Machine | Scales with | Caps |
|---|---|---|
| Alloy Furnace | kilns | 4 kilns, batch ≤ 2, ≤ 3 metals, fixed craft time |
| Particle Accelerator | pylons, length, boosters, detectors | 64 pylons, 8x8 chunks, 16 boosters, 12 detectors, `E_max` clamped to `E_cap` |
| Heliostat Field | mirrors | 48 mirrors per receiver, heat ≤ `H_cap` per receiver |
| Tunnel Kiln | segments | 24 segments |
| Settling Tank | volume | 9x9x9 |

## Testing

| Test | Kind |
|---|---|
| Alloy Furnace: forms at 2 to 4 kilns, processes, same craft time, batch with 4, three-metal alloys need 3, refusals, disassembly | GameTest (shipped, Mods #110) |
| Ring validator: closed loop, segment length, sight, bend per Mk, level, 64-pylon cap | GameTest per rule, on a flat test platform |
| Ring with a pylon chunk unloaded keeps running; with a detector chunk unloaded, that detector idles; item counts conserved | GameTest (chunk unload helper from spec 002 #14) |
| Pylon loaded with a stale generation triggers revalidation, never a partial ring | GameTest |
| Beam loss breaks only the first block within N, keeps drops, stops at unbreakable, claimed and unloaded positions, breaks nothing past N | GameTest |
| Dupe suite per machine: break, explode, unload and save mid-craft; counts conserved (research R13) | GameTest |
| Heliostat: sun and rain factors, receiver cap, one-mirror-per-second revalidation, broken mirror stops counting at once | GameTest |
| Run state machine: spin-up time, collision per cycle, beam loss keeps inputs, dump keeps half energy | GameTest |
| Validation cost: 64 pylons × 24 blocks under 1 ms | GameTest with a timer, fails above budget |
| Pylon screen payloads: owner, distance, role allowed at the stage | GameTest, `ServerPayloadChecks` |
| FX: beam, pulse, collision | screenshot on the client harness, then Brian in game |

## Migration

None. Every block here is new. The Smelter keeps its template; the Alloy Furnace reuses
its blocks unformed.

## Decisions

Answered by the owner on 29 Nov 2026.

| # | Question | Decision |
|---|---|---|
| D1 | Reference mod | Oritech's particle accelerator, as a loose reference only |
| D2 | Role of extra kilns | kilns enable alloys and add output; craft speed never changes (built in Mods #110) |
| D3 | Largest ring | 8x8 chunks, robust with unloaded chunks, no lag, no bug on any break |
| D4 | Detectors per ring | scale with ring length and recipe needs, 12 at most |
| D5 | Beam loss | breaks the first block hit within N blocks, else dissipates |
| D6 | Accelerators per team | several, no lock |
| D7 | Heliostat Field | yes: mirrors, receiver, steam, power; weather and time of day; hard cap per receiver |
| D8 | Caps | every scalable machine has explicit caps (design rule above) |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Alloy Furnace on `linked_units` | Mods | Done: #106, kiln rule in #110 (2-4 kilns, batch, three-metal alloys), GameTests | M |
| 2 | Heliostat Field test machine | Mods | Receiver, mirrors, steam turbine, sun and weather, receiver cap, revalidation budget GameTest | L |
| 3 | Settling Tank on `cuboid` with a fluid port | Mods | Capacity from interior volume, fluid port, GameTests | M |
| 4 | Tunnel Kiln test machine | Mods | Line of 3-24 segments, residence time, chunk-border pause GameTest | L |
| 5 | Pylon blocks, links and the Wrench link mode | Mods | Link/unlink/re-route, guide beam, invalid-link reasons, payload checks | L |
| 6 | `RingValidator` and the Injector | Mods | Every ring rule as a GameTest, cost budget test | L |
| 7 | Run state machine, detectors, recipes with energy/focus/detector | Mods | Spin-up, collision, beam loss, dump GameTests; unloaded-chunk and dupe suites; JEI shows the needs | L |
| 8 | Accelerator FX | Mods | Beam, pulse, collision, event display, beam loss; spark profile of 5 rings | L |
| 9 | Pylon and detector models | Assets | GeckoLib models via the pipeline, Brian's review round | L |

## Questions pour Brian

1. **Jusqu'où va le faisceau perdu ?**
   Aujourd'hui la spec dit 8 blocs. Il casse le premier bloc touché, puis s'arrête.
   Il ne casse jamais un bloc dans la zone protégée d'une autre équipe, ni un bloc
   incassable, ni une pièce d'accélérateur.
   Ma recommandation : 8 blocs, et un seul bloc cassé par perte. C'est assez pour faire mal
   à une base mal rangée, sans réaction en chaîne.

2. **Un anneau peut-il tourner quand ses pylônes sont dans des chunks déchargés ?**
   L'anneau est vérifié une fois, puis mémorisé dans l'Injecteur. Seuls les chunks de
   l'Injecteur et des détecteurs doivent rester chargés, soit environ 13 chunks pour un
   anneau géant. Sinon, il faudrait charger tout le tour, soit 30 chunks ou plus.
   Ma recommandation : oui. C'est plus léger pour le serveur, et sans risque, car un bloc
   dans un chunk déchargé ne peut pas changer.

3. **Quelle vapeur pour le Champ d'héliostats ?**
   Il faut un fluide vapeur entre le récepteur et la turbine. On peut créer notre propre
   vapeur, ou réutiliser celle d'un mod du pack.
   Ma recommandation : notre propre fluide, `arffornia:steam`, ajouté au tag `c:steam`.
   Les mods du pack qui acceptent ce tag pourront aussi l'utiliser.

4. **Quatre fours au maximum pour l'Alloy Furnace, ça te va ?**
   Avec 2 fours, on fait les alliages à deux métaux. Avec 3 fours, on ajoute les alliages à
   trois métaux. Avec 4 fours, on fait deux alliages à deux métaux en même temps. La durée
   ne change jamais. C'est construit dans Mods #110.
   Ma recommandation : garder 4. Au-delà, on construit un deuxième Alloy Furnace.

5. **Combien de détecteurs selon la taille de l'anneau ?**
   La règle actuelle donne 1 détecteur par tranche de 40 blocs d'anneau, avec 12 au maximum.
   Un anneau de 120 blocs a 3 détecteurs. Un anneau de 480 blocs en a 12.
   Ma recommandation : garder cette règle. Les chiffres exacts viendront des tests de jeu.
