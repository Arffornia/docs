# 034 · Voltage tiers and transformers

| | |
|---|---|
| **Status** | Proposed. Agent design for the owner's request of 2026-12-24. D1 and D2 are the owner's; D3 to D6 are "agent, under the owner's delegation of 2026-12-21, reversible" |
| **Milestone** | M3 · Gameplay foundations, after the private demo (D2) |
| **Repos** | Arffornia_Mods (port, transformer, data map, texts), Arffornia_Assets (models), docs (machine list, generator data) |
| **Related** | [002](002-machine-framework.md) (ports) · [022](022-spectacular-multiblocks.md) (Tunnel Kiln, Particle Accelerator) · [028](028-first-arffornia-materials.md) (drives) · [029](029-cross-mod-alternatives.md) X2, M1, M2 · [035](035-gas-port.md) · decision log 2026-12-09 "Power and locks principle" |

## Summary

The owner asked on 2026-12-24 to align with Immersive Engineering (IE): machines that need a higher or lower
voltage, transformers, and so on.

1. Three tiers with IE's names: **Low**, **Medium**, **High**.
2. **Any plain FE cable is Low.** The first machines stay as they are.
3. A Medium or High machine has a Medium or High energy port. Place an Arffornia **Transformer** against that
   port and connect any cable to the transformer.
4. An IE medium or high voltage connector against the port also works. IE is never required.
5. A wrong voltage stops the energy and says why. Nothing burns, breaks or explodes.

## What Immersive Engineering does

Read in the pack's jar, `ImmersiveEngineering-1.21.1-12.4.2-194` (decompiled). Values are the defaults of
`IEServerConfig`. Arffornia_Provisioning tracks no IE config file that would change them.

| | Low (LV) | Medium (MV) | High (HV) |
|---|---|---|---|
| Wire | copper | electrum | steel |
| Wire limit, FE/t | 2,048 | 8,192 | 32,768 |
| Connector limit in and out, FE/t | 256 | 1,024 | 4,096 |
| Longest wire, blocks | 16 | 16 | 32 |
| Loss on a wire of full length | 1.25 % | 0.3 % | 0.08 % |
| Accumulator, FE and FE/t | 100,000 at 256 | 1,000,000 at 1,024 | 4,000,000 at 4,096 |

| Question | Answer | Source |
|---|---|---|
| What is a voltage? | A category name on a wire type. A connector accepts only wires of its category, and one wire unless it is a relay | `WireType.getCategory`, `EnergyConnectorBlockEntity.canConnectCable` |
| What does a transformer do? | Joins two wires of different categories, both ways, with no loss. It passes at most the lower of the two wire limits. The basic one joins LV and MV, the HV one joins HV with LV or MV | `AbstractTransformerBlockEntity`, `TransformerHVBlockEntity` |
| What if the power is too high? | A **wire** that carries more than its limit burns. No machine is damaged | `EnergyTransferHandler.burnOverloaded` |
| Does a source need a voltage? | No. Any FE source can feed an HV connector directly | `ConnectorEnergyStorage.receiveEnergy` |
| What does a machine receive? | A plain `IEnergyStorage.receiveEnergy(amount, simulate)` call, with no voltage | `EnergyConnectorBlockEntity.tickServer` |

So in IE a voltage is a **family of wires with a throughput**. The FE interface gives a machine no way to check it.

## How a machine can know the tier

NeoForge 21.1.172 `IEnergyStorage` has six methods: receive, extract, stored, maximum, can extract, can
receive. None carries a voltage or says who is calling. A machine can use only:

| Signal | Reliable? |
|---|---|
| The amount offered in a call | No. A connector offers what it holds, up to its limit: an HV line that is nearly empty offers less than a full LV line |
| The block that touches the port on the face the energy comes through | Yes. The port has one energy handler per face, so it can look at the neighbour on that face |
| A tier that our own block declares | Yes, for our blocks only |

## Three designs

