# 032 · Performance budgets and architecture

| | |
|---|---|
| **Status** | Accepted: D1 and D2 answered by the owner on 2026-12-18, the model split on 2026-12-17. The benchmark runs on every PR; the fixes and the chunk rule are not built yet ([state](#state-on-2026-12-24)) |
| **Milestone** | M3 · Gameplay foundations (rules and pipeline); M4 · Vertical slice (server budget gate) |
| **Repos** | Arffornia_Mods (benchmark, budgets, fixes), Arffornia_Assets (world, LOD and cutaway models), docs |
| **Related** | [002](002-machine-framework.md) (framework, task 14) · [005](005-3d-model-pipeline.md) (model budgets) · [022](022-spectacular-multiblocks.md) (chunks and unloading) · [025](025-space-elevator-and-builder.md) (tower) · Research: [large multiblocks](../research/multiblock-state-of-the-art.md) · Mods [#244](https://github.com/Arffornia/Arffornia_Mods/pull/244) (GUI cutaway frame cost) · Fixes: Mods [#245](https://github.com/Arffornia/Arffornia_Mods/issues/245), [#246](https://github.com/Arffornia/Arffornia_Mods/issues/246), [#247](https://github.com/Arffornia/Arffornia_Mods/issues/247) |

## Summary

Arffornia now has big machines with animated GeckoLib models: a 19x19x55 Space Elevator of 1,387 cubes, accelerator
rings up to 8x8 chunks, kilns and tanks of hundreds of blocks. This spec sets the rules that keep them from lagging,
the budgets each machine must fit, and the pipeline that measures them on every PR.

Measured with the new benchmark ([Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249), commit f16a6e3, on top of `main` 9c9f511):

- **Server: fine.** A factory of 59 working masters (50 Smelters, 4 Tunnel Kilns, 2 Settling Tanks, a Heliostat
  Field, a running accelerator ring, a finished Space Elevator) adds **0.07 ms per tick** (median), 0.06 ms of it in
  Arffornia block entities. The tick budget is 50 ms.
- **Network: one real problem.** Each Tunnel Kiln resends its whole parts list about once a second: **14.5 KB/s for
  4 kilns** to each nearby player ([#245](https://github.com/Arffornia/Arffornia_Mods/issues/245)).
- **Client: the real cost.** **50 Smelters cost 5.7 ms per frame** on an RTX 5080, about 0.11 ms each for a 50-cube
  model, and **framework machines (Smelter, kiln, tank, Alloy Furnace, Assembler) vanish past 64 blocks** ([#246](https://github.com/Arffornia/Arffornia_Mods/issues/246)).

The pipeline is on `main` since 2026-12-17 ([Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249)): `make perf`, `make perf-client`, `make perf-models`, workflow `perf.yml`.
A formed machine will need only its master chunk loaded, not all its chunks as spec 002 said (D1).

## State on 2026-12-24

Read on Mods `main` 8ae89a34; server figures from its CI run (4 CPUs, no scaling applied to the values).

| | 2026-12-17, workstation | 2026-12-24, CI | Budget (CI allows 3 times the time) |
|---|---|---|---|
| MSPT added by the 59-machine factory, median | 0.07 ms | 0.155 ms | 2 ms |
| MSPT p95 with the factory | 0.72 ms | 1.27 ms | 10 ms |
| Costliest type per master (Particle Injector) | 6.24 µs | 7.9 µs | 30 µs |
| Smelter | 0.83 µs | 2.59 µs | 5 µs |
| Bytes to one player, whole factory | 14,915 B/s | 11,664 B/s | 4,000 B/s (waiver, #245) |
| 4 Tunnel Kilns | 14,484 B/s | 11,040 B/s | 2,000 B/s (waiver, #245) |
| 50 Smelters | 0 | 335 B/s | 500 B/s |

The two machines differ, so the time columns do not show a slowdown by themselves.

| Item | State |
|---|---|
| Benchmark, budgets, model lint | Done, every PR, `main` and nightly |
| Sync packets (#245) | Partly: positions are packed, about a quarter fewer bytes. The parts list still goes out with every state change |
| Port calls (#247, H3) | Partly: they no longer load the master's chunk. The search in the parts list on each call remains |
| Disassembly in unloaded chunks (#247, M2) | Open: it still loads the master's chunk, on purpose, so that no machine works with a hole |
| Chunk rule D1 | Not built: the Tunnel Kiln still pauses unless every chunk it spans ticks |
| Idle machines asleep (L1) | Not built |
| Distance tiers and LOD (#246) | Not built: no LOD model, framework machines still vanish past 64 blocks |
| Smelter cutaway for its screen | Done ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/pull/250)), 296 cubes and 22 bones |

**Client numbers are out of date.** They were taken with a 50-cube Smelter. The accepted model has 235 cubes and 14
bones, and the Assembler 399 cubes, one under its cap. Run `make perf-client` again before trusting the client table.

**What this does not say.** The benchmark holds Arffornia machines and one player. It does not measure the rest of the
pack, world generation or ten players in ten places, which is what loads a real server. That needs a session with
several players and a spark profile before the private beta.

## Goals

- Written rules for rendering, ticking, chunks and network, each tied to how a large mod does it.
- A budget per machine type, per model and per frame view, kept in one data file and enforced by CI.
- One chunk rule for every multiblock, consistent with what the owner decided for the accelerator ring.
- The owner's model split (world model, GUI cutaway model) turned into budgets and a lint.

## Non-goals

- Fixing the findings: they are issues [#245](https://github.com/Arffornia/Arffornia_Mods/issues/245) to
  [#247](https://github.com/Arffornia/Arffornia_Mods/issues/247).
- Flywheel instancing: it switches itself off under shader packs (see R-R7), so the baseline must be cheap without it.
- A production ledger for unloaded chunks (still shelved, spec 025).
- Low-end client hardware numbers: only the owner's workstation was measured so far (D2 adds simulated PCs).

## How large mods do it

Each rule below comes from reading the source of the mod named. Links are in
[Sources](#sources). "Unverified" marks what was not confirmed in source.

### Rendering

| # | Rule | Who does it |
|---|---|---|
| R-R1 | One renderer per formed structure, on the master; parts draw nothing and carry no render data. | Mekanism `MultiblockTileEntityRenderer`, IE `MultiblockBEHelperMaster` |
| R-R2 | The render box covers the structure, is computed once and cached, never `AABB.INFINITE`. `shouldRenderOffScreen` is true for a structure bigger than its master's section. | Mekanism, IE `CachedValue`, Create `CachedRenderBBBlockEntity`; Embeddium tests the box of every candidate each frame |
| R-R3 | `getViewDistance` is sized to the structure. The NeoForge default is 64 blocks **from the master's centre**, so a big machine vanishes past 64 blocks. | NeoForge 21.1 `BlockEntityRenderer` defaults |
| R-R4 | Static geometry is baked once (chunk mesh or a cached buffer) and only transformed; only moving parts are redrawn per frame. | Create contraption `SuperByteBufferCache`; Mekanism, IE |
| R-R5 | GeckoLib has no vertex cache: every cube of every bone is re-transformed on the CPU every frame, and animation is evaluated per render. Cost grows with cubes x machines on screen. Hidden bones and hidden children are skipped. | GeckoLib 4 `GeoRenderer.renderRecursively`, `AnimationProcessor` |
| R-R6 | Far objects update less often: Flywheel's limiter updates visuals every 1, 2, 3, 5, 7, 11... frames by distance, first slowdown about 45 blocks. | Flywheel `BandedPrimeLimiter` |
| R-R7 | Instancing is a bonus, not the plan: Flywheel turns its instancing backends off when a shader pack is in use and falls back to plain BERs. | Flywheel `Backends`, `IrisCompat` |
| R-R8 | Visual updates are queued on state change, never per tick. | Create `VisualizationHelper.queueUpdate` |
| R-R9 | No allocation and no world read per frame in a renderer: reuse scratch vectors, cache what syncs. | general; audit findings M5, M6, M10, L4 |

### Server ticking

| # | Rule | Who does it |
|---|---|---|
| R-T1 | Only the master ticks. | Mekanism, IE, GTM |
| R-T2 | Idle machines sleep: unsubscribe from ticks or back off, and wake on an event (inventory change, neighbour, power). | GTM `RecipeLogic` unsubscribes when idle; AE2 `TickRateModulation` `SLEEP`/`IDLE`, `alertDevice` |
| R-T3 | Recipe search only when the inventory changed, and throttled. | GTM `recipeDirty`, `% 5`; Mekanism |
| R-T4 | Validation is event-driven and spread out, never per tick. | Mekanism `recheckStructure` on half-second ticks; GTM forms on events (research R1) |
| R-T5 | Capabilities through `BlockCapabilityCache`, built on load. | NeoForge docs; Mekanism `OutputTarget` |
| R-T6 | Network-wide recomputation only when the network changed. | Create `KineticNetwork` (stress and capacity sync only on change) |
| R-T7 | Mark dirty and sync at commit, not every tick. | Mekanism dirty flags synced once at tick end |

### Chunks

| # | Rule | Source |
|---|---|---|
| R-C1 | **Never call `getBlockEntity` or `getBlockState` on a position not proven loaded.** On the server thread `Level.getBlockEntity` goes through `getChunkAt`, which **loads or generates the chunk synchronously**. Guard with `isLoaded(pos)` (does not load) or `getChunkNow`. | vanilla 1.21.1 `Level.getBlockEntity` (read); IE `SafeChunkUtils` |
| R-C2 | Loaded is not ticking: `ServerLevel.shouldTickBlocksAt` checks the block-ticking range. | vanilla 1.21.1 |
| R-C3 | Machines never take chunk tickets; players force-load with FTB Chunks within rank limits. | spec 002, spec 009 |
| R-C4 | An abstract structure (validated description on the master) runs from its master chunk; parts in unloaded chunks cannot change. | research R5, spec 022 ring |

### Network

| # | Rule | Who does it |
|---|---|---|
| R-N1 | Send only on change, and only what changed. The full description (parts, original states) goes with the chunk; a state change sends a small state packet. | Mekanism `needsPacket`; Create `sendData` through `blockChanged` |
| R-N2 | Animation runs on the client from a synced start tick; nothing is sent per tick. | spec 022 accelerator FX (already done) |
| R-N3 | Serverbound packets that change state have a rate limit. | audit L7 |

### Very large structures

No large mod ships an LOD for a structure this size: Mekanism and IE draw the full model from the master with a
structure-sized box; Create bakes a contraption once. For the Space Elevator this means: one cached render box, a
`getViewDistance` covering the tower, a baked far mesh, animation only near (R-L1 below), and no per-frame rebuild
of its 1,387 cubes past the near tier.

## Rules for Arffornia

### Models: world, distance LOD, GUI cutaway

Owner decision 2026-12-17: a machine has a **world model** (exterior only, lean) and a **GUI cutaway model** (the
designed interior), drawn only while its screen is open. Spike Mods#244 measured the cutaway at about 0.06 ms of CPU
per frame, so the interior can be rich as long as the world never draws it.

| Model | Path (mod assets) | Cubes | Bones | Drawn |
|---|---|---|---|---|
| World | `geo/block/<id>.geo.json` | 400 | 48 | in the world, near tier |
| World LOD | `geo/block/lod/<id>.geo.json` | 120, and at most 30 % of the world model | 16 | far tier; baked, no animation |
| GUI cutaway | `geo/gui/<id>.geo.json` | 1,500 | 96 | only by the machine's screen |
| Space Elevator (exception) | world 1,500 / 80 bones; LOD 400 / 24 bones (inside the 30 % share of its 1,387 cubes) | | | one per team |

- The cutaway is loaded when the screen opens and is never referenced by a world renderer (`make perf-models` fails
  on a `geo/gui/` path outside `client/screen/`).
- Hidden bones in the shared baked model are restored in a `finally` after the GUI frame (leak seen in Mods#244).
- Owner decision: [decisions log, 2026-12-17](../decisions/log.md) ("Each machine has two models").
- Asset side: the Arffornia_Assets machine-model skill exports the three files; the cutaway carries the locators
  and interior geometry the screen needs.

### Distance tiers (R-L1)

| Distance from the camera to the structure box | What is drawn |
|---|---|
| 0 to 32 blocks | world model, animated while the machine works |
| 32 to 64 blocks | world model, frozen pose (no animation evaluation) |
| 64 blocks to the render distance | LOD mesh, baked once into a cached buffer, never vanishing |
| any distance, machine idle | frozen pose or the static shell in the chunk mesh |

Distances are measured to the structure box, not the master block (R-R3). No glow layer is budgeted: the standing
rule of 2026-12-16 forbids glow in visuals, so the Space Elevator's existing glow layer is to be removed, not tiered (#246).

### Server

Every rule above applies. In Arffornia terms:

- Parts, pylons, mirrors and detectors never tick (done).
- A master sleeps 20 ticks when idle, output-full or paused, and wakes on inventory change (audit L1).
- No world read of an unloaded position (R-C1); disassembly of a structure whose parts are unloaded is queued and
  applied when they load, as `AcceleratorRings` notices do (audit M2).
- Port handlers cache their master and do no search per call (audit H3).
- Recipe and fluid-filter lookups are cached (audit M4, M7, L5).

### Network

- `getUpdateTag` (chunk load) carries the parts and original states; status, working, lots and tank level go in a
  small state packet (audit M3, [#245](https://github.com/Arffornia/Arffornia_Mods/issues/245)).
- The Space Elevator update tag carries phase, facing and power, not its 70-slot storage (audit L6).

## Chunk loading: one rule for every multiblock (D1)

### What was said

- Owner, 2026-11-29 ([decisions log](../decisions/log.md)): "Accelerator rings up to 8x8 chunks, robust to unloaded
  chunks and block breaks."
- Spec 022 D10, owner answer: "Ring with pylons in unloaded chunks: runs; only the Injector and detector chunks stay
  loaded (about 13 for a giant ring)." docs#93: "The ring is stored on the Injector, so it runs with only the
  Injector and detector chunks loaded. Pylons that load with a stale generation trigger a revalidation."
- Research rule R5: "A ring or a field is a validated, cached description on its master. It runs while the master's
  chunk is loaded, plus the chunks where items or fluids enter or leave."
- The owner's remark that "a completed machine should not need all its chunks loaded" was not found written for
  machines in general: no decision row, spec or issue says it outside the ring. The ring decisions above are the
  closest record.

### The tension

Spec 002 still says: "The master ticks only when every chunk of its bounding box is loaded and entity-ticking",
with a 2x2-chunk footprint cap (D9) to keep that check cheap. The code is split three ways:

| Machine | Today |
|---|---|
| Particle Accelerator | runs with the Injector chunk loaded; detectors idle in unloaded chunks (spec 022) |
| Tunnel Kiln | pauses unless every chunk it spans is block-ticking (spec 002 rule) |
| Smelter, Alloy Furnace, Assembler, Settling Tank | no guard at all: they run with parts unloaded, and a pipe on a port or a disassembly can read an unloaded master or part, which loads its chunk (audit H3, M2) |

### Options

| Option | Rule | For | Against |
|---|---|---|---|
| **(a)** spec 002 as written | every chunk of the box loaded and ticking, else pause | simplest to reason about | a machine on a chunk border pauses whenever a player walks away from one side; teams must force-load more chunks; contradicts the ring decision |
| **(b)** master chunk + cached validity | a formed machine runs while its **master chunk** ticks. The structure is a cached description on the master with a generation number. Parts in unloaded chunks are trusted (they cannot change). A part chunk that loads with a stale generation asks for revalidation; a part break notifies the master (or queues a notice). **Ports in unloaded chunks are inactive**: nothing enters or leaves there, the machine works on its internal buffers. | one rule for every machine including the ring; fewer force-loaded chunks; cheapest check (one `isLoaded`); matches research R5 | needs the generation number and notices on every shape, not only the ring; a player may see a machine work whose far end is not loaded (expected, as for the ring) |
| **(c)** (b) for "static" machines, (a) for machines with moving contents (Tunnel Kiln) | | keeps the kiln's current behaviour | two rules; the kiln's lots are internal state on the master anyway |

**Decided: (b)**, owner, 2026-12-18. It generalises what the owner already chose for the ring, it is what research R5 says, and
it removes the chunk reads that load chunks today. Spec 002's row is superseded, and the Tunnel Kiln pause goes when the rule is built; the
2x2 footprint cap stays as a design cap (machines readable on screen), no longer as a performance need.

## Budgets

All budgets live in `tools/perf/budgets.json` (Mods). A budget is raised only in a PR that says why. A known
problem gets a **waiver**: a ratchet that may not grow, naming the issue that removes it.

### Server (reference workstation; CI multiplies time budgets by 3)

| Check | Budget | Measured (f16a6e3) |
|---|---|---|
| MSPT added by the factory (median) | 2 ms | 0.07 ms |
| MSPT p95 with the factory | 10 ms | 0.72 ms |
| Smelter, per master | 5 µs/tick | 0.83 |
| Tunnel Kiln | 15 µs/tick | 1.50 |
| Settling Tank | 10 µs/tick | 1.41 |
| Heliostat receiver | 20 µs/tick | 4.16 |
| Steam turbine | 5 µs/tick | 1.85 |
| Particle Injector (running ring) | 30 µs/tick | 6.24 |
| Space Elevator | must not tick (2 µs/tick cap if it ever does; the gate accepts no tick) | does not tick |
| Masters working at the end of the run | Smelter 90 %, kiln 75 %, tank 50 %, receiver, Injector, Elevator 100 % | all 59 working |

A new ticking block entity type without a budget entry fails the gate.

### Network (bytes, never scaled)

| Check | Budget | Measured |
|---|---|---|
| Whole factory, to one player in the middle | 4,000 B/s | 14,915 B/s (waiver 17,000, #245) |
| Tunnel Kiln updates (4 kilns) | 2,000 B/s | 14,484 B/s (waiver 16,000, #245) |
| Settling Tank updates (2 tanks) | 1,000 B/s | 350 B/s |
| Smelter, Injector, receiver, Elevator | 500 / 500 / 500 / 100 B/s | 0 |

### Client (RTX 5080, 1600x900, render distance 12; local only, regressions only, D2)

| View | Median budget | p95 budget | Measured median / p95 |
|---|---|---|---|
| empty sky (reference) | 8 ms | 12 ms | 0.30 / 0.50 |
| whole factory from 90 blocks | 16.7 ms | 25 ms | 2.32 / 4.44 (machines past 64 blocks not drawn, #246) |
| 50 Smelters close | 16.7 ms | 25 ms | 6.02 / 9.39 |
| Space Elevator tower | 16.7 ms | 25 ms | 2.30 / 4.11 |
| cost of a view over the sky view | 4 ms | | Smelters 5.72 (waiver 7.0, #246) |

### Models

See [Models](#models-world-distance-lod-gui-cutaway). On 2026-12-24: Smelter 235 cubes / 14 bones, Assembler 399 / 21,
Space Elevator 1,387 / 65; Smelter cutaway 296 / 22.

## Pipeline

Built in Arffornia_Mods, [Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249) (issue [#248](https://github.com/Arffornia/Arffornia_Mods/issues/248)):

| Step | What | Where |
|---|---|---|
| Scenario | 50 Smelters, 4 Tunnel Kilns across chunk borders, 2 Settling Tanks, a Heliostat Field of 16 mirrors, a running ring (8 pylons, 2 Spectrometers), a finished Space Elevator; built through the same helpers as the dev scenes; harness-side supply lines keep every machine working | `scene/PerfScenario` |
| Server benchmark | headless GameTest server (`runPerfServer`, template namespace `arffornia_perf` so `make gametest` never runs it). A player joins on an in-memory connection in the middle of the factory. Settle 100 ticks, baseline 300 ticks, build, warm up 600, measure 1,200. Records every tick's work time, every block entity's tick time (NeoForge `TimeTracker`) and every clientbound packet, encoded to count its bytes. About 35 s. | `gametest/PerfBenchmark`, `make perf` |
| Client benchmark | the same factory as dev scene `perf`, 600 frames per view from 4 fixed views, on the real GPU through a headless weston (method of Mods#244), render distance 12. About 45 s. | `make perf-client`, `tools/perf/gpu-run.sh` |
| Model lint | cube and bone budgets per world, LOD and cutaway model; LOD at most 30 % of its world model; no `geo/gui/` model in a world renderer | `make perf-models` |
| Gate | `tools/perf/check.py` compares results with `budgets.json`, writes `build/perf/report.md`, exits 1 on a budget exceeded | `make perf-check` |
| CI | `perf.yml`: models and server benchmark on every PR, on main and nightly; report in the job summary, JSON as an artifact | Mods `.github/workflows/perf.yml` |
| Profiling a regression | spark on a dev server: `/spark profiler start --timeout 60 --only-ticks-over 10`, `/spark tickmonitor --threshold-tick 20` | by hand |

Rules for using it:

- A machine PR adds its type to the scenario and a budget entry; a model PR passes `make perf-models`.
- Every flagship machine PR attaches `build/perf/report.md` (replaces spec 002's "spark profile of 50 machines").
- The GameTest server runs ticks back to back, so its MSPT is work time per tick, not wall time.
- The loaded MSPT includes `TimeTracker`'s own cost per ticking block entity, so the delta errs high. The harness's
  supply lines run after each tick is timed.
- Client numbers come from one GPU; they catch regressions on that machine, not low-end performance (D2: simulated PCs).

## Audit of `main` (9c9f511)

22 findings: 0 critical, 3 high, 10 medium, 9 low, plus 2 found by the benchmark (kiln traffic measured, machines
vanishing past 64 blocks). Spec 002 task 14 is **partial**: the chunk guard and its GameTest exist for the Tunnel
Kiln only, no machine sleeps when idle, no 50-machine profile existed before this pipeline.

| # | Finding | Issue |
|---|---|---|
| H1 | `BuiltBlocksRenderer` redraws every part block every frame (tank up to about 386 blocks, kiln about 200, detector about 100) | [#246](https://github.com/Arffornia/Arffornia_Mods/issues/246) |
| H2 | Space Elevator: no LOD; 1,387 cubes rebuilt every frame to the full render distance, twice with the glow layer | [#246](https://github.com/Arffornia/Arffornia_Mods/issues/246) |
| H3 | Port handlers resolve the master and search the parts list on every item, fluid and energy call | [#247](https://github.com/Arffornia/Arffornia_Mods/issues/247) |
| M3 | The update tag resends the whole parts list on every state change (measured: 3.6 KB per kiln per second) | [#245](https://github.com/Arffornia/Arffornia_Mods/issues/245) |
| M2 | Disassembly reads parts and master without `isLoaded`, which loads their chunks on the main thread | [#247](https://github.com/Arffornia/Arffornia_Mods/issues/247) |

The full list is in [#245](https://github.com/Arffornia/Arffornia_Mods/issues/245),
[#246](https://github.com/Arffornia/Arffornia_Mods/issues/246) and [#247](https://github.com/Arffornia/Arffornia_Mods/issues/247).

## Decisions

| # | Question | Options | Recommendation | Status |
|---|---|---|---|---|
| — | Separate world and GUI cutaway models | | | **Decided** by the owner, 2026-12-17 ([log](../decisions/log.md)) |
| D1 | Chunk rule for formed machines | (a) every chunk loaded; (b) master chunk + cached validity, ports in unloaded chunks inactive; (c) mixed | **(b)** | **Decided (b)**, owner, 2026-12-18 ([log](../decisions/log.md)). Not built yet |
| D2 | Client reference hardware | (a) the owner's RTX 5080 only; (b) also a mid-range profile measured by hand | (a) now, (b) before Bêta 1 | **Decided**, owner, 2026-12-18: budgets are set on a simulated mid-range PC and a simulated low-end PC. The RTX 5080 only catches regressions. The lab starts as a game limited in CPU, GPU and RAM on the workstation; other real PCs come later. Not built yet |

## Work breakdown

| # | Task | Repo | Verify | Effort |
|---|---|---|---|---|
| 1 | Benchmark, budgets, model lint, CI workflow | Mods | `make perf`, `make perf-models` green | done ([Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249)) |
| 2 | State-only sync packets | Mods [#245](https://github.com/Arffornia/Arffornia_Mods/issues/245) | waiver removed | M |
| 3 | Distance tiers, LOD, static shell, view distance | Mods [#246](https://github.com/Arffornia/Arffornia_Mods/issues/246) + Assets | client waiver removed; overview shows every machine | L |
| 4 | Server-side fixes, chunk rule per D1, idle sleep | Mods [#247](https://github.com/Arffornia/Arffornia_Mods/issues/247) | `make perf` green, chunk GameTests for every shape | L |
| 5 | Machine-model skill exports world, LOD and cutaway models | Assets | `make perf-models` on the exported files | M |
| 6 | Performance pipeline in the [pipeline catalogue](../pipelines/index.md) | docs | `make check` | done (this PR) |
| 7 | Simulated mid-range and low-end PCs for `make perf-client`, then new client budgets | Mods | a report per PC profile | M |
| 8 | One session with several players on the whole pack, spark profile kept | Playtest | MSPT and heap under play, compared with the budgets | S |

## Sources

- Create 6 (1.21.1): [KineticBlockEntityRenderer](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/content/kinetics/base/KineticBlockEntityRenderer.java), [KineticNetwork](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/content/kinetics/KineticNetwork.java), [ContraptionEntityRenderer](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/content/contraptions/render/ContraptionEntityRenderer.java), [SyncedBlockEntity](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/foundation/blockEntity/SyncedBlockEntity.java)
- Flywheel 1.0: [Backends](https://github.com/Engine-Room/Flywheel/blob/1.21.1/dev/common/src/backend/java/dev/engine_room/flywheel/backend/Backends.java), [BandedPrimeLimiter](https://github.com/Engine-Room/Flywheel/blob/1.21.1/dev/common/src/main/java/dev/engine_room/flywheel/impl/visual/BandedPrimeLimiter.java), [AbstractBlockEntityVisual](https://github.com/Engine-Room/Flywheel/blob/1.21.1/dev/common/src/lib/java/dev/engine_room/flywheel/lib/visual/AbstractBlockEntityVisual.java)
- Mekanism 1.21.x: [TileEntityMultiblock](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/tile/prefab/TileEntityMultiblock.java), [MultiblockManager](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/MultiblockManager.java), [MultiblockTileEntityRenderer](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/client/render/tileentity/MultiblockTileEntityRenderer.java)
- GregTech CEu Modern (1.20.1 branch, check on 1.21.1): [MetaMachine](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/api/machine/MetaMachine.java), [RecipeLogic](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/api/machine/trait/recipe/RecipeLogic.java)
- AE2 1.21.1: [TickManagerService](https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/1.21.1/src/main/java/appeng/me/service/TickManagerService.java), [TickRateModulation](https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/1.21.1/src/main/java/appeng/api/networking/ticking/TickRateModulation.java)
- Immersive Engineering 1.21.1: [MultiblockBEHelperMaster](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/main/java/blusunrize/immersiveengineering/common/blocks/multiblocks/blockimpl/MultiblockBEHelperMaster.java), [SafeChunkUtils](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/api/java/blusunrize/immersiveengineering/api/utils/SafeChunkUtils.java)
- Embeddium (21.4 branch): [EmbeddiumWorldRenderer](https://github.com/embeddedt/embeddium/blob/21.4/neoforge/src/main/java/org/embeddedt/embeddium/impl/render/EmbeddiumWorldRenderer.java)
- GeckoLib 4 (1.21.1): [GeoRenderer](https://github.com/bernie-g/geckolib/blob/1.21.1/common/src/main/java/software/bernie/geckolib/renderer/GeoRenderer.java), [GeoBlockRenderer](https://github.com/bernie-g/geckolib/blob/1.21.1/common/src/main/java/software/bernie/geckolib/renderer/GeoBlockRenderer.java); no official benchmark exists
- NeoForge: [capabilities docs](https://github.com/neoforged/Documentation/blob/main/docs/inventories/capabilities.md); 21.1.172 sources for `Level.getBlockEntity`, `shouldTickBlocksAt`, `TimeTracker`, `BlockEntityRenderer` defaults
- spark: [commands](https://github.com/lucko/spark-docs/blob/main/docs/commands.mdx), [TPS and MSPT](https://github.com/lucko/spark-docs/blob/main/docs/guides/tps-and-mspt.md)
- Not verified: Thermal multiblocks, FerriteCore requirements, ModernFix compatibility contract (only that mods must not bake every model eagerly), a GameTest-based perf gate in any other mod (none found)
