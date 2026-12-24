# 034 · Voltage tiers and transformers

| | |
|---|---|
| **Status** | Accepted direction. The owner decided D1 on 2026-12-24: too high a voltage breaks the cable or the connector, never the machine. The other decisions are "agent, under the owner's delegation of 2026-12-21, reversible". No code before the private beta |
| **Milestone** | M3 · Gameplay foundations, after the private beta (D2) |
| **Repos** | Arffornia_Mods (port, transformer, breaking rule, data map, texts), Arffornia_Assets (models), docs (machine list, generator data) |
| **Related** | [002](002-machine-framework.md) (ports) · [022](022-spectacular-multiblocks.md) (Tunnel Kiln, Particle Accelerator) · [028](028-first-arffornia-materials.md) (drives) · [029](029-cross-mod-alternatives.md) X2, M1, M2 · [035](035-gas-port.md) · decision log 2026-12-09 "Power and locks principle" |

## Summary

The owner asked on 2026-12-24 to align with Immersive Engineering (IE): machines that need a higher or lower
voltage, transformers, and so on.

1. Three tiers with IE's names: **Low**, **Medium**, **High**.
2. **Any plain FE cable is Low.** The first machines stay as they are.
3. A Medium or High machine has a Medium or High energy port. Place an Arffornia **Transformer** against that
   port and connect any cable to the transformer.
4. An IE medium or high voltage connector against the port also works. IE is never required.
5. **Too low**: the machine waits and says what to place.
6. **Too high**: a 10 second warning, then the cable or the connector at the contact breaks. **The machine never
   breaks**, and one fault costs one part at most.

![Normal: a plain cable feeds a Medium Transformer, which feeds the Medium port of a Tunnel Kiln. Two rings touch two rings and the machine runs.](034-voltage-tiers/normal.svg)

![Too high: a Medium Transformer touches the Low port of an Assembler. After a 10 second warning the transformer falls to the ground as an item. The Assembler is intact.](034-voltage-tiers/too-high.svg)

## What Immersive Engineering does