| | A. Transfer rate only | B. Connector or cable attached | C. Our port and transformer |
|---|---|---|---|
| The player does | Brings enough FE/t | Uses the right IE connector, or a listed cable of another mod | Places a transformer against the port |
| The player sees | "Needs 1,024 FE/t" | "Needs a medium voltage connector" | A port with two rings and a transformer with two rings |
| Create | Rotation has its own port and no voltage: same in A, B and C | Same | Same |
| AE2 | Its FE tunnel works if the rate is enough | No tier, so refused or put on a list | Low, then a transformer |
| Mekanism cables | A cable segment holds 8,000 (Basic) to 8,192,000 (Ultimate) in Mekanism's own unit. The grades match no IE rate | Four cable grades to map to three voltages, a choice of ours | Low, then a transformer |
| Pipez, Powah, Ender IO, LaserIO, Applied Flux | Same. A Pipez pipe goes from 256 to 131,072 FE/t with upgrades | One entry per block. An upgraded pipe keeps the same block, so its grade is not visible | Low, then a transformer |
| Bypass | Any good cable | Forgotten or new blocks in the list | See [Bypass](#bypass) |
| Rule 2026-12-09 "never force another mod" | Kept | **Broken**: Medium would need IE or a chosen cable mod. The demo pack does not ship IE | Kept |
| Cost | S | M, plus upkeep at every pack update | M, plus models |
| Verdict | Not a voltage, only a power need | Forces a mod | **Recommended** |

## Design

### Rules

| # | Rule |
|---|---|
| V1 | Tiers are Low, Medium, High. A port accepts its own tier only |
| V2 | A neighbour with no declared tier is Low. This covers every FE block of every mod |
| V3 | A block declares its tier in the block data map `arffornia:supply_voltage`. It holds our transformers and `immersiveengineering:connector_mv` and `connector_hv`, as optional entries. No IE code is called |
| V4 | The port reads the tier of the block on the face the energy comes through, and refreshes it when a neighbour changes |
| V5 | Wrong tier: `receiveEnergy` returns 0. `canReceive` stays true, so cables keep their connection |
| V6 | Fire and rotation have no voltage |

### Transformer

| | Medium Transformer | High Transformer |
|---|---|---|
| Takes, on every side but the front | any tier | any tier |
| Gives, on the front | Medium | High |
| Limit, FE/t | 1,024 | 4,096 |
| Loss | none | none |

- One block, full size. The front turns towards the port it is placed against.
- One transformer is always enough: there is no chain to build. IE's HV transformer also joins LV to HV.
- It only steps up. Our Low ports need no step-down, because plain cables are already Low. An IE player who
  brings High to a Low port uses IE's own transformer.
- It holds one second of its limit and has no screen.

### Tier of each machine

| Machine | Energy port today | Tier | Why |
|---|---|---|---|
| Smelter | none: firebox or rotation | none | Tier 0, coal |
| Alloy Furnace | yes | **Low** | Stage 1. Shipped recipe: 10 FE/t |
| Assembler | yes | **Low** | Stage 1. Shipped recipes: 10 FE/t |
| Settling Tank | none | none | Passive |
| Tunnel Kiln | yes, FE only | **Medium** | A later machine: up to 24 lots at once, each paying its own FE/t |
| Particle Accelerator (Injector) | yes, FE only | **High** | Up to 1,920 FE/t with default stats (16 boosters at boost 3, 40 FE/t each) |
| Detectors | none | none | Powered by the beam |
| Steam Turbine | gives FE | Low | A plain source, 200 FE/t with default stats |

A new machine that also accepts a firebox or rotation is Low. Medium and High are for FE-only machines.

### Too low and too high

| Case | What happens | Message (EN / FR) |
|---|---|---|
| Too low | The port takes nothing. The craft pauses and keeps its progress | "Voltage too low: this port needs Medium. Place a Medium Transformer against it." / "Tension trop basse : ce port demande du moyen. Placez un transformateur moyen contre lui." |
| Too high | The same (D1) | "Voltage too high: this port takes Low. Use a plain cable." / "Tension trop haute : ce port prend du bas. Utilisez un câble ordinaire." |
| Right tier, not enough energy | As today: `NO_ENERGY` | unchanged |

No block is destroyed. In IE only an overloaded wire burns, machines never do, and a new player should not lose
a machine to a wrong cable. The message shows in the machine screen, in the port tooltip, in Jade and on right
click of the port. A machine shows the voltage message only when no port brings the right tier.

### How the port shows its tier

- **One, two or three ceramic rings** around the socket. The count reads without colour.
- Metal of the socket: copper, electrum, steel, as IE's wires.
- The transformer front has the same rings. The player matches two rings with two rings.
- Input stays blue (owner, 2026-12-22). No lightning on the sides, no arrows, no glow (owner, 2026-12-24).
- The hologram and the parts list name the exact port, so the player learns the tier while building.

`arffornia:energy_input_port` keeps its id and becomes the Low port. New ids: `energy_input_port_medium`,
`energy_input_port_high`, `transformer_medium`, `transformer_high`.

### Progression

| Moment | What opens |
|---|---|
| Tutorial and stage 1 | Low only. The word "voltage" is not shown, except in the port tooltip |
| The milestone that opens the Tunnel Kiln | Medium port and Medium Transformer, with it. No extra milestone. The stage is 5 in [machines.json](017-progression-model/machines.json) and 3 in the open catalogue ([docs#184](https://github.com/Arffornia/docs/pull/184)) |
| The milestone that opens the Injector | High port and High Transformer |

Base recipes use shared materials (copper, electrum, steel by tag) and no IE part, as M1 of spec 029 asks. IE's
LV coil is a stage 3 keystone (spec 028), so IE players reach their own way around the same time.

### Bypass

| Way | Effect | Answer |
|---|---|---|
| IE connectors fed with plain FE, no transformer | Gives Medium or High | Accepted: this is IE's own rule. The player still builds two connectors and a wire |
| An IE connector placed on a face as decoration while a remote mod sends energy into that face | Counts as that connector's tier | Accepted: it costs a connector and gives no extra output |
| Another face of the port with a plain cable | Low, refused: each face is judged alone | V4 |

## Testing

| Check | How |
|---|---|
| Each port with each tier: accepts its own, takes 0 from the others | GameTest, 9 cases |
| Plain FE block on a Low port works as before | Existing Assembler and Alloy Furnace GameTests stay green |
| IE MV and HV connectors give their tier | GameTest with IE, already in `gameTestPackMods` |
| The mod loads without IE | Data map entries are optional; server start without IE |
| Craft pauses on a wrong tier and resumes with its progress | GameTest |
| A new player reads the message and picks the right block | `ux-evaluator` on EN and FR screenshots |

Not verified yet: nothing here was run in game. IE facts come from the decompiled jar.

## Migration

Tunnel Kilns and Injectors already built hold a Low port. They come apart on load like other structures whose
layout changed (`layoutVersion()`), and drop their items. No machine of the private demo changes: its pinned
order has neither.

## Decisions needed

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | **Owner.** Voltage too high | A. The port refuses it and says so. B. The port accepts it | **A.** It gives the step-down transformer of IE a use and is what was asked ("higher or lower"). Tradeoff: an IE player can be stopped by a line that is too strong |
| D2 | **Owner.** When | A. After the private demo. B. Before | **A.** Only the Tunnel Kiln and the Accelerator change, and the demo has neither |
| D3 | Design | A, B or C above | **C** (agent) |
| D4 | Number of transformers | One block per tier, or a chain Low to Medium to High | **One block** (agent). Simpler to explain |
| D5 | Transformer loss | None, or a few percent | **None** (agent), as IE |
| D6 | Energy meter for the player | Now, or later | **Later** (agent). The port message says what to do |

## Work breakdown

| # | Task | Repo | Acceptance | Effort |
|---|---|---|---|---|
| 1 | Tier on ports, data map, per-face check, status and texts | Mods | GameTests above; EN and FR | M |
| 2 | Two transformers: block, buffer, loot, recipe | Mods | Limits held; front turns to the port | S |
| 3 | Models: three ports, two transformers | Assets | Owner picks on images; tier read at 8 blocks | M |
| 4 | Kiln and Injector move to their tier, `layoutVersion` | Mods | An old structure comes apart and drops everything | S |
| 5 | Ponder scene, guide page | Mods | Evaluator names the right block | S |
| 6 | `voltage` field in the machine list and the generator | docs | Lint: a Medium machine opens with its transformer | S |
