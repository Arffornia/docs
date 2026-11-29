# Research · Large multiblocks: state of the art

| | |
|---|---|
| **Date** | 29 Nov 2026 (sources read that day) |
| **Initiative** | [#30](https://github.com/Arffornia/docs/issues/30) |
| **Related** | [002](../specs/002-machine-framework.md) (framework, chunk rules) · [009](../specs/009-ranks-roles-permissions.md) (force-load limits) · [022](../specs/022-spectacular-multiblocks.md) (accelerator, heliostats, Alloy Furnace) |
| **Status** | Research; its rules are applied in spec 022 |

## Question

Spec 022 asks for multiblocks up to 8x8 chunks: an accelerator ring of 100+ blocks and
heliostat fields. The owner requires that they:

- stay correct when part of them spans unloaded chunks: no partial state, no corruption,
  no dupes;
- do not lag;
- never break when any block is broken.

How do the best mods handle this today, and which rules should our framework adopt?

## Summary

- **Nobody force-loads for the player.** Mekanism, GregTech Modern and IE never take chunk
  tickets for a multiblock. The player chunk-loads, as spec 002 already says.
- **Unload is a pause, not a break.** ZeroCore (Extreme Reactors) and GregTech Modern
  pause a machine whose parts unload, and resume when they come back. Old mods that
  rescanned on chunk load, and saw half a structure, lost contents.
- **Validation runs on events.** Formation, block change in the bounds, and master load
  trigger it. Only Mekanism retries an unformed structure on a timer, every 10 ticks.
- **Most dupes come from the edges:** breaking, moving and saving. These are a part that
  drops twice, a block entity moved with its inventory, and state saved one tick late.
  They are not in the validation itself.
- **Oritech's accelerator is the reference for beam loss.** A particle that leaves its
  path flies `0.9 × √speed` blocks and breaks every block whose hardness is below its
  remaining momentum. It stops at unbreakable blocks. No chunk check is visible in that
  code path.

## Findings by topic

### 1. Validation cost and when it runs

| Mod | When | Cost control | Source |
|---|---|---|---|
| Mekanism | An unformed block retries every 10 ticks. A neighbour change in the bounds marks the structure for update. Right-click forces a check. | The validator is skipped while the structure is valid. One `MultiblockCache` per structure, keyed by UUID in saved data. | [TileEntityMultiblock](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/tile/prefab/TileEntityMultiblock.java), [Structure](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/Structure.java), [MultiblockManager](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/MultiblockManager.java) |
| Mekanism | Generic cuboid size | Bounds 3x3x3 to 18x18x18 by default | [CuboidStructureValidator L34](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/CuboidStructureValidator.java#L34) |
| GregTech Modern | On load, 2 ticks later. On rotation. On a block change inside the pattern (`onBlockStateChanged` invalidates it). | `checkStructurePattern` returns early unless the state needs an update. No periodic check found. | [MultiblockControllerMachine](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/api/machine/multiblock/MultiblockControllerMachine.java) |
| Immersive Engineering | Formed with the hammer, from a template. Disassembled from the template on break. | Fixed templates, so the check is bounded by the template | [TemplateMultiblock](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/api/java/blusunrize/immersiveengineering/api/multiblocks/TemplateMultiblock.java) |
| Oritech accelerator | No structure: the path is found as the particle moves, gate by gate, with a max gap of `clamp(√speed / 2, 2, 10)` | The cost is per particle step, not per structure | [AcceleratorParticleLogic](https://github.com/Rearth/Oritech/blob/f59dccee8924128d575a8642fa1a0a458a643e78/src/main/java/rearth/oritech/block/entity/accelerator/AcceleratorParticleLogic.java), [docs](https://moddedmc.wiki/en/project/oritech/latest/docs/particle_accelerator) |

Arffornia today: the Wrench forms a structure. Breaking any part disassembles it. Ports find
the master on each call (Mods #68). This is already event-driven.

### 2. Multi-chunk spans and chunk-load tickets

| Mod | Practice | Source |
|---|---|---|
| Mekanism | No chunk-loading code in the multiblock library. The maintainer's answer for a full-size matrix is that the player should chunk-load it. | [#3956](https://github.com/mekanism/Mekanism/issues/3956) |
| GregTech Modern | No tickets in the controller. Parts are looked up with `getMachine`, and only the parts that resolve are kept. | [MultiblockControllerMachine](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/api/machine/multiblock/MultiblockControllerMachine.java) |
| AE2 | Its one chunk loader, the Spatial Anchor, loads every chunk of the grid. Power grows with the chunk count: `80 + x(x+1)/2` AE/t. A network spread over partly loaded chunks "may malfunction". | [Spatial Anchor guide](https://guide.appliedenergistics.org/1.21/items-blocks-machines/spatial_anchor) |
| Create | Contraption entities take no tickets. A separate add-on mod exists to keep them loaded. | [AbstractContraptionEntity](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/content/contraptions/AbstractContraptionEntity.java), [Create Chunkloading](https://www.curseforge.com/minecraft/mc-mods/create-chunkloading) |
| Older mods | Several mods loaded chunks without tickets, by reading blocks in unloaded chunks, and that killed servers | [FTB forum](https://forum.feed-the-beast.com/threads/unexpected-excessive-chunk-loading-killing-servers.229639/) |

### 3. When part of the structure unloads

| Mod | Behaviour | Source |
|---|---|---|
| ZeroCore 2 (Extreme Reactors) | `detachPart(part, chunkUnloading)`: on a chunk unload an assembled machine is **paused** instead of broken. It is restored when the parts reload. | [AbstractMultiblockController](https://github.com/ZeroNoRyouki/ZeroCore2/blob/master/src/main/java/it/zerono/mods/zerocore/lib/multiblock/AbstractMultiblockController.java) |
| GregTech Modern | `onPartUnload` turns off active blocks and clears proxies. The machine waits for its parts. Recipe progress is kept. | [WorkableMultiblockMachine](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/api/machine/multiblock/WorkableMultiblockMachine.java) |
| Immersive Engineering | The master ticks only when its chunk is "safe" (`SafeChunkUtils.isChunkSafe`). `getSafeBE` never loads a chunk. | [MultiblockBEHelperMaster](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/main/java/blusunrize/immersiveengineering/common/blocks/multiblocks/blockimpl/MultiblockBEHelperMaster.java) |
| Big/Extreme Reactors, 1.7 to 1.12 | Players reported ports disconnecting after restarts or offline chunk-loading, and lost fuel. The forum advice was to keep a reactor inside one chunk. | [FTB forum 223577](https://forum.feed-the-beast.com/threads/problem-with-extreme-reactors-after-server-restart-or-offline-chunkloading-with-ftbutils.223577/), [214741](https://forum.feed-the-beast.com/threads/extreme-reactor-fluid-ports-disconnecting-on-server-restart.214741/) |
| General cause | A controller that rescans on its own chunk load sees the unloaded half as missing. The loaded parts get no "added" event. | [Forge forum](https://forums.minecraftforge.net/topic/62703-1122-solved-multiblock-chunk-load/) |

### 4. Block break and explosions

| Mod | Behaviour | Source |
|---|---|---|
| Mekanism | Any change at a position that is not internal invalidates the structure. `setRemoved` does too. | [TileEntityMultiblock](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/tile/prefab/TileEntityMultiblock.java) |
| GregTech Modern | A block change in the pattern invalidates the structure. | [MultiblockControllerMachine](https://github.com/GregTechCEu/GregTech-Modern/blob/1.20.1/src/main/java/com/gregtechceu/gtceu/api/machine/multiblock/MultiblockControllerMachine.java) |
| Oritech accelerator | An exiting particle traces `max(√speed, 0.4) × 0.9` blocks along its exit direction. It hurts entities on the way. For each block it hits, it calls `destroyBlock(pos, true)` (drops kept) when its momentum is above the block's hardness, and loses momentum equal to that hardness. Unbreakable blocks absorb it. A portal hit at high speed makes a black hole and an explosion. | [AcceleratorParticleLogic L187-240](https://github.com/Rearth/Oritech/blob/f59dccee8924128d575a8642fa1a0a458a643e78/src/main/java/rearth/oritech/block/entity/accelerator/AcceleratorParticleLogic.java#L187-L240), [ParticleAcceleratorBlockEntity L359-379](https://github.com/Rearth/Oritech/blob/f59dccee8924128d575a8642fa1a0a458a643e78/src/main/java/rearth/oritech/block/entity/accelerator/ParticleAcceleratorBlockEntity.java#L359-L379) |

At 10,000 m/s an Oritech particle can fly 90 blocks. That is the "across the map"
behaviour the owner wants to avoid.

### 5. Dupe and exploit classes

| Class | Example | Lesson |
|---|---|---|
| A part drops more than once | Mekanism [#8605](https://github.com/mekanism/Mekanism/issues/8605) (2026): a Digital Miner, a bounding-block machine, could be broken about four times, dropping a miner each time. It was fixed by moving logic into the pre-remove side effects. | Disassembly must be idempotent: one guard, one drop. |
| State saved one tick late | Mekanism [#8380](https://github.com/mekanism/Mekanism/issues/8380): the multiblock cache synced before the last injections, so contents were lost at shutdown. | Save from the master's own state, marked dirty on every change. |
| Moving a block entity with its inventory | Mekanism [#8538](https://github.com/mekanism/Mekanism/issues/8538) (Cardboard Box with AE2 storage) and AE2 [#8775](https://github.com/AppliedEnergistics/Applied-Energistics-2/issues/8775). AE2 changelog: spatial IO no longer recreates block entities ([PR #7521](https://github.com/AppliedEnergistics/Applied-Energistics-2/pull/7521)). | Parts and masters must refuse to be moved: pistons, contraptions, boxes. |
| Contraption state split | Create [#3090](https://github.com/Creators-of-Create/Create/issues/3090) (a contraption duplicated itself, then vanished) and [#325](https://github.com/Creators-of-Create/Create/issues/325) (pushed cogwheels duplicated) | One source of truth. Never two live copies of a structure. |
| Copy without contents | Create [#9864](https://github.com/Creators-of-Create/Create/issues/9864), duplicate of #9511: the Schematicannon prints a placard with its contents | Schematic and blueprint tools must not copy master contents. |
| Output ejection | Mekanism 10.5.16 changelog: a multiblock ejector dupe, fixed by ejecting once across all outputs ([changelog](https://modrinth.com/mod/mekanism/changelog)) | Each output leaves through one commit. |
| Old template dupes | IE coke oven glitch dropped extra blocks when broken (1.10 era, [FTB forum](https://forum.feed-the-beast.com/threads/immersive-engineering-coke-oven-visual-glitch-and-dupe.222160/)) | Restore and drop from the recorded original states only. |

### 6. Client sync and render culling

| Mod | Practice | Source |
|---|---|---|
| Mekanism | The sync tag holds volume, render location, bounds and inventory ID. Dirty multiblocks sync once at the end of the server tick. The formation sparkle plays only within 40 blocks. | [MultiblockData](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/MultiblockData.java), [MultiblockManager](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/lib/multiblock/MultiblockManager.java) |
| Immersive Engineering | The master returns a render box computed from the multiblock's shape and orientation | [MultiblockBEHelperMaster](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/main/java/blusunrize/immersiveengineering/common/blocks/multiblocks/blockimpl/MultiblockBEHelperMaster.java) |
| Create | The entity bounding box comes from `contraption.bounds`. Packets are event-driven, except a stall flag. | [AbstractContraptionEntity](https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/src/main/java/com/simibubi/create/content/contraptions/AbstractContraptionEntity.java) |
| Oritech | Event packets (`LastEventPacket`, `ParticleRenderTrail`) go to players tracking the **controller's** chunk only | [ParticleAcceleratorBlockEntity](https://github.com/Rearth/Oritech/blob/f59dccee8924128d575a8642fa1a0a458a643e78/src/main/java/rearth/oritech/block/entity/accelerator/ParticleAcceleratorBlockEntity.java) |

### 7. Tick budgets

| Mod | Practice | Source |
|---|---|---|
| Mekanism | Only the master ticks the multiblock data. Other segments run a cheap structure tick. A max-size matrix once cost about 40 % of the tick, in port and cell updates, not validation (2016-2019). | [TileEntityMultiblock](https://github.com/mekanism/Mekanism/blob/1.21.x/src/main/java/mekanism/common/tile/prefab/TileEntityMultiblock.java), [#3956](https://github.com/mekanism/Mekanism/issues/3956) |
| AE2 | Channel computation and network ticking were optimised (PR #8285, #8131). Large grids are the usual lag source. | [AE2 changelog](https://modrinth.com/mod/ae2/changelog?page=14) |
| Immersive Engineering | Server and client ticks return at once when the master's chunk is not safe | [MultiblockBEHelperMaster](https://github.com/BluSunrize/ImmersiveEngineering/blob/1.21.1/src/main/java/blusunrize/immersiveengineering/common/blocks/multiblocks/blockimpl/MultiblockBEHelperMaster.java) |
| IE on 1.21.1 | A combination with another mod froze the server thread on multiblock break, through ghost blocks | [IE #6431](https://github.com/BluSunrize/ImmersiveEngineering/issues/6431) |

Not verified: NuclearCraft's validation cadence and meltdown handling, and IE's explosion
handling. No primary source was found in the time given. Nothing above depends on them.

## Rules for our framework

These rules extend spec 002's chunk table. Spec 022 applies them.

| # | Rule | From |
|---|---|---|
| R1 | **Event-driven validation.** Validate on form, on link change, on a part break and on master load. Free-placed parts, such as mirrors, are rechecked round-robin at no more than one part per second. Nothing is validated per tick. | Mekanism, GT, IE |
| R2 | **Bounded shapes.** Every shape declares hard caps in code: block count, bounding box and part count. A GameTest asserts the worst-case validation time. | Mekanism 18³ cap |
| R3 | **Never read an unloaded chunk.** Check `level.isLoaded(pos)` before every read. An unloaded position is *unknown*, never *missing*. No machine takes a chunk ticket. Players force-load with FTB Chunks (spec 009). | IE `SafeChunkUtils`, FTB forum |
| R4 | **Unload pauses, never deforms.** The master holds the only state. Parts hold the master position and a **structure generation** number. A part that loads with a stale generation asks the master to revalidate. | ZeroCore, GT |
| R5 | **Abstract big structures.** A ring or a field is a validated, cached description on its master. It runs while the master's chunk is loaded, plus the chunks where items or fluids enter or leave. The rest may be unloaded, because blocks in unloaded chunks cannot change. | Oritech: packets and logic live on the controller |
| R6 | **One disassembly path, idempotent.** Player break, explosion, fluid, `/setblock` and the beam all call one method. A guard flag makes sure it runs once, and drops are restored from the recorded original states. | Mekanism #8605, IE coke oven |
| R7 | **Immovable.** Formed parts and masters refuse every mover: pistons (`PushReaction.BLOCK`), Create contraptions, and the Mekanism Cardboard Box (each mod's blacklist tag). Pylons and mirrors are moved only by breaking and placing. | Mekanism #8538, AE2 #7521, Create #3090 |
| R8 | **Commit once, save at once.** Inputs are taken and outputs given in one commit, which marks the master dirty. No state lives only in a tick pipeline. | Mekanism #8380, Mekanism ejector |
| R9 | **One renderer per master.** Its render box covers the structure, capped by R2. State packets are sent only on change, with a start tick so the client animates. Particles have a cap per event. | IE, Mekanism, Oritech |
| R10 | **Only the master ticks.** It sleeps when idle, and the spec states its per-tick budget. A spark profile is attached to the PR (spec 002). | Mekanism, IE |
| R11 | **Bounded destruction.** World damage from a machine is limited in distance and block count. It never loads chunks, and it respects claims. | Oritech flies up to 90 blocks |
| R12 | **Explicit caps on every scalable machine.** The code sets the maximum. Data maps may lower a number, never raise it above that maximum. | Owner rule, spec 022 |
| R13 | **Dupe GameTests per machine:** break mid-craft, explode mid-craft, unload and reload mid-craft, save and reload from disk. Each checks that item counts are conserved. | All of the above |
