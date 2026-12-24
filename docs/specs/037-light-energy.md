# 037 · Light energy: beams, mirrors, colours and a lithography endgame

| | |
|---|---|
| **Status** | Proposed. The owner fixed the rules marked "owner" on 2026-12-24, picked the mirror and the tower the same day, and gave full autonomy on the rest. The detector's look is open. Other choices are "agent, under the owner's delegation of 2026-12-21, reversible" |
| **Milestone** | Everything here comes after the private beta. It must not delay it |
| **Repos** | Arffornia_Mods (light network, blocks, recipes, tests), Arffornia_Assets (models), docs (machine list, generator data) |
| **Related** | [002](002-machine-framework.md) (machines, ports) · [017](017-progression-model/spec.md) (stages) · [022](022-spectacular-multiblocks.md) (Heliostat Field, Particle Accelerator; amended here) · [029](029-cross-mod-alternatives.md) (alternative recipes) · 031 machine catalogue ([docs#184](https://github.com/Arffornia/docs/pull/184)) · 032 performance budgets ([docs#196](https://github.com/Arffornia/docs/pull/196)) · [034](034-voltage-tiers.md) (voltage) |

## Summary

Sunlight is an energy the player can see, aim and split. A mirror catches the sun and sends a beam. Other
mirrors turn it. A machine that receives the beam works.

- Early: one beam heats the Smelter instead of coal.
- Middle: a field of mirrors feeds a boiler on top of a tower the player builds. It gives steam or one strong beam. A prism splits it into
  three colours, and each colour has its own job.
- End: light prints chips in a lithography hall, and the particle accelerator makes the plates it prints from.

Light is optional. Every item needed to progress has a route without it.

## Rules fixed by the owner (2026-12-24)

| # | Rule |
|---|---|
| L1 | A beam never breaks a block. At most it hurts a player who stands in it |
| L2 | A mirror turns by fixed steps on a click, and the angle is shown |
| L3 | A small loss per mirror, none per block of distance |
| L4 | Two conversions: a solar field into a light circuit, and a boiler, then steam, then power. Fibres exist |
| L5 | A few machines take light as an extra input. It is a real alternative and never forced |
| L6 | The endgame has lithography like ASML's machines: chips, then quantum |
| L7 | The accelerator's detectors get a new look and a real use |
| L8 | The player builds the tower, at the height they want. The machine is only the boiler set on top |

L1 also applies to the accelerator. It supersedes the 2026-11-29 decision "a misaligned beam breaks the first
nearby block" and D5 and D9 of spec 022.

## Goals and non-goals

**Goals:** a puzzle in the world and not in a menu; a visible reason when it fails; a small, bounded server cost;
one story from the first mirror to the last chip.

**Non-goals:** the best power source of the pack; light as a weapon; a light requirement on a milestone or a
Noyau module; realistic wave optics.

## Research

### What other mods did

Loader and versions were read on Modrinth and CurseForge on 2026-12-24. "In pack" means our server lockfile.

| Mod | What it does with light | In pack | Lesson |
|---|---|---|---|
| [Justify Lasers](https://www.curseforge.com/minecraft/mc-mods/justify-lasers) (NeoForge 1.21.1, beta) | Solar Concentrators turn sunlight into beams. Mirrors, splitters, colour crystals. Beams can break blocks through modules | No | **The closest to our idea** |
| [Spectrum: Optical](https://modrinth.com/mod/spectrum-optical) (Fabric 1.21.1) | Mirrors in 45° steps on right-click, lenses that merge, colours with effects: red heats, green grows. A strong white beam breaks blocks | No, wrong loader | A click that turns by steps works as a control. Colour with a job is easy to remember |
| [Create Optical](https://modrinth.com/mod/create-optical) (NeoForge) | Beams carry Create rotation. Mirrors, splitter, condenser, a recipe type based on the beam | No | A beam can be a recipe condition |
| [Refraction](https://www.curseforge.com/minecraft/mc-mods/refraction) (1.12.2, last file 2019) | Magnifiers gather sunlight. Half mirrors and prisms make colours with effects | No | The colour puzzle is an old, loved idea with no current version we found |
| [Astral Sorcery](https://github.com/HellFirePvP/AstralSorcery) | Starlight sent through linked lenses. Its transmission node carries a loss factor per node ([code](https://github.com/HellFirePvP/AstralSorcery/blob/HEAD/src/main/java/hellfirepvp/astralsorcery/common/tile/network/SimpleSingleTransmissionNode.java)) | No | Loss per piece, as in L3 |
| Mekanism lasers | Power sent as a beam. It breaks blocks, burns mobs and starts fusion | Yes | See the complaints below |

**What annoys players**, from Mekanism's tracker:

| Complaint | Our answer |
|---|---|
| Lasers dug into other players' houses, and claim plugins could not stop it ([#4981](https://github.com/mekanism/Mekanism/issues/4981)) | L1, and a beam stops at another team's claim |
| Hard to point up or down reliably ([#4942](https://github.com/mekanism/Mekanism/issues/4942)) | Fixed steps, angle shown, a preview line |
| Death by laser, with a request for armour against it ([#2885](https://github.com/mekanism/Mekanism/issues/2885)) | A beam never takes the last half heart |
| A slab placed in front of a laser crashed the server ([#6562](https://github.com/mekanism/Mekanism/issues/6562)) | A GameTest changes blocks inside a live beam |

**What makes it fun** is our reading of these mods, not a survey: the result shows at once, the fault is where the
beam stops, and a better layout is worth something.

### Is the idea new?

**The parts are not.** Sun into beams, mirrors, splitters and coloured effects all exist. In the mods listed above we
did not find these three together:

1. Light as a process input across a line of production machines, each with a route that does not need it.
2. Colours that share one beam between machines, so a better layout wastes less.
3. One technology from a hand-turned mirror to chip lithography, tied to an accelerator.

We should say "Arffornia's own take", never "the first light mod".

### Real optics worth borrowing

| Real thing | Fact | In the game |
|---|---|---|
| Heliostats | A clean heliostat mirror reflects about 92 to 97 % ([Sandia](https://www.osti.gov/servlets/purl/2004691)) | 5 % loss per mirror |
| Solar towers | Steam near 500 °C. Ivanpah has 173,500 mirrors for three towers, and storage runs some plants for hours after sunset ([source](https://en.wikipedia.org/wiki/Solar_power_tower)) | Tower, boiler. Heat storage comes later |
| Standby rule | Ivanpah stopped burning birds when at most four mirrors aimed at one idle point (same source) | A weak beam does not hurt |
| Fresnel lens | Rings of prisms, thinner and lighter than a full lens. Used in lighthouses and solar concentrators ([source](https://en.wikipedia.org/wiki/Fresnel_lens)) | Gathering Lens, tower head |
| Spectrum splitting | Dichroic mirrors send visible light to a solar cell and infrared to heat: 16.9 % against 15.9 % in one test ([paper](https://orca.cardiff.ac.uk/id/eprint/145551/1/PV-TE%20System%20GM.pdf)) | The prism: each machine takes the part it can use |
| Fibres | A roof collector feeding large fibres delivers about half of the sunlight ([source](https://en.wikipedia.org/wiki/Daylighting_(architecture))) | Fibre: easy routing, low limit |
| EUV lithography | 13.5 nm light from tin droplets hit by a laser up to 50,000 times a second. Mirrors only, in vacuum, because everything absorbs it ([ASML](https://www.asml.com/en/products/euv-lithography-systems)). Even in theory a molybdenum and silicon mirror reflects at most 74 % ([patent](https://patents.google.com/patent/US6449086)) | The lithography hall: 30 % loss per mirror |
| Detectors | Layers around the collision: tracks, energy, magnets, muons. ATLAS has eight large coils ([source](https://en.wikipedia.org/wiki/ATLAS_experiment)) | One detector that grows a layer per stage |
| Emulsion plates | Photographic plates record particle tracks. The charged pion was found that way in 1947 ([source](https://en.wikipedia.org/wiki/Nuclear_emulsion)) | The detector exposes plates that the hall prints from |

## The system

### Units and numbers

The unit is the **lumen (lm)**, a game number. **One Sun Mirror at noon in clear weather gives 100 lm.**

| Quantity | Value | Why |
|---|---|---|
| Loss per optical part | 5 % | One sun is still 81 lm after four relays, enough for an 80 lm machine. A fifth relay is one too many |
| Loss per block | 0 | L3 |
| Longest segment | 48 blocks | Three chunks. Bounds the trace |
| Longest chain | 16 parts | Stops loops |
| Beam limit by mirror glass | 400, then 1,600, then 6,400 lm | Silver, optical glass, multilayer. The surplus is lost and shown, nothing breaks |
| Clear weather, rain, thunder | 100 %, 40 %, 10 % | Same factors as the shipped Heliostat Field |

**Sun curve.** The shipped field uses `cos(sun angle)`: 80 % or more lasts only 6,351 ticks of a 24,000 tick day.
Real heliostats follow the sun, so light uses `min(1, cos / 0.5)`: 80 % or more lasts 10,541 ticks, about 8 min 47 s
of a 20 min day. Both were computed from the vanilla sun angle formula.

### Aiming

A click turns **the outgoing beam** by 15°, sideways or up and down. The mirror plate places itself halfway between
the incoming and outgoing beams, as a heliostat does. If the plate itself turned by 15°, the beam would turn by 30°
and could never leave at 45°.

- 24 directions sideways, and slopes by 15° up to vertical.
- A beam that enters a part's block is taken from the centre of that block, so errors never add up.
- **Click** the edge of the plate you want to push: left, right, top or bottom. The edge lights up in the outline first.
- A plate beside the mirror shows "Side 45° · Up 15° · 95 lm".
- With a mirror or the Wrench in hand, a thin dashed line shows where the beam would go, also at night.
- **One mirror, one beam.** A second beam on the same mirror is refused. Joining beams is the lens's job.

Is 15° enough? Share of the blocks within 24 blocks, on flat ground, that one mirror can hit (computed on a grid):

| Step | Directly, 24 blocks | Directly, 8 blocks | With one relay |
|---|---|---|---|
| 45° | 9 % | 27 % | 100 % |
| **15°** | **33 %** | **80 %** | **100 %** |
| 5° | 83 % | 100 % | 100 % |

At 15° most far targets need one relay. That is the puzzle, and it always has an answer on open ground.

### Colours

White light is a third red, a third green and a third blue. A beam holds three numbers.

| Machine kind | What it uses |
|---|---|
| Heat (Smelter, boiler) | **All colours.** Any light becomes heat |
| Growth (Reaction Vat) | Green only |
| Engraving (Engraving Bench) | Blue only |

White light works everywhere, but a green machine wastes two thirds of it. A prism gives each machine its part and
sends the rest to heat. Real leaves reflect green; we keep green for growth because players read it that way.

### Blocks: one role each

| Block (EN / FR) | Role | Opens at stage |
|---|---|---|
| Sun Mirror / Miroir solaire | Catches the sun, sends one beam. Aimed by hand, or linked to a tower with the Wrench | 3 |
| Relay Mirror / Miroir relais | Turns a beam | 3 |
| Solar Firebox / Foyer solaire | A Firebox with a lens. Uses light first, then its coal | 3 |
| Shutter / Volet | Lets a beam through or not, by redstone | 3 |
| Gathering Lens / Lentille de réunion | Joins up to 4 beams into one | 4 |
| Half Mirror / Demi-miroir | Splits a beam into two equal ones | 4 |
| Light Sensor / Capteur de lumière | Gives redstone from 0 to 15 by strength | 4 |
| Light Port / Prise de lumière | Takes light into a machine, next to its normal drive | 4 |
| Prism / Prisme | Splits white into red, green and blue | 6 |
| Solar Boiler / Chaudière solaire | Sits on a tower the player builds. Takes 48 linked Sun Mirrors, gives steam | 6 |
| Light Head / Tête de lumière | Same place and same rules as the boiler. Gives one strong beam instead of steam | 6 |
| Fibre and Fibre End / Fibre et Embout de fibre | Carries light round corners and through walls | 7 |
| Arc Lamp / Lampe à arc | Makes white light from FE, for the night | 7 |

**Fibre:** 5 % lost going in and 5 % going out, at most 100 lm and 32 blocks. Mirrors stay better for strong beams.

### Conversions and power

| From | To | Rate |
|---|---|---|
| Light | Steam, then FE | 100 lm gives 2 mB of steam per tick, then **20 FE/t** |
| FE | Light | 100 FE/t gives 100 lm |

Going round from FE to light and back returns less than 20 %, so there is no free loop.

20 FE/t is what Mekanism's Solar Generator makes by default (50 J/t at 2.5 J per FE). Its Advanced one makes 120 FE/t.
Both were read in the pack's jar, `MekanismGenerators-1.21.1-10.7.14.79`.

The useful light of a boiler or Light Head is `6,000 × (1 − e^(−raw / 6,000))`, the shipped formula with a new cap.

| Sun Mirrors on the tower | 8 | 16 | 24 | 48 |
|---|---|---|---|---|
| FE/t at noon | 150 | 281 | 396 | 661 |

Today 48 mirrors give 120 FE/t, the same as one Advanced Solar Generator, which makes the field pointless. The new
values fit under the code's maxima: `steam_per_heat` from 1 to 4 and `heat_cap` from 300 to 600. A full tower needs
four steam turbines at 200 FE/t each.

**Light is never the best power source.** The tower is worth building for its strong beam. Power is a side use.

### The tower: the player builds it

There is no tower machine and no tower model. The player builds a tower with any blocks and sets the boiler on top.
The Light Head follows the same rules.

| Question | Rule |
|---|---|
| Size of the boiler | 3 x 3 x 3 blocks |
| Height | Free, from the ground up. No minimum, and height gives no bonus |
| Support | The 9 blocks under the boiler have a solid top face: stone, planks, casings, upper slabs. Leaves, fences and torches do not count |
| What stands below | Not checked. Pillars, a lattice or a full building are all fine |
| Mirrors | 48 at most, linked with the Wrench. Same limit as the shipped field |
| Reach | The line from mirror to boiler is 48 blocks at most, like any beam. The shipped field stops at 16 |
| Where the light lands | The middle of the nearest side face, one block above the base |
| Line of sight | Same rule as a beam. Another Sun Mirror also stops it |
| Water and steam | Ports on the boiler. The player runs the pipes up and down the tower |
| Two boilers | One mirror serves one boiler |

**Why build high?** To see over things. Computed on flat ground with the 48 nearest mirrors, at least 4 blocks from the
centre. The height is the number of blocks under the boiler.

| Layout | Mirrors that see the boiler |
|---|---|
| Boiler on the ground, one mirror every 2 blocks | 36 of 48: the front ones hide the others |
| Boiler 1 block up or more, open ground | 48 of 48 |
| A building 4 high at 9 blocks, mirrors behind it from 12 blocks | 0 up to height 6, 48 from height 12 |
| Same with a building 6 high | 0 up to height 12, 48 from height 20 |

**A wide platform hides the boiler.** The mirrors look up from below. With one mirror every 2 blocks:

| Platform | Height 6 | Height 8 | Height 16 |
|---|---|---|---|
| As wide as the boiler | 48 | 48 | 48 |
| 1 block wider on each side | 48 | 32 | 12 |
| 2 blocks wider on each side | 12 | 0 | 0 |

A walkway still works with mirrors placed further out. The player learns this from the world:

- While the boiler is held, its outline is green or red and names the block that is missing under it.
- A linked mirror that sends nothing shows a dashed line up to the block in the way, and its name.
- The boiler's screen says "41 of 48 mirrors see the boiler" and counts each reason: blocked, no sky, too far, unloaded.

**When something breaks.** If a support block goes, the boiler stops and says which one. It does not fall, drop or lose
its links, water or steam. It starts again when the block is back.

**Cost.** One mirror per boiler is checked each second, at most 50 block reads. The support is 9 reads on the same tick.
A change beside the boiler is seen at once, a change along a line within 48 seconds.

### Which machines take light, and why

Four machines, no more. An alternative recipe follows spec 029: it saves 1.15 to 1.5 times the raw cost, never time.

| Machine | Light | What the player gains | Without light |
|---|---|---|---|
| **Smelter** | 80 lm, any colour | No coal by day. **Clear Glass** (decoration): large panes with no border | Coal, as today |
| **Reaction Vat** | 30 lm, green | A growth recipe that saves nutrients | The base recipe |
| **Engraving Bench** | 30 lm, blue | Photo-etching: more plates per ingot | The stylus |
| **Lithography Hall** | 1,600 lm, blue | Chips, below | Engraved plates |

**A warning on the Smelter.** One coal runs it for 1,600 ticks. A full clear day of light saves about 6.6 coal per
Smelter. That is too little to change what a player does. Clear Glass and the pleasure of the beam must carry the first
slice, and the test must tell us if they do.

The Vat and the Bench are proposals of docs#184 and are not in the game yet. Their light recipes come with them.

### Puzzles and automation

| Situation | What the player works out |
|---|---|
| A wall or another machine in the way | One relay, then two, and what each costs |
| One beam, three machines | A half mirror shares it, a prism shares it better |
| Three weak beams, one hungry machine | The lens, and where to put it so that three beams reach it |
| Sun in the morning, rain at noon | A sensor starts the Arc Lamp or closes a shutter |
| Machines that work in turn | Shutters send one strong beam to each in turn |
| A tower far from the workshop | High beams over the roofs, fibre for the last corner |

### Night and weather

- Light stops: a craft pauses and keeps its progress. Nothing is lost.
- The Solar Firebox burns its coal instead. **No machine stops at night if it has coal.**
- Later the Arc Lamp gives light at a high price in FE.
- The Nether and the End have no sun: lamps and fibres only.

### Safety and multiplayer

| Rule | Value |
|---|---|
| Under 400 lm | Harmless |
| 400 lm and more | 1 heart per second to a player in the beam |
| 1,600 lm and more | 2 hearts per second |
| Last half heart | Never taken, so a beam cannot kill or drop a player's items |
| Mobs, animals, villagers | Not hurt. No mob farm, no dead pet |
| Blocks, fire, items on the ground | Never touched |
| A player or mob in the beam | Does not cut it. The beam is drawn over them |
| Another team's claim | The beam stops at its edge, unless the teams are allied |
| Another team's mirror | Refuses the beam, so nobody can steal light |

## Endgame

### The detector: one machine that grows

This part is about what the detector does. Its look is open: see [Look](#look).

Today four detectors (Spectrometer, Calorimeter, Quantum Trap, Void Analyser) are four separate 5x5x5 blocks, each
one a gate for one recipe family. We propose **one detector that gains a layer at each stage**. The four existing
types become its four layers.

| Stage | Layer added | Real counterpart | What it can catch |
|---|---|---|---|
| 8 | Track chamber (gold) | tracker | exotic dusts |
| 9 | Crystals (teal) | calorimeter | dense plasma |
| 10 | Coils (copper) | magnets | quantum cores |
| 11 | Outer wheel (orange) | muon chambers | void matter |

**Its real use: the player chooses what to keep.** The detector screen shows the last collision's tracks. The player
picks one trace. Each trace needs a set number of collisions at a set energy, never luck. Two results:

1. the product, as today;
2. a **Trace Plate**: an engraved blank plate exposed by that trace. The lithography hall prints from it.

The first catch of each trace is a named discovery for the team.

### The Lithography Hall (stage 9)

A room of about 7 x 5 x 4 blocks with a window, and the light path in plain view.

| Station | In reality | In the game |
|---|---|---|
| Source | a laser hits tin droplets | 1,600 lm of blue light, tin and FE give extreme light |
| Mirrors | multilayer mirrors in vacuum | the player places them. **30 % lost per mirror** |
| Plate | the pattern | an engraved plate, or a Trace Plate |
| Wafer | silicon | the wafer moves under the beam, square by square |

![The lithography hall, near wall removed: tin source, dished mirrors, disc of chips](037-light-energy/lithography.jpg)

The puzzle turns the game's first rule around: with 30 % lost per mirror, fewer mirrors means more chips. Five
mirrors leave 17 % of the light, four leave 24 %, three leave 34 %. The standard layout works and gives one chip per
wafer. The best gives two, the cap of spec 029. The result is fixed by the layout and never random.

| Product | From | Route without light |
|---|---|---|
| Chip (stage 9) | wafer + engraved plate | four engraved plates from the Engraving Bench |
| Quantum chip (stage 11) | wafer + Trace Plate + quantum core | none. **Optional item**: no milestone or module may ask for it |

## Technical design

### Model

| Class | Role |
|---|---|
| `LightNetwork` (one per level, not saved) | Parts, segments, the index of crossed cells, the queues |
| `LightNode` (interface on the block entity) | Direction and rule: source, relay, split, join, sink. Saves its aim only |
| `Segment` | Start, direction, length, end reason, end part |
| `BeamTrace` | Walks the grid cell by cell (Amanatides and Woo) and re-centres in the part it hits |

`AcceleratorRings` already keeps an index of crossed cells per chunk and listens to
`BlockEvent.NeighborNotifyEvent`. `LightNetwork` follows the same pattern. `LineOfSight` goes from one block to another and
cannot follow a direction, so `BeamTrace` is new.

**Geometry and strength are separate.** A trace reads the world and runs only on a change. Strength is arithmetic on
the saved graph and reads no block.

| Event | Trace | Strength |
|---|---|---|
| A part is placed, turned or removed | its segments, and those that crossed its cell | downstream |
| A block changes in a crossed cell | the segments that cross it | downstream |
| A chunk loads or unloads | the segments that touch it | downstream |
| The sun or weather moves by 5 % | none | all sources |
| A shutter opens or closes | none | downstream |

**Backstop.** `setBlock` without neighbour updates fires no event. So the network also re-reads 256 cells per tick in
turn. 1,000 segments of 9 blocks are then checked again every 2 seconds.

A beam passes through air, glass and any block with an empty collision shape. Leaves and full blocks stop it. At exactly
45° a beam goes through corners: it stops only if both neighbouring blocks are solid.

### Chunk borders

- A segment stops at the first unloaded chunk and never loads one.
- A machine whose light comes from an unloaded chunk gets none. It pauses and keeps its progress.
- When a chunk loads, only the segments that touch it are traced, through the normal queue.
- Nothing but the aim is saved. A crash cannot leave a wrong beam in the save.

### Server cost

| Item | Budget |
|---|---|
| Traces | 64 segments per tick per level, the rest waits for the next tick |
| Backstop | 256 cells per tick |
| Total | under 0.15 ms per tick for 1,000 parts, 0 with no part |
| Full rebuild of 1,000 parts | under 2 ms in all, spread over 16 ticks |

**Measured, but not in the game.** A JavaScript prototype
of the same rules (Node, on the shared workstation, flat arrays in memory, median of 400 runs) traces 10 parts in
0.0013 ms, 100 in 0.0095 ms and 1,000 in 0.075 ms, with 8.9 cells per part. The cost follows the cells crossed.
In the mod each cell is a `getBlockState`, which is slower. With the estimate of spec 022, 1,500 reads in about 0.2 ms, 1,000
parts take about 1.2 ms. The slice must measure it.

### Network

- The server sends each part's aim and, per output, length, colour and one of 6 strength steps: about 16 bytes.
- It goes with the block entity's update tag, and only when one of them changes.
- The client never traces. A sunrise is at most 6 updates per part.
- Turning a mirror is a normal block click, checked by vanilla for reach. There is no new packet from the client.

### Rendering and small GPUs

The beam is **solid, with a dark edge and light marks that move along it**. No glow and no transparency: it follows the
art rule, needs no sorting and should suit shader packs.

| Item | Number |
|---|---|
| Geometry | 4 quads per segment, 24 bytes per vertex: 1,000 segments are 4,000 quads and 384 KB |
| Upload | buffers per region of 32 blocks, rebuilt only on change. The marks move by a texture offset |
| Draw calls | one per visible region, 20 at most, then the nearest first |
| Fill at 1080p | a 24 block beam seen from 10 blocks covers about 23,000 pixels. 100 of them are 1.1 times the screen |
| Far | beyond 64 blocks one flat strip, beyond 128 nothing |
| Mirror heads | drawn by the region too, rebuilt on a turn. Not one renderer per mirror |
| Setting | "Beam detail": full, simple, off beyond 32 blocks |

Those are computed. **The target on a small integrated GPU is under 1 ms per frame for 100 visible beams, and nobody has
measured it.** Our only bench runs an RTX 5080 (spec 032). The slice needs one run on a real small PC.

### Against abuse

| Risk | Limit |
|---|---|
| Thousands of parts | 64 per chunk, 1,024 per team |
| Fast redstone on shutters | one change per 10 ticks, and it never traces |
| Pistons or doors flickering in a beam | after 4 traces in a second the segment closes for 5 seconds and says why |
| Mirrors facing each other | a part already visited ends the beam, 16 parts at most |
| Clicking very fast | the trace queue merges turns of one mirror in the same tick |
| Moving parts with pistons | refused, as for the machine blocks |
| Hurting players in their base | beams stop at claims, and never kill |

### Tests

| Test | Kind |
|---|---|
| The 24 directions and slopes reach the expected cell. Aim survives a save | unit, GameTest |
| Loss: 100 lm is 81 after four relays. A fifth stops the 80 lm Smelter | GameTest |
| A prism, a lens and a half mirror never create light: total out is at most total in, on random boards | property test |
| A block, slab, door or piston placed in a live beam: beam cut, nothing broken, no crash | GameTest |
| A block changed without neighbour updates is seen within 5 seconds | GameTest |
| Unload and reload each part of a chain: no light from an unloaded chunk, no chunk loaded | GameTest |
| Player damage by strength, never the last half heart, never a mob | GameTest |
| Claim edge, allied team, another team's mirror | GameTest with FTB Chunks |
| Boiler on nine solid blocks works, on eight it stops with its links kept, then starts again | GameTest |
| Mirror lines: other mirrors, walkways, a wall, 48 blocks, an unloaded chunk. Same counts as the two tables above | unit, GameTest |
| Smelter: light first, then coal, progress kept | GameTest |
| 1,000 parts: trace, backstop and idle cost inside the budget | GameTest with a timer |
| Beam and angle plate in French and English, day, night, with a shader pack | screenshots |

## First slice: one agent night

**Question it answers:** do players enjoy turning mirrors, and do they come back to it?

| In | Out |
|---|---|
| Sun Mirror and Relay Mirror, aimed by click, angle plate, preview line | towers, colours, lenses, fibres |
| `BeamTrace`, `LightNetwork` with index, backstop and chunk rules | claims (single-team test world) |
| Solar Firebox on the shipped Smelter. It fills the same buffer as coal | other machines |
| Clear Glass: one recipe that needs 80 lm | alternative recipes |
| Solid beam drawing | distance levels, setting |
| The GameTests of this scope, run cost measured | damage: one or two suns are harmless |

**It cannot delay the private beta:**

- The night is booked only after the beta's five evenings are ready. No beta item waits for it.
- It lives on its own branch and is not merged into the beta's build.
- Placeholder models from the chosen concept are enough. The final models follow the normal pipeline.

**The test:** the Smelter, one Sun Mirror, four relays, a wall, two players, no explanation, one evening.

**We stop if** the gesture is not understood in 5 minutes, if players go back to coal on day two, if nobody moves a
mirror a second time, or if a small PC slows down.

### After the private beta

| Lot | Content | Needs |
|---|---|---|
| 0 | **No block broken by the accelerator beam** (L1). A small fix in `BeamLoss`, independent of the rest | nothing |
| 1 | First slice, then the test evening | beta done |
| 2 | Lens, Half Mirror, Shutter, Sensor, claims, damage, final models | a good test |
| 3 | Solar Boiler and Light Head on a tower built by the player, on the shipped Heliostat code, new numbers | lot 2, look of the boiler picked |
| 4 | Prism, colours, light recipes of the Vat and the Bench | those machines |
| 5 | Fibre, Arc Lamp | lot 4 |
| 6 | Detector in layers, trace choice, Trace Plates | stage 8 content, a new look picked by the owner |
| 7 | Lithography Hall, chips, quantum chip | lots 4 and 6 |

Lots 2 to 5 are one or two agent nights each. Lots 6 and 7 are larger and need their own process sheet.

## Migration

- `heliostat_mirror` and `heliostat_receiver` keep their ids. They become the Sun Mirror and the Solar Boiler.
- The shipped receiver is one block and the boiler is 3 x 3 x 3. A placed receiver stops, keeps its links and asks for the
  missing blocks. Mirrors now hide each other, so a dense field on flat ground needs its boiler one block up.
- The four detector blocks keep their ids until lot 6, which then has to convert formed detectors.
- Spec 022 is amended when lot 0 and lot 3 merge: beam loss, sun curve, field numbers, reach, mirrors that hide each other.

## Look

Three concepts per object were rendered with our kit's parts and textures. The owner answered on 2026-12-24.
**The pictures below are first-round concepts. None of them is the final model.**

| Object | Owner's answer | Next round |
|---|---|---|
| Mirror | **B, seven plates** | Same plates, with a richer foot and mount. The player must see where to push |
| Tower | **The player builds it. Only the boiler is drawn.** B, the steel mast, was the closest without being liked | The boiler alone: technical and modern, never medieval. Shown on three towers built from ordinary blocks |
| Detector | **None.** C not at all, A too round for Minecraft, B not dense enough | New concepts: square, dense, block by block. The four layers must still read from outside |

The next round follows the usual process: really different concepts, a separate judge, then the owner picks on images.

![First round, not picked: the mirror as one round plate. The seven plates replace it](037-light-energy/mirror.jpg)

![First round: the steel mast. The player now builds the tower, and only the boiler on top is redrawn](037-light-energy/tower.jpg)

![First round, refused: the detector with eight copper coils](037-light-energy/detector.jpg)

![First round, refused as a look: one layer per stage. The principle stays a proposal](037-light-energy/detector-stages.jpg)

![The first slice: a Sun Mirror, one relay and the Smelter. The mirrors are from the first round](037-light-energy/first-slice.jpg)

## Decisions

| # | Question | Choice | By |
|---|---|---|---|
| D1 | What turns by 15° | The outgoing beam, not the plate | agent |
| D2 | Unit | 1 Sun Mirror = 100 lm, 5 % per part | agent |
| D3 | Colours | A third each. Heat uses all, others use one | agent |
| D4 | Night | Solar Firebox falls back to coal | agent |
| D5 | Damage | Players only, from 400 lm, never the last half heart | agent, within L1 |
| D6 | Power | 100 lm = 20 FE/t. Never the best source | agent |
| D7 | Detectors | One that grows by layers, instead of four | agent. Its look is open |
| D8 | Quantum chip only by light | Yes, as an optional item. No milestone may ask for it | agent, within L5 |
| D9 | First slice | After the private beta, on its own branch | owner brief |
| D10 | Mirror look | Seven plates, richer foot and mount | owner |
| D11 | Tower | Built by the player at any height. The machine is the boiler on top | owner |
| D12 | Detector look | None of the three. To redesign | owner |
| D13 | Boiler rules | 3 x 3 x 3, nine solid blocks under it, no minimum height, no height bonus | agent |
| D14 | Mirrors and boiler | 48 mirrors, 48 blocks of reach, mirrors hide each other | agent |

## Not verified

- Nothing was run in the game. No Gradle run, no server, no client.
- The tower tables come from a small script that walks the same cells as the mod's `LineOfSight`. They assume mirrors one
  block high: to compute again if the final mirror is taller.
- Rendering cost on a small GPU, and the Java trace cost.
- Raw savings of the light recipes: to compute with `alternatives.py` when the items exist.
- Whether players find it fun. The slice is there to tell.
