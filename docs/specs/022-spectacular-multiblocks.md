# 022 · Spectacular multiblocks: the Particle Accelerator and variable-size test machines

| | |
|---|---|
| **Status** | Draft: needs decisions |
| **Milestone** | M3 · Gameplay foundations (test machines); accelerator after the stage 7 content |
| **Repos** | Arffornia_Mods (framework, machines), Arffornia_Assets (models), docs |
| **Related** | Initiative [#30](https://github.com/Arffornia/docs/issues/30) · [002](002-machine-framework.md) (framework) · [003](003-machine-tier-plan.md) (machines) · [017](017-progression-model/spec.md) (stages) · Mods [#103](https://github.com/Arffornia/Arffornia_Mods/pull/103) (variable-size cuboids) |

## Summary

Machine production is paused until there is a plan. This spec is that plan for the
**spectacular pieces**: a few big machines on a few big stages, not a showpiece per
machine. It has three parts.

1. **The Particle Accelerator**, the endgame showpiece: a ring of **pylons the player
   crafts, places and links with the Wrench**, with **detectors** set around it like the
   experiments on the CERN ring. Ring length and equipment decide what it can make.
2. **The Alloy Furnace**, the first variable-size machine, now built: two or three Smelter
   kilns joined to a crucible by molten-metal channels.
3. **Three short test machines**, each exercising one other aspect of variable size, to
   try before any art is made.

Every test machine uses the shipped framework (`MultiblockShape`, Wrench formation, ports,
GameTests). Art comes after the mechanics are fun.

## Goals

- One showpiece per big stage band (stages 2, 5, 8 and 11), each bigger than the last.
- Size is a player choice with a visible payoff (speed, recipes, energy), never cosmetic.
- Every rule is checkable by the server in bounded time; no machine ticks per block.
- Test machines prove the framework before the 3D pipeline spends time on models.

## Non-goals

- Final balance numbers. They come from playtests.
- Final models. The Assets pipeline ([005](https://github.com/Arffornia/docs/pull/1)) makes
  them once Brian validates the mechanics.
- Spectacular versions of ordinary machines (Constructor, Assembler...). They stay fixed
  templates from spec 002.

## Reference: the pylon mod Brian likes

The pack's mod list (`Arffornia_Provisioning/config/server/modList.lock.json`) has one mod
whose core loop is "craft a pylon, place it, link and configure it with a wrench":
**LaserIO** (`laserio-1.9.11.jar`). You place **Laser Nodes**, link them with the **Laser
Wrench** (a visible red beam appears between them), then configure each node's faces
with cards. Other candidates are weaker matches: Ars Nouveau relays (linked with the
Dominion Wand, no visible beam), Immersive Engineering wire connectors (wires, configured
with the hammer) and Oritech's particle accelerator (fixed rings and motors, no per-pylon
configuration). This spec keeps LaserIO's loop and makes it much bigger (question 1).

Oritech's accelerator stays the in-pack quality bar (spec 002). Ours must not look like
it: Brian rejected copies of Oritech's look.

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
pylons), adds boosters, swaps guides for focus pylons, and builds more detector types.
At stage 11 the ring is several chunks wide and its four detectors run at once; a server
message announces the team's first discovery of a new particle.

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
| **Detector** | 5x5x5 template with a beam hole through the middle | Straddles one segment; turns collisions into one product family. | one per stage, 8 to 11 |
| **Beam Dump** | 3x3x3 template | Optional. A run that stops cleanly dumps the beam here and keeps half its energy for the next run. | stage 9 |

Pylons are single placed blocks with a block entity, not formed multiblocks: they are
cheap to move, which is the point of the LaserIO loop.

### Ring rules

| Rule | Value | Why |
|---|---|---|
| Ring | Closed loop Injector → pylons → Injector, each pylon linked once in and once out | a clear "complete / not complete" state |
| Segment length | 4 to 24 blocks between linked pylons | short enough for a cheap line-of-sight check, long enough for big rings |
| Line of sight | each segment must be clear of solid blocks, except detectors on it | the beam is visible and readable |
| Level | all pylon heads within ±2 blocks of the Injector's beam height | keeps the ring a ring, and the check cheap |
| Bend | angle between two segments at a pylon ≤ its Mk rating | small rings need better pylons |
| Size | at least 4 pylons and 48 blocks; at most 64 pylons and a bounding box of 8x8 chunks | upper bound for the server budget below |
| One ring per Injector | a pylon belongs to one ring | no shared state between machines |

**Beam energy.** Each lap adds energy from every booster; losses grow with each bend.
The ceiling is

`E_max = Σ boosters × booster_gain × min(1, L / L_ref) − Σ bends × bend_loss`

where `L` is the ring length. A longer ring raises the ceiling; tight bends cost energy.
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
| Break a pylon | The ring opens; a running beam aborts safely (see quench) |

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
  SpinUp --> Quench: power, cooling or ring lost
  Colliding --> Quench: power, cooling or ring lost
  Dump --> Ready
  Quench --> Ready: cool-down (30 s)
```

**Quench** is spectacular but harmless: the beam flares, sparks shower along the ring,
the pylons go dark and the run's progress is lost. No explosion, no block damage
(question 5).

### What it produces, by stage

Spec 017 has 11 stages. The accelerator spans stages 8 to 11; each stage adds one
detector and raises the energy needed.

| Stage | New detector | Products (examples) | Needs |
|---|---|---|---|
| 8 | **Spectrometer** | exotic dusts, ender lens, the first stage 8 Noyau part | ring ≥ 120 blocks, Mk1 guides, 2 boosters |
| 9 | **Calorimeter** | dense plasma cells (fluid), heat byproduct for generators | focus pylons, ≥ 200 blocks |
| 10 | **Quantum Trap** | quantum cores, the gate items of Stellaris rockets | Mk2 guides, coolers, ≥ 320 blocks |
| 11 | **Void Analyser** | void matter, the stage 11 Noyau capstone | Mk3 guides, all four detectors running, ≥ 480 blocks |

Products are Arffornia items in the Exotic family of spec 003. They gate other mods'
keystones only through recipes, as spec 017 requires.

```mermaid
flowchart LR
  S2["Stage 2<br/>Alloy Furnace<br/>2-3 kilns"] --> S5["Stage 5<br/>Tunnel Kiln<br/>length = speed"]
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
| Quench | beam flare, a spark shower that runs along the ring, pylons dark for the cool-down | client only |
| First discovery | server message and a toast for the team: "first quantum core" | server event |

Models: pylons and detectors are GeckoLib models from the Assets pipeline; Brian's
earlier M1 feedback applies (thicker base, booster plus main ring, lightning, spin-up then
collision, a modular multiblock of placed pylons and stations).

### Server performance budget

| Item | Budget | How |
|---|---|---|
| Ticking | only the Injector ticks; pylons and detectors never tick | the run state is a few numbers on the Injector |
| Ring validation | on link, unlink, break and chunk load; never per tick; ≤ 64 pylons × 24 blocks of ray checks ≈ 1,500 block reads, about 0.2 ms once | `RingValidator`, cached `RingState` |
| Per-tick cost while running | ≤ 0.02 ms per accelerator (energy maths, one recipe step) | no world reads in the run loop |
| Collisions | one event per detector per cycle (≥ 1 s), output into its port | capability cache per detector port |
| Chunks | the run pauses unless every chunk of the ring is loaded (cached check once per second) | as spec 002; the team force-loads with FTB Chunks, within rank limits (spec 009) |
| Network | one packet on state change (open, ready, spin-up, colliding, quench), with the start tick; the client animates the pulse from it | no per-tick sync |
| Client | one renderer on the Injector draws every segment (≤ 64 quads strips), culled by the ring bounding box; ≤ 200 particles per detector event | `getRenderBoundingBox` covers the ring |
| Proof | a spark profile of 5 stage 11 rings running on the preview server, attached to the PR | spec 002 rule |

The 8x8 chunk cap replaces spec 002's 2x2 cap (D9) for this machine only, as D9 already
allowed.

## Design: the Alloy Furnace (built)

Brian's idea: the tier 1 alloy branch is two or three S1 kilns (the beehive Smelter)
joined by molten-metal channels. It is the first machine on the variable-size framework.

![Alloy Furnace, middle layer](022-spectacular-multiblocks/alloy-furnace-top.light.svg#only-light)
![Alloy Furnace, middle layer](022-spectacular-multiblocks/alloy-furnace-top.dark.svg#only-dark)

| Element | Rule |
|---|---|
| Kiln | an unformed Smelter (its exact 3x3x3 template), any orientation, its controller facing a channel |
| Alloy Crucible | the trigger; the Wrench forms the furnace from it |
| Molten Channel | a brick trough; runs level from the crucible, any path, up to 16 blocks |
| Kiln count | 2 or 3 kilns touching the channel network; a third kiln makes it 1.5x faster for the same energy per craft |
| Ports | every kiln keeps its input, output and energy ports; they all reach the one furnace inventory (3 inputs, 2 outputs, 40,000 FE) |
| Refusals | no channel, too many channel blocks, channels reaching a second crucible, a kiln incomplete, fewer than 2 or more than 3 kilns: each has its own chat message |
| Breaking | any block restores every other block and drops the furnace's contents |
| Look | drawn as the blocks it was built from; channels fill with glowing lava while it works, lava sparks pop from them |

Implementation (Mods PR): a new shape type `arffornia:linked_units` (`LinkedUnitsShape`)
finds units of a fixed pattern linked to a hub; `Formation.units` records how many, and
`MachineBlockEntity.craftTicks` lets the machine scale its recipe time. Its definition is
generated from the Smelter's own pattern, so the two cannot drift apart. Recipes come
from the website datapack (machine `arffornia:alloy_furnace`); none ship in the mod.

Tests: GameTests build it at 2 and 3 kilns, check that it forms, counts its kilns, makes
an alloy fed through the kilns' ports, runs 1.5x faster with 3 kilns, refuses 1 kiln,
an incomplete kiln, no channel and a shared channel, and that breaking a channel or a
kiln brick restores everything.

## Design: three more test machines

Each one isolates a different aspect of variable size. None needs art beyond simple
textures.

| Machine (stage) | Shape | Variable aspect | What it proves |
|---|---|---|---|
| **Tunnel Kiln** (5) | a straight line of 3 to 24 identical 3x3 kiln segments between an entry and an exit block | **length = residence time**: items ride through on an internal conveyor; throughput grows with length | 1D repeat; a machine that crosses chunk borders and must pause when one end unloads; a moving-items renderer |
| **Settling Tank** (3) | `arffornia:cuboid`, hollow, 3x3x3 to 9x9x9 of tank casing, glass allowed in faces | **volume = capacity**: fluid stored scales with the interior; slag settles out over time | the cuboid shape with fluids (first fluid port), capacity from size, glass faces as a frame option |
| **Heliostat Field** (6) | a tower controller and 4 to 48 mirror blocks placed freely within 16 blocks, each with sky access and a clear line to the tower | **count and placement**: heat = sum of mirrors with sky, minus shading | non-contiguous parts that are not formed into parts; periodic cheap revalidation (one mirror per second); the same line-of-sight checks the accelerator needs |

The Heliostat Field is the dress rehearsal for pylons: free placement, line of sight,
revalidation budget. Build it before the accelerator.

## Testing

| Test | Kind |
|---|---|
| Alloy Furnace: forms at 2 and 3 kilns, processes, faster with 3, refusals, disassembly | GameTest (shipped) |
| Ring validator: closed loop, segment length, sight, bend per Mk, level, 64-pylon cap | GameTest per rule, on a flat test platform |
| Ring with one chunk unloaded pauses and resumes without loss | GameTest (chunk unload helper from spec 002 #14) |
| Run state machine: spin-up time, collision per cycle, quench keeps inputs, dump keeps half energy | GameTest |
| Validation cost: 64 pylons × 24 blocks under 1 ms | GameTest with a timer, fails above budget |
| Pylon screen payloads: owner, distance, role allowed at the stage | GameTest, `ServerPayloadChecks` |
| FX: beam, pulse, collision | screenshot on the client harness, then Brian in game |

## Migration

None. Every block here is new. The Smelter keeps its template; the Alloy Furnace reuses
its blocks unformed.

## Decisions needed

| # | Question | Recommendation |
|---|---|---|
| D1 | Pylon reference mod | LaserIO (question 1) |
| D2 | Role of the third kiln | speed (question 2) |
| D3 | Largest ring | 8x8 chunks (question 3) |
| D4 | Detectors per ring | 4 slots, one per type (question 4) |
| D5 | Quench | harmless (question 5) |
| D6 | Accelerators per team | one (question 6) |
| D7 | Next test machine | Heliostat Field (question 7) |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Alloy Furnace on `linked_units` | Mods | Done in this PR: forms at 2-3 kilns, processes, GameTests | M |
| 2 | Heliostat Field test machine | Mods | Free-placed mirrors, sky and sight checks, revalidation budget GameTest | M |
| 3 | Settling Tank on `cuboid` with a fluid port | Mods | Capacity from interior volume, fluid port, GameTests | M |
| 4 | Tunnel Kiln test machine | Mods | Line of 3-24 segments, residence time, chunk-border pause GameTest | L |
| 5 | Pylon blocks, links and the Wrench link mode | Mods | Link/unlink/re-route, guide beam, invalid-link reasons, payload checks | L |
| 6 | `RingValidator` and the Injector | Mods | Every ring rule as a GameTest, cost budget test | L |
| 7 | Run state machine, detectors, recipes with energy/focus/detector | Mods | Spin-up, collision, quench, dump GameTests; JEI shows the needs | L |
| 8 | Accelerator FX | Mods | Beam, pulse, collision, event display, quench; spark profile of 5 rings | L |
| 9 | Pylon and detector models | Assets | GeckoLib models via the pipeline, Brian's review round | L |

## Questions pour Brian

1. **Quel mod de pylônes aimes-tu ?**
   Contexte : dans la liste du pack, le mod où l'on pose des pylônes et qu'on relie avec
   une clé est LaserIO (Laser Node + Laser Wrench, un rayon rouge visible entre deux
   nœuds). Les autres candidats collent moins : relais d'Ars Nouveau, connecteurs de fils
   d'Immersive Engineering, accélérateur d'Oritech.
   Exemple : avec LaserIO, tu cliques un nœud puis un autre avec la clé et le rayon
   apparaît ; on garde ce geste pour relier les pylônes de l'anneau.
   Recommandation : LaserIO comme référence. Dis-moi si tu pensais à un autre mod.

2. **Le troisième four de l'Alloy Furnace : plus vite, ou de nouveaux alliages ?**
   Contexte : la machine de test est faite (2 ou 3 fours Smelter reliés par des rigoles).
   Aujourd'hui un troisième four la rend 1,5 fois plus rapide.
   Exemple : avec 2 fours, bronze en 10 s ; avec 3 fours, bronze en 6,7 s. L'autre option :
   3 fours débloquent les alliages à trois métaux (par exemple un alliage cuivre, étain,
   or).
   Recommandation : la vitesse. C'est l'esprit Satisfactory (plus grand = plus de débit),
   et les alliages à trois métaux peuvent arriver avec une machine plus tardive.

3. **Quelle taille maximale pour l'anneau de l'accélérateur ?**
   Contexte : un grand anneau monte plus haut en énergie, mais tous ses chunks doivent
   rester chargés, donc il coûte des chunks FTB et du serveur.
   Exemple : 8x8 chunks, c'est un anneau d'environ 128 blocs de large, 64 pylônes au plus.
   4x4 chunks donnerait un anneau de 64 blocs de large.
   Recommandation : 8x8 chunks. C'est grandiose et reste dans le budget serveur (un seul
   bloc qui tourne, des vérifications seulement quand on modifie l'anneau).

4. **Combien de détecteurs autour d'un anneau ?**
   Contexte : au CERN, l'anneau a plusieurs expériences (ATLAS, CMS, ALICE, LHCb...).
   Chez nous, un détecteur = une famille de produits.
   Exemple : 4 emplacements, un par type (Spectromètre, Calorimètre, Piège quantique,
   Analyseur du vide), tous actifs en même temps au palier 11. Ou bien jusqu'à 10
   détecteurs, avec des doublons pour produire plus.
   Recommandation : 4, un par type. Le débit vient de plusieurs anneaux ou d'un anneau
   plus grand, pas de doublons.

5. **Que se passe-t-il quand le faisceau est perdu (coupure de courant, pylône cassé) ?**
   Contexte : c'est le moment le plus spectaculaire possible, mais une explosion sur un
   serveur multijoueur peut détruire des bases.
   Exemple : version douce : éclair, gerbe d'étincelles le long de l'anneau, pylônes
   éteints 30 s, progression du cycle perdue. Version dure : explosion au pylône fautif.
   Recommandation : la version douce, sans dégâts aux blocs.

6. **Un seul accélérateur par équipe ?**
   Contexte : c'est la pièce maîtresse ; plusieurs anneaux multiplient la charge serveur
   et les chunks chargés.
   Exemple : une équipe de 4 joueurs construit un anneau et l'agrandit au fil des paliers,
   au lieu de poser trois petits anneaux.
   Recommandation : un par équipe. On pourra lever la limite après les tests de charge.

7. **Quelle machine de test ensuite ?**
   Contexte : chaque machine de test essaie une autre idée de taille variable avant de
   dépenser du temps en modèles 3D.
   Exemple : le Champ d'héliostats (miroirs posés librement autour d'une tour) teste
   exactement les vérifications dont les pylônes auront besoin (ligne de vue, budget).
   Recommandation : le Champ d'héliostats, puis la Cuve de décantation, puis le Four
   tunnel.
