# 039 · Particle Accelerator: what it is for, how it is played, how it grows

| | |
|---|---|
| **Status** | Proposed. Three questions wait for the owner. The rest is "agent, under the owner's delegation of 2026-12-21, reversible" |
| **Milestone** | After the private beta. It must not delay it |
| **Repos** | Arffornia_Mods (run, dial, detector, station, recipes, tests), Arffornia_Assets (two models), docs (machine list, generator data) |
| **Related** | [022](022-spectacular-multiblocks.md) (ring rules, shipped) · [037](037-light-energy.md) (light, lithography) · [028](028-first-arffornia-materials.md) (materials) · [017 design rules](017-progression-model/design-rules.md) · [002](002-machine-framework.md) (machines) · 031 machine catalogue ([docs#184](https://github.com/Arffornia/docs/pull/184)) and lineages ([docs#219](https://github.com/Arffornia/docs/pull/219)) |

## Summary

**The accelerator puts atoms inside a finished crystal without opening it.** No other Arffornia machine can. This is
how real chips are made, and it is what the team needs from stage 8 to the end: transistors, then chips, then quantum
chips.

- **The ring stays as it is.** The team draws it with pylons around its own buildings.
- **One detector, not four.** It is the jaws of concept B. They show at a glance if the beam is too weak, right or too
  strong. The detector grows by one layer per stage.
- **One maker, the Target Station.** It does the volume.
- **First build:** the detector with its first layer, then the station. Nothing else.

![Too weak, the entry jaw lights up. Right, both jaws are dark and the wafer shines. Too strong, the exit jaw lights up](039-particle-accelerator/jaws.en.svg)

## Questions for the owner

| # | Question | Recommendation |
|---|---|---|
| Q1 | The accelerator serves electronics: transistor, chip, quantum chip. Exotic dusts, dense plasma, void matter and loose quantum cores go away. Agreed? | **Yes.** Every product then has a reason and a next use |
| Q2 | One detector that gains a layer per stage, instead of four different detectors? | **Yes.** One shape to learn, one place in the base, and it still grows |
| Q3 | First build: the detector alone, or the detector and the Target Station? | **Both, detector first.** Alone, it makes wafers by hand, which is fun once and a chore after |

## What exists today

Read in Arffornia_Mods, `origin/main` at `4727d017`, on 2026-12-25.

| Part | State | What we do with it |
|---|---|---|
| Injector (3 x 3 x 3), pylons (1 x 3 x 1), Wrench links, ring check | Works, with tests | Keep. The owner accepts the rings |
| Pylon roles: guide and booster (stage 8), focus (9), cooler (10) | Work | Keep guide, booster and cooler. Focus waits: see [dropped](#what-we-do-not-do) |
| Four detectors, 5 x 5 x 5, a box of casings with a core | Form with the Wrench, look the same but for the core | Replaced by one |
| Recipe type `arffornia:accelerator` | Works. **No recipe ships** | Kept and changed: see [recipes](#recipes) |
| Lost beam (`BeamLoss`) | Stops at the first block and breaks nothing. It takes 3 hearts and can kill | The last half heart becomes safe, as in 037 |

**Three problems in the shipped numbers**, computed from `RingValidator` and `InjectorBlockEntity`:

1. **Bends cost the same whatever the player does.** The loss adds up angles, and the angles of a simple closed ring
   always add up to 360°. A square and a circle both lose 16.
2. **The spin-up lasts 1 to 5 seconds.** The best moment of the machine is over before the player looks up.
3. **The energy cap is reached at 320 blocks with no cooler.** The last third of the ring and the coolers are useless.

## 1. The player's reason

### What the team could not do before

Up to stage 7 a team can melt, join, cook, press and engrave. Each of these changes a whole piece, or its surface.
Silicon must be changed **inside, at a chosen depth, by a few atoms**. The beam does it: fire harder and the atoms stop
deeper.

It also ends a story the player started at stage 1. The [crystal detector](028-first-arffornia-materials.md) is a
crystal that lets current pass one way.

```mermaid
flowchart LR
  A["Crystal detector<br/>stage 1<br/>one crystal, one wire"] --> B["Transistor<br/>stage 8<br/>atoms inside silicon"]
  B --> C["Chip<br/>stage 9<br/>thousands on one wafer"]
  C --> D["Quantum chip<br/>stage 11<br/>one single atom"]
```

### Is it true?

| Claim | Real fact |
|---|---|
| Accelerators make chips | It is a common use of ion beams. About 12,000 such machines were at work in 2013, and about 300 new ones sold each year ([Symmetry](https://www.symmetrymagazine.org/article/april-2013/semiconductors), read through a search summary) |
| Harder means deeper | The energy, the ion and the target set the depth, from 10 nanometres to 1 micrometre ([source](https://en.wikipedia.org/wiki/Ion_implantation)) |
| Count what bounces back | In 1909 Geiger and Marsden fired particles at thin gold. Most went through, about 1 in 8,000 bounced back. That is how the atom's nucleus was found ([source](https://en.wikipedia.org/wiki/Rutherford_scattering_experiments)) |
| Bounces show depth | A real lab method reads what lies at which depth from the particles that come back ([source](https://en.wikipedia.org/wiki/Rutherford_backscattering_spectrometry)) |
| Jaws that close on the beam | CERN's VELO detector is two halves. They stay centimetres away while the beam is unsafe, then close to about 3 mm from the collision point ([CERN](https://ep-news.web.cern.ch/lhcb-velo-closes-fully-first-time/)) |
| Bones give phosphorus | First done in 1769. Bone ash was the main source until the 1840s ([source](https://en.wikipedia.org/wiki/Phosphorus)) |
| One atom at a time | A lab fired single phosphorus atoms into silicon for quantum computers and detected each one ([paper](https://arxiv.org/abs/2009.02892)) |
| Sorted silicon | Quantum chips need silicon-28 without silicon-29. An ion beam can sort them ([NIST](https://www.nist.gov/node/568226)) |

**Where we cheat.** Real implanters are small machines, not rings, and single atoms are fired gently, not at full power.
Real wafers must also be heated afterwards. We keep the ring because it is the show, and we skip the heating because it
adds a wait and no choice.

### Every product, tested

Four questions: does it make sense to a curious 15 year old, does something else need it, is it more than a long way to
an ingot, is it needed again and again?

| Product | Sense | Needed by | Not an ingot | Again | Verdict |
|---|---|---|---|---|---|
| **Implanted wafer**, made into transistors | Yes: atoms from bone dust shot into silicon | Stage 8 module, then chips | Yes | Yes, by hundreds | **Keep, first** |
| **Reading**: the right power for this ring | Yes: like zeroing a rifle | Every wafer | It is knowledge | After each new product or ring change | **Keep, first** |
| **Two-depth wafer** for the chip | Yes: two layers, two powers | Lithography Hall of 037 | Yes | Yes | Keep, stage 9 |
| **Extreme light** from a bend | Yes: a beam that turns gives light | Lithography Hall, at night too | It is light | Always on | Keep, stage 9 |
| **Pure silicon** sorted by weight | Yes: magnets bend light atoms more than heavy ones | Quantum chip | Yes | Yes, in small counts | Keep, stage 10 |
| **Single-atom wafer** | Yes: exactly one atom, counted | Quantum chip | Yes | Yes, in small counts | Keep, stage 11 |
| Framed picture of the first hit | Yes | The team's wall | Decoration | No | Later, a gift and never a need |
| Antimatter | Yes, CERN makes some | Mekanism already owns it in the pack | Yes | Yes | **Drop.** Come back only if the last rocket flight needs it |
| Gold from lead | It happens: 29 picograms in four years at the LHC ([CERN](https://home.cern/alice-detects-conversion-lead-gold-lhc/)) | Nothing | **No** | No | **Drop** |
| Diamonds, dusts, "ender lens" | No | Nothing in our plan | **No** | | **Drop** |
| Dense plasma cells, void matter | No: names without a reason | Only their own ladder | Yes | | **Drop** |
| Trace Plate as a mask for chips (037) | **No:** why would a photo of a crash draw a chip? | The hall | Yes | Yes | **Drop**, replaced by the two wafers above |

### Condition before any code

The transistor must have **at least three uses besides the stage 8 module** in the generated graph. These uses are not
written yet. If the generator cannot find them, we do not build the station.

## 2. The loop in the player's hands

```mermaid
flowchart LR
  P["Prepare<br/>wafers, bone meal"] --> I["Inject<br/>pull the lever"]
  I --> A["Accelerate<br/>8 brighter laps"]
  A --> S["Aim<br/>turn the dial"]
  S --> H["Hit<br/>jaws close"]
  H --> R{"Read<br/>the jaws"}
  R -->|"too weak or too strong"| S
  R -->|"right"| M["Station works alone"]
```

| Moment | The player does | The player sees | The choice |
|---|---|---|---|
| Prepare | Loads wafers in the detector or the station, bone meal in the Injector | Wafers stand in their slots | How many this run is worth |
| Inject | Pulls the lever on the Injector | Lamps around the ring turn on one by one | None |
| Accelerate | Watches | The pulse goes round eight times, faster and brighter, and the hum climbs | None. 15 s on the first ring |
| Aim | Turns the dial, in % of this ring's power | The beam gets thicker or thinner at once | Up or down |
| Hit | Watches the gap | The jaws slide in, the wafer rises, one pulse hits | None |
| Read | Looks at which jaw is lit | See the picture above | Again, or lock |
| Work | Leaves | The station's wheel turns by itself | Extend the ring, or add a station |

**First time by hand, then alone.** Three right hits in a row lock the reading. The team keeps it. After that a detector
on the ring **holds the setting by itself**: when the team changes the ring, it tests again on the next start, with no
click and no loss. A ring without a detector also works, but somebody must turn the dial after each change.

**The dial is in % of the ring.** A wafer needs the same energy everywhere, but 85 % on one ring is 40 % on a bigger
one. The number of another team does not help, and there is no secret or random value.

### What goes wrong, and what it costs

| Problem | What the player sees | Cost |
|---|---|---|
| Too weak or too strong | A jaw lights up. At the station, a lamp on the same side | Time. The wafer comes back untouched |
| The ring cannot reach the power | The dial stops at 100 %. The Injector says "118 of 250: more boosters, a longer ring or softer bends" | A bit of building |
| Power cut or a pylon broken while running | The beam leaves the ring at that place, with sparks | The beam's energy and 30 s. No item, **no block** |
| Too hot | The boosters turn red for 10 s, then the beam stops | The same |
| Somebody walks through the beam | It hurts: 1 heart per second | Never the last half heart. Mobs are not hurt |
| Output full, wafers finished | The station stops, the beam rests at half energy | Nothing |

### What makes a better ring

The team can build **wide** or **compact**. Both reach every goal, at a different price.

| | Wide ring | Compact ring |
|---|---|---|
| Needs | Land and pylons | Boosters, coolers and power |
| Bends | Soft, they cost little | Sharp, they cost more |
| Room for stations | More | Less |

## 3. The detector

**There is one detector. It looks. The station makes.** Two shapes, two jobs: jaws that face each other look, and a wheel
that turns makes. Nobody has to choose between detectors.

![The detector from stage 8 to 11: gold, crystals, coils, outer frame](039-particle-accelerator/stages.en.svg)

| Stage | Layer | The question it answers | What it opens |
|---|---|---|---|
| 8 | Gold plates | Too weak or too strong? | Transistor wafer |
| 9 | Teal crystals | How deep did it stop? | Two depths in one wafer, for the chip |
| 10 | Copper coils | Heavy or light? | Pure silicon |
| 11 | Orange outer frame | Exactly one atom? | Single-atom wafer, for the quantum chip |

- A layer is made of **blocks the team crafts and adds**, visible from outside. It is not a card in a slot and it gives
  no speed.
- A layer comes with its product or not at all.
- The place of the finished detector, 7 x 5 x 5, is reserved from the first day. Growing never breaks the hall around it.
- One detector per ring is enough. The other places on the ring are for stations.

## 4. Modules and growth

![The ring around a base, to scale, with the three fixed machines](039-particle-accelerator/ring.en.svg)

| | Who decides |
|---|---|
| Shape and size of the ring, place of each pylon, hall, bridges, walls, lights | **The player.** A one-block hole lets the beam through a wall |
| Injector 3 x 3 x 3, detector 7 x 5 x 5, station 3 x 3 x 3 | Fixed machines. No floor, no base plate beyond them, no other fixed block |

### Modules

| Module | Job | Parent | When |
|---|---|---|---|
| Injector | Fires, holds the dial | In the mod | Stage 8, now |
| Detector | Looks, holds the setting | The crystal detector of stage 1, in each jaw | Stage 8, now |
| **Target Station** | Implants 4 wafers at a time on a turning wheel | The Engraving Bench (work on wafers) | Stage 8, now |
| **Light Window** | Sits on a bend. Turns that bend's loss into light for the Lithography Hall | The mirror of 037 | Stage 9, later |
| Sorting Station | A station with coils: keeps the light silicon | The Target Station | Stage 10, later |

The Light Window is our favourite later idea. A beam that turns loses energy as light, in reality too. A sharp bend
wastes power on the ring but feeds the hall. The player finally has a reason to want a bad bend. Companies are trying to
light chip factories with accelerators today ([Tom's Hardware](https://www.tomshardware.com/tech-industry/pat-gelsinger-turns-to-particle-accelerators-for-a-new-way-to-make-chips-joins-xlight)).

### Size of the ring by stage

Proposed numbers: 100 energy per booster level (200 today) and a bend loss of `4 × (angle / 45°)²` per bend (`2 × angle / 45°` today).
The spin-up takes eight laps. [draw.py](039-particle-accelerator/draw.py) computes this table and fails if a goal is
missed. A booster has 1 to 3 levels. 8 levels run without a cooler.

| Stage | Goal | Example | Bends | Booster levels | Coolers | Reaches | Power | Spin-up |
|---|---|---|---|---|---|---|---|---|
| 8 | 100 | 120 blocks, 40 across | 8 | 6 | 0 | 118 | 240 FE/t | 15 s |
| 9 | 250 | 200 blocks, 64 across | 12 | 8 | 0 | 312 | 320 FE/t | 25 s |
| 10, wide | 500 | 320 blocks, 100 across | 16 | 8 | 0 | 517 | 320 FE/t | 40 s |
| 10, compact | 500 | 200 blocks, 64 across | 12 | 14 | 1 | 562 | 560 FE/t | 25 s |
| 11, wide | 800 | 480 blocks, 150 across | 24 | 9 | 1 | 889 | 360 FE/t | 60 s |
| 11, compact | 800 | 280 blocks, 90 across | 16 | 16 | 1 | 917 | 640 FE/t | 35 s |

With the square, four 90° corners lose 64, eight 45° bends lose 32, sixteen 22.5° bends lose 16. The power is low for
stage 8 (spec 003 imagined 2,500 FE/t and more). The balance pass sets it, with the high voltage port of
[034](034-voltage-tiers.md).

### Energy, cooling, vacuum, focus

| Idea | Does it bring a choice? | Decision |
|---|---|---|
| Energy | Yes: wide or compact | Keep |
| Cooling | Yes, from stage 10: a cooler takes the place of a booster and lets the others go higher | Keep, late |
| Vacuum | No. The pump is on or the machine does not work | **Never.** A small pump on the model tells the story |
| Focus | Not today: "have N focus pylons" is a tax | Not used at stage 8. Back only if a test finds a choice in it |
| Beam gas | No. One more pipe for nothing | Not used. The tank stays for later |

## 5. Now, later, never

| When | Content | Agent nights | Owner's part |
|---|---|---|---|
| **Now 1** | Detector, first layer: model | 2 | Pick on images, once |
| **Now 2** | New ring numbers, dial, eight laps, hand-fed wafer, reading, jaws in game | 2 | One visit of 10 minutes |
| **Now 3** | Target Station: model, recipes, silicon and transistor, guide page, texts in French and English | 2 | One visit of 10 minutes |
| Later | Stage 9: crystals, two depths, Light Window, with the hall of 037 | 3, without the hall | Pick on images |
| Later | Stage 10 and 11 layers, Sorting Station, quantum chip | 4 | Pick on images |

"Now" means the first slot after the private beta. **We stop after Now 2** if testers do not understand the jaws without
an explanation, or if nobody wants to touch the dial a second time.

### What we do not do

| Never | Why |
|---|---|
| Break a block, explode, open a portal | Owner's rule |
| Upgrade cards, speed upgrades, tiers of the same detector | Owner's rule |
| A second type of detector for the same question | One shape to learn |
| Random results | [R1](017-progression-model/design-rules.md): no luck in a gate |
| Vacuum, gas and particle zoo to manage | Work without a choice |
| Make ingots, gems or dusts | Oritech does it, and it is a long way to an ingot |
| Need another mod | The base route uses vanilla and Arffornia items only |

## 6. Art brief: the first detector

**Idea:** two heavy square jaws face each other and close on a crystal. The hit is in the open, between them.

![Side and front view, one square is one block](039-particle-accelerator/detector.en.svg)

![Concept B, the starting point. Keep the open gap, the two facing masses and the visible hit](039-particle-accelerator/concept-b.jpg)

The owner about B on 2026-12-25: the shape and the idea are right, the quality is not. It lacks detail and is too flat.

### Size

| Part | Blocks |
|---|---|
| Whole machine, all stages | 7 along the beam, 5 wide, 5 high |
| Beam height | Middle of the third block, as on the pylons. This is why it is 5 high and not 7 like the concept: at 7 it would need a pit |
| First layer jaw | 3 x 3, in two steps, more than 1 block deep with its arm |
| Gap | 3 blocks open, 1 block closed. Each jaw slides 1 block |
| Wafer | 1.25 blocks high, on a thin fork that rises between the jaws |

### From flat to deep

| Flat in concept B | Ask |
|---|---|
| Each layer is a slab with a repeated grid | Each layer is a **frame with something inside it**. Between two layers, a dark gap of at least 3 pixels where cables and pins show |
| The front face of a jaw is one plane | Four depths at least: outer rim, recessed plates, a deeper ring of small crystals, the hole of the beam |
| The back and the sides are empty | Cable bundles from the jaw to the frame, a junction box, a small vacuum pump, a cooling pipe with flanges |
| The base is a dark slab | Two rails, a thick screw or a toothed bar that moves the jaws, end stops with a worn orange mark |
| Same tile on long faces | A plate, a hatch, a gauge or a weld every 12 pixels at most |

**For somebody who comes close:** numbered plates, one galena crystal with its fine wire behind a small window in each jaw,
scratches where the jaw slides, one replaced plate in a slightly different gold, a paper label with the last reading.

### What moves and what lights up

| State | Jaws | Light | Sound |
|---|---|---|---|
| Rest | Open | One small lamp. Gold plates dull | None |
| Beam passing | Open | The beam crosses the gap. A slow mark runs along the cables | Low hum |
| Test | Close in 1 s, with a stop at the end. The wafer rises | Lamps on the rim turn on one by one | Motor, then a clack |
| Too weak | Stay closed | Plates of the **entry** jaw light up from the centre to the rim, short tracks go back | Dry crackle |
| Right | Stay closed | Both jaws dark. The wafer shines for one second | One clear note |
| Too strong | Stay closed | The same on the **exit** jaw | Dull knock behind |
| Three right hits | Open | The label turns to the new reading | Two notes |

A player who cannot tell the colours apart still reads **which side** is lit. The text on the Injector says the same thing.

### House rules for this model

- Square masses and steps. Nothing round but bolts and pipes.
- Light is a brighter texture on the plates that were hit. **No halo, no glow, no transparent layer.**
- Our orange stays on small parts at stage 8: rails, end stops, lamps. The big orange frame comes at stage 11.
- Moving parts are at least 3 pixels thick. No belt. Each movement has a visible cause.
- Pixels at the same scale as our other machines. One texture of 256 x 256 at most.
- 120 to 220 cubes. Concept B had 174: the detail must come from depth, not from the count.
- Never a wide flat area of one colour. No star, no "Arffo" lettering.
- The three states must read at 16 blocks, by day and by night, and with a shader pack.

**Next step for the artist:** the first layer only, three different ways to fill the jaws in the same shape, seen from
far, at 2 blocks and from behind, in the three states. A separate judge looks first, then the owner picks one.

**The station, in one line:** a 3 x 3 x 3 block with one open side, where a thick wheel holds four wafers and turns a
quarter after each shot. It never looks like jaws.

## Recipes

First values. The balance pass changes them.

| Step | Machine | In | Out |
|---|---|---|---|
| Silicon | Smelter | 4 quartz + 1 charcoal | 4 silicon |
| Wafer | Engraving Bench. Until it exists, the Assembler | 2 silicon | 1 wafer |
| Implanted wafer | Detector by hand, 1 at a time. Station, 4 at a time, one shot per 4 s | 4 wafers + 1 bone meal | 4 implanted wafers |
| Transistor | Assembler | 1 implanted wafer + 1 waxed wire | 4 transistors |

Silicon must be accepted by its common tag, so a team with Applied Energistics can use its own. The first two rows belong
to the machine catalogue (031), which has to confirm them. The detector by hand takes 1 bone meal for each wafer, so the
station is also cheaper.

## 7. What others do

| Machine | What it does | We take | We refuse |
|---|---|---|---|
| **Oritech** ([code](https://github.com/Rearth/Oritech/tree/f99f5b3ee1c3e8b24eb9d7482acd8c753dddb18a/src/generated/resources/data/oritech/recipe/particle)) | Rings and motors placed by hand. Two items collide at a minimum speed. Coal dust gives a diamond, others give netherite scrap, a nether star, an elytra | A ring you place, speed you can see | A list of items to smash. A lost particle breaks blocks |
| **HBM's Nuclear Tech** ([wiki](https://nucleartech.wiki/wiki/Particle_Accelerator)) | Cavities add speed and blur, magnets remove blur. The detector takes only a particle with no blur left | One part helps and hurts at once: our bends and boosters | A hidden sum the player must work out before building |
| **QMD, NuclearCraft addon** ([page](https://www.curseforge.com/minecraft/mc-mods/qmd)) | Linear and ring accelerators, target, collision and decay chambers, on 1.12.2 | A chamber to make and another to study | A large set of parts and particles to learn |
| **Mekanism SPS** ([wiki](https://wiki.aidancbrady.com/wiki/SPS)) | A closed shell. Polonium and a lot of power give antimatter, 1,000 to 1 | A great show in the middle | A machine where the only choice is more power |
| **Satisfactory** ([wiki](https://satisfactory.wiki.gg/wiki/Particle_Accelerator)) | A fixed building, diamonds to nuclear pasta. Power climbs during each cycle | Power and light that climb together | One huge fixed building |
| **Create addons** | We searched and found no accelerator for 1.21.1 | | |
| **Real machines** | See [Is it true?](#is-it-true) | Jaws, bounce and pass, depth by power | Vacuum, heating, months of statistics |

**Limits of this check.** The HBM and Symmetry pages did not open: those rows come from search summaries. The list of
QMD's parts comes from its page, not from play. Nobody played these machines for this spec.

## 8. The first version, and what two critics broke

The first version had a detector per product, a team secret number to find, and a finer reading for more output.

| Critic | Said | Changed |
|---|---|---|
| Sceptical game designer | "The right number is on the wiki on day one. Your detector is a formality" | The dial is in % of each ring. No secret number |
| | "Once it is set, the detector is a statue" | It holds the setting for good. Later it opens each new product and counts single atoms |
| | "Four detectors are four boxes for one gesture" | One detector, four layers |
| | "Your bends are fake: every ring loses the same" | Checked in the code, true. The loss now follows the square of the angle |
| | "More readings for more output is a slot machine without luck" | Removed |
| Tired player | "I have one hour. I do not want to aim again after each pylon" | The detector does it alone after the first time |
| | "If I miss, do I lose my wafers?" | Never. A miss costs seconds |
| | "I walk 120 blocks to find which pylon is wrong" | The ring check names the problem and its place. The Injector says what is missing for the goal |
| | "Another gas to pipe?" | Removed |

**Still weak.** The stage 8 to 11 uses of the transistor are not written. The daily work of the ring is quiet once it
runs. The hand test shows if the jaws alone are fun.

## Technical notes

### Changes in the mod

| Part | Change |
|---|---|
| `AcceleratorRecipe` | `energy` becomes a range, minimum and maximum. `detector` becomes the machine that makes it. No recipe ships, so nothing to convert |
| `InjectorBlockEntity` | Dial in %, spin-up in laps, hold the chosen energy instead of the recipe's minimum, stored readings |
| `RingValidator` | Bend loss by the square of the angle. A segment that carries the detector is at least 8 blocks long |
| `DetectorBlockEntity` | A wafer slot, the last result, the number of layers. Still no tick: the Injector drives it |
| Dial | One new message from the client. Checked like the pylon screen: distance, team, bounds |
| Beam and players | Once per second, the Injector compares the nearby players of its level with its segments, at most 64. No block is read |
| Four old detectors | `spectrometer_core` becomes the detector's core. The others are removed. Before that, check that no live world has one |

### Limits

| Item | Limit |
|---|---|
| Server, running ring | 0.02 ms per tick as in 022. Only the Injector ticks |
| Network | One packet per change of state or hit. The jaws and the wheel are animated by the client from it |
| Hits | One per second per ring for the detector, one per 4 s per station |
| Drawing | One detector and 11 stations at most per ring. The moving jaws stop being animated beyond 48 blocks |
| Chunks | Injector, detector and stations loaded. Pylons may sleep, as in 022 |

These are targets. Nothing was measured for this spec.

### Tests

| Test | Kind |
|---|---|
| Below, inside and above the range: right jaw, wafer untouched on a miss | GameTest |
| Square, octagon and 16-sided ring lose 64, 32 and 16 | unit |
| The six rings of the size table reach their goal, 8 levels at 480 blocks do not | unit |
| Ring changed: the detector finds the setting again without a loss | GameTest |
| Power cut: no item lost, no block broken, no player killed | GameTest |
| Detector or station in an unloaded chunk: idle, nothing taken | GameTest |
| Dial message from another team, from far, out of bounds: refused | GameTest |
| A new player says what to do from a picture of each state, without help | visit, then a separate judge |

## What this changes elsewhere, once accepted

| Document | Change |
|---|---|
| [022](022-spectacular-multiblocks.md) | "What it produces, by stage", the detector list, energy numbers, bend loss |
| [037](037-light-energy.md) | "The detector: one machine that grows" points here. Trace choice and Trace Plates go away. The quantum chip needs a single-atom wafer and pure silicon. The Light Window becomes a second source for the hall |
| [003](003-machine-tier-plan.md) | The Exotic family (ender lens, void matter, quantum core) goes away |
| 031, [docs#184](https://github.com/Arffornia/docs/pull/184) | Card M9, component C22, silicon and wafer |
| `machines.json` | One detector and one station |