Read in the source at the tag of the pack's version,
[12.4.2-194](https://github.com/BluSunrize/ImmersiveEngineering/tree/12.4.2-194), and in its in-game manual. Values are the defaults of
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
| What burns? | A **wire**, when it carries more energy in one tick than its limit. Never a connector, a relay, a transformer or a machine | `EnergyTransferHandler.burnOverloaded`, `IEnergyWire.shouldBurn` |
| When? | In the same tick, with no warning. Flame particles run along the wire. The code plays no sound and sends no message | `IEnergyWire.burn` |
| What drops? | Nothing. The coil is lost. Cutting the wire or breaking a connector does give the coil back | `burn` calls `removeConnection`, not `removeAndDropConnection`; `ConnectorBlockEntityHelper.remove` |
| How does a player get there? | By joining many connectors on one wire with relays. A copper wire takes 2,048 FE/t and an LV connector passes 256: eight are fine, the ninth can burn it | `IEServerConfig`, manual page "Basic Wiring" |
| Does a source need a voltage? | No. Any FE source can feed an HV connector directly | `ConnectorEnergyStorage.receiveEnergy` |
| What does a machine receive? | A plain `IEnergyStorage.receiveEnergy(amount, simulate)` call, with no voltage | `EnergyConnectorBlockEntity.tickServer` |

So in IE a voltage is a **family of wires with a throughput**. The FE interface gives a machine no way to check it.

### IE and the owner's rule

The owner remembers that too high a voltage breaks the smaller cable or the connector, not the machine. The
spirit is right. Three details differ:

| Owner's memory | IE 12.4.2 | Here |
|---|---|---|
| Too high a **voltage** breaks it | Too much **energy** does. A wire of the wrong voltage cannot be attached at all, and a transformer limits itself to the weaker of its two wires | Voltage, as the owner asks. Our ports check it, IE's do not |
| The cable **or the connector** breaks | Only the wire. The connector stays on the wall | Wire or cable first. A transformer has no wire of its own, so it comes off |
| The loss is light | One coil, lost for good | One coil or one cable, lost. A transformer drops whole |

IE's own rule for overloaded wires stays as it is. We do not touch it.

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
| V5 | Wrong tier: `receiveEnergy` returns 0, during the warning too. No machine runs on a wrong voltage. `canReceive` stays true, so cables keep their connection |
| V6 | Fire and rotation have no voltage |
| V7 | Too low is refused. Nothing breaks |
| V8 | Too high breaks one part at the contact, under the conditions of [Too high](#too-high-what-breaks). If one is missing, the energy is refused as in V7 |

### Transformer

| | Medium Transformer | High Transformer |
|---|---|---|
| Takes, on every side but the front | any tier, never breaks anything | any tier, never breaks anything |
| Gives, on the front | Medium | High |
| Limit, FE/t | 1,024 | 4,096 |
| Loss | none | none |

- One block, full size. The front turns towards the port it is placed against.
- One transformer is always enough: there is no chain to build. IE's HV transformer also joins LV to HV.
- It gives its own tier whatever it takes, so a Medium Transformer also turns High into Medium. There is no block
  that gives Low: plain cables are already Low, and an IE player uses IE's own transformer.
- It holds one second of its limit and has no screen.
- The front pushes only into the block it touches. That block must be a port of the same tier. **A cable between
  the transformer and the machine is a mistake**, the most likely one, and the rule below covers it.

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

### Too low

The port takes nothing. The craft pauses and keeps its progress. The right tier with not enough energy stays
`NO_ENERGY`, as today. A machine shows a voltage message only when no port brings the right tier.

### Too high: what breaks

A **contact** is one face where a block gives a higher tier than the block it touches can take.

| Contact | What breaks | On the ground | Lost |
|---|---|---|---|
| IE medium or high connector on a lower port | Its wire, burnt by IE's own `IEnergyWire.burn`. The connector stays | nothing | one coil, as in IE |
| Our transformer on a lower port | The transformer comes off | the transformer | its small buffer |
| Our transformer on a plain energy cable | That one cable block. The transformer stays | what is inside the cable, such as Pipez upgrades | one cable |
| Our transformer on anything else: machine, battery, cable bundle, block of an unknown mod | **Nothing.** The energy is refused and the transformer says so | nothing | nothing |

The order is always: wire, then cable, then transformer. Never the port, never the machine, no fire, no
explosion, no damage to players by our rule.

"Plain energy cable" is the block tag `arffornia:burns_on_overvoltage`, a short list of cables that carry only
energy. A block that is not on it can never break, so a mod added later is safe by default.

### Conditions and timing

| Step | Time | What the server does |
|---|---|---|
| Contact made | 0 | Marks the contact as wrong, even with no energy in it |
| Energy offered while C1 to C5 are true | countdown starts | Refuses the energy. 200 ticks (10 s), long enough to read one sentence and break a block |
| Contact removed, no energy for 1 s, or a condition no longer true | any | Countdown back to zero, nothing lost |
| End of the countdown | 10 s | Breaks the part |

The countdown runs only while **all** of these are true, so a player who arrives late still gets the full 10
seconds. Otherwise the port keeps refusing.

| # | Condition | Protects against |
|---|---|---|
| C1 | A player who is not a spectator is within 32 blocks | A loss nobody sees, at night or offline |
| C2 | That same player may edit **every** block concerned: the port, the part, and both ends of an IE wire. The check is the mod's existing `WrenchClaims.mayEdit` | A neighbour's network (below) |
| C3 | Every one of these blocks is in a loaded chunk | Loading chunks: IE loads the chunk of the far end when it removes a wire (`IICProxy.removeCable`) |
| C4 | No other contact of the same machine is counting down | Several losses at once |
| C5 | The server option `overvoltageBreaks` is on (default) | A way to stop the rule without an update |

### Warnings

| Moment | Colour | Sound | Text (EN / FR) |
|---|---|---|---|
| Transformer in hand | none | none | Tooltip: "Place the front against a Medium port. A cable or a Low port there will break." / "Pose l'avant contre un port moyen. Un câble ou un port bas à cet endroit casse." |
| Wrong contact, no energy yet | Rings of the contact turn plain amber | One dull click | Jade and port tooltip: "Voltage too high: gives Medium, this port takes Low." / "Tension trop haute : arrive en moyen, ce port prend du bas." |
| Countdown | Rings blink red and dark, faster near the end. A little grey smoke | Crackle that rises | Above the hotbar: "Voltage too high. Remove the transformer: 8 s" / "Tension trop haute. Retire le transformateur : 8 s" |
| Broken: transformer | Smoke puff | Short pop | Chat: "The transformer came off: voltage too high. Use a plain cable on this port." / "Le transformateur s'est décroché : tension trop haute. Mets un câble ordinaire sur ce port." |
| Broken: cable | Smoke puff | Short pop | Chat: "A cable burnt. Place the transformer directly against the machine's port." / "Un câble a brûlé. Pose le transformateur directement contre le port de la machine." |
| Broken: IE wire | IE's flames along the wire | Short pop | Chat: "The wire burnt: voltage too high. Add an Immersive Engineering transformer before this port." / "Le fil a brûlé : tension trop haute. Ajoute un transformateur Immersive Engineering avant ce port." |
| Too low | Rings stay as they are | none | "Voltage too low: this port needs Medium. Place a Medium Transformer against it." / "Tension trop basse : ce port demande du moyen. Pose un transformateur moyen contre lui." |
| Refused, nothing breaks | Amber | none | "The transformer gives nothing here. Turn its front to a Medium port." / "Le transformateur ne donne rien ici. Tourne son avant vers un port moyen." |

- The countdown text goes to every player who makes C1 and C2 true, so nothing breaks without someone having
  been told. It names the block to remove, and
  the cable and wire cases have their own sentence.
- The blink and the seconds carry the meaning without colour. Sounds have subtitles. Flat colours, no glow.
- The machine screen shows the same sentence as its status.

### No chain of failures

| Risk | Why it cannot happen |
|---|---|
| The next cable burns after the first | The front of the transformer pushes only into the block it touches. Once that block is gone, it touches air |
| A burnt IE wire overloads the others | An IE connector that is not a relay takes one wire only. It is the end of a branch, so no energy is rerouted through another wire |
| A machine with many wrong contacts loses many parts | C4: one countdown at a time, so at most one part every 10 s, with a player beside it |
| A block placer puts the part back again and again | Each round costs the 10 s and needs a player near. Nothing is duplicated: a part drops once or is lost |

### A neighbour's network

The rule is: **the voltage may break only what the player standing there could break by hand** (C2).

| Case | Result |
|---|---|
| A neighbour turns a transformer towards my cable, across the claim border | My cable stays. I may not edit the transformer, the neighbour may not edit my cable |
| A neighbour brings a high wire to my Low port | My port refuses and never breaks. Their wire burns only if one player may edit both ends and the port |
| Allied team, both may edit | Works as at home |
| Unclaimed land | Breaks. Anyone could already break these blocks by hand |

### Chunk loading

- The countdown is not saved. After a restart or a chunk load it starts again from zero, so nothing breaks on load.
- A port never loads a chunk to read its neighbour. An unloaded neighbour gives nothing.
- A base kept loaded while its team is away loses nothing (C1). The machine waits.
- An existing world is safe on the day this ships: Low ports with plain cables do not change. The two machines
  that change tier come apart first, see [Migration](#migration).

### Mods that carry power in our pack

Checked on 2026-12-24 in the mod lists of Arffornia_Provisioning (`main`) and in the jars. All are Low (V2).

| Mod | Block | In the breaking tag? |
|---|---|---|
| Mekanism (**full and demo pack**) | four universal cables, `mekanism:*_universal_cable` | Yes |
| Pipez | `pipez:energy_pipe` | Yes. Its upgrades drop (`PipeBlock.onRemove`) |
| Pipez | `pipez:universal_pipe` | No: it also carries items, fluids and gas |
| Powah | seven `powah:energy_cable_*` | Yes |
| Oritech | `oritech:energy_pipe`, `framed_energy_pipe` and their `_connection` forms | Yes |
| Oritech | `superconductor` and its forms | No: too costly for a light loss |
| Oritech | `energy_pipe_duct_block` | No: it is also a wall block |
| XyCraft Machines | `xycraft_machines:pipe_energy` | Yes |
| Create Crafts & Additions | `connector`, `large_connector`, `small_light_connector` with their wires | No: a connector holds several wires. Its wires never burn in its own code |
| AE2 with Applied Flux (AE2 is in the demo pack) | `ae2:cable_bus` | No: a bundle with the network in it |
| Ender IO, Integrated Tunnels | `enderio:conduit`, `integrateddynamics:cable` | No: bundles |
| XNet, LaserIO | connectors and nodes | No: they hold settings and other channels |
| Immersive Engineering | `connector_mv`, `connector_hv` | Not in the tag: declared Medium and High in the data map. `connector_lv` is Low |
| Modern Dynamics | `lv_cable` to `superconductor_cable` | No. Despite the names, their recipes need Modern Industrialization, which we do not ship |

So a demo player would meet the rule only with Mekanism's cables and our own transformer.

### How the port shows its tier

- **One, two or three ceramic rings** around the socket. The count reads without colour.
- Metal of the socket: copper, electrum, steel, as IE's wires.
- The transformer front has the same rings. The player matches two rings with two rings.
- Input stays blue (owner, 2026-12-22). No lightning on the sides, no arrows, no glow (owner, 2026-12-24).
- While a contact is wrong the rings change as in [Warnings](#warnings). The formed Smelter and Assembler are drawn
  as one model, so the warning is a small layer over the port face, not a new port texture.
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
| Leaving a wrong contact in place to run the machine for 10 s | Gives nothing: the energy is refused from the first tick | V5 |

## Testing

GameTests to write. "Watched" means a mock player who may edit stands within 32 blocks.

| # | GameTest | Step |
|---|---|---|
| T1 | Each port with each tier: takes its own, takes 0 from the others (9 cases) | 1 |
| T2 | A plain FE block on a Low port works as before. The Assembler and Alloy Furnace tests stay green | 1 |
| T3 | IE medium and high connectors give their tier. IE is already in `gameTestPackMods` | 1 |
| T4 | A craft pauses on a wrong tier and resumes with its progress | 1 |
| T5 | A transformer passes at most its limit, and its front only | 2 |
| T6 | A contact without energy warns and never breaks. Removing the part at 9 s loses nothing and resets the countdown | 3 |
| T7 | Watched transformer on a Low port: after 200 ticks one transformer item, the port, machine and its contents unchanged | 4 |
| T8 | Watched transformer on a line of five Mekanism cables: exactly one is gone, no cable item, transformer in place | 4 |
| T9 | Transformer on a chest, a machine, a battery and an `ae2:cable_bus`: nothing breaks | 4 |
| T10 | Nobody within 32 blocks, or a spectator only: nothing breaks after 400 ticks | 4 |
| T10b | A player who arrives after 9 s with nobody there gets the full 200 ticks | 4 |
| T11 | The part or the port is in a claim the player may not edit: nothing breaks, both ways round | 4 |
| T12 | Two wrong contacts on one machine: one part gone after 200 ticks, not two | 4 |
| T13 | Save and load at 9 s: the countdown starts again from zero | 4 |
| T14 | `overvoltageBreaks` off: refused, nothing breaks | 4 |
| T15 | Watched IE high connector on a Low port: the wire is gone, no coil on the ground, both connectors in place, a second wire of the same network intact | 5 |
| T16 | IE wire whose far end is not loaded, or not editable: it stays, and no chunk is loaded | 5 |

Pipez, Powah, Oritech's pipes and XyCraft: a unit test checks that each id of the tag exists in the pack's jars.
Only Mekanism's cable is tested in a world.

Other checks: the server starts without IE and without Mekanism (tag and data map entries are optional). `ux-evaluator`
on EN and FR screenshots says which block to remove, during the countdown and after the break.

Not verified yet: nothing here was run in game. IE facts come from its source; the other mods' from their jars.

## Migration

Tunnel Kilns and Injectors already built hold a Low port. They come apart on load like other structures whose
layout changed (`layoutVersion()`), and drop their items. No machine of the private demo changes: its pinned
order has neither. They come apart into items, so no wrong contact is created on load.

## Decisions needed

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | Voltage too high | A. Refuse and explain. B. Accept. C. Break the cable or the connector, never the machine | **C, decided by the owner on 2026-12-24.** Replaces the advice A of the first draft |
| D2 | When | A. After the private beta. B. Before | **A.** Only the Tunnel Kiln and the Accelerator change, and the demo has neither |
| D3 | Design | A, B or C above | **C** (agent) |
| D4 | Number of transformers | One block per tier, or a chain Low to Medium to High | **One block** (agent). Simpler to explain |
| D5 | Transformer loss | None, or a few percent | **None** (agent), as IE |
| D6 | Energy meter for the player | Now, or later | **Later** (agent). The port message says what to do |
| D7 | Warning before the break | None, as IE, or 10 s | **10 s** (agent). A newcomer has time to read and act |
| D8 | A burnt cable | Lost, or dropped | **Lost** (agent), as IE's coil. One block, and costly cables are not in the tag |
| D9 | Nobody near, or another team's blocks | Break, or refuse | **Refuse** (agent). No loss that the owner of the part did not see |

## Work breakdown

Each step is one pull request that leaves the game playable. Steps 1 to 5 are in order. **None starts before the
private beta.**

| # | Task | Repo | Acceptance | Effort |
|---|---|---|---|---|
| 1 | Tier on ports, data map, per-face check, status and texts. Every wrong voltage is only refused | Mods | T1 to T4; EN and FR | M |
| 2 | Two transformers: block, buffer, loot, recipe | Mods | T5; front turns to the port | S |
| 3 | Warning: contact state, countdown, rings, sound, texts | Mods | T6; evaluator names the block to remove | S |
| 4 | Break a transformer or a cable: tag, conditions C1 to C5 | Mods | T7 to T14 | S |
| 5 | Burn an IE wire: `compat/immersiveengineering/`, compile-only dependency | Mods | T15, T16; server starts without IE | S |
| 6 | Models: three ports, two transformers, warning layer | Assets | Owner picks on images; tier read at 8 blocks | M |
| 7 | Kiln and Injector move to their tier, `layoutVersion` | Mods | An old structure comes apart and drops everything | S |
| 8 | Ponder scene and guide page: right contact, wrong contact, cable in between | Mods | Evaluator names the right block | S |
| 9 | `voltage` field in the machine list and the generator | docs | Lint: a Medium machine opens with its transformer | S |

Step 7 comes after 6, so that no player meets a Medium port without its model.
