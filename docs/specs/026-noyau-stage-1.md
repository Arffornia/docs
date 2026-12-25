# 026 · Noyau modules and Arffornia assembly chains: stage 1

| | |
|---|---|
| **Status** | Implemented as of 2026-12-24. The module is delivered through the quay ports: there is no separate Noyau port block. Accepted. The owner answered all six questions on 2026-12-05 (see Decisions at the end) |
| **Milestone** | M3 · Gameplay foundations |
| **Repos** | Arffornia_Mods (machine recipes for the parts), docs (generator, basics file, tutorial file), Arffornia_Website (none: module events exist) |
| **Related** | Planning item [docs#70](https://github.com/Arffornia/docs/issues/70) · Initiative [#27](https://github.com/Arffornia/docs/issues/27) · [017](017-progression-model/spec.md) (stages, rules 6 and 8, D4) · [generator](017-progression-model/generator.md) · [stage 1 tutorial file](017-progression-model/stage1-tutorial.json) · [Noyau draft](017-progression-model/personas-and-playthroughs.md#noyau-modules-and-components-for-stages-1-to-3) · [fix batch Q4, Q5, Q7](017-progression-model/fix-batch-2026-11.md) · [design rules](017-progression-model/design-rules.md) · Mods [#107](https://github.com/Arffornia/Arffornia_Mods/pull/107) (the 16 components) · Space Elevator redesign, spec 025 ([docs#104](https://github.com/Arffornia/docs/pull/104)) |

## Summary

The direction is decided (#27, Mods#16): no points and no currency. A stage costs specific
Arffornia items made by assembly chains whose recipes take inputs from several mods. Only keystones
are gated. A stage passes at about 80 % of its milestones plus its **Noyau module**.

Mods#107 shipped the items: three basic parts per stage and one flagship per stage, crafting-table
recipes only. The generator uses the basics, but not the flagships, and its stage 1 numbers are far
above the 1.5-hour target of the design curve. This spec fixes stage 1:

1. **The module asks for the flagship only**: 32 **Seed Cores** for stage 1. Milestones ask for the
   basic parts.
2. **A ramp inside stage 1**: the first milestone asks for 4 Drive Cores and 32 andesite alloy, about
   10 minutes; the last ones ask for 16 of two parts.
3. **An assembly chain through the tutorial's own machines**: each basic part keeps its hand recipe
   and gains a machine recipe in Create, Mekanism or AE2 that costs about 20 % less. The Seed Core is
   assembled at the crafting table or the Fabricator of spec 025.
4. **A clear unit for the load rule**: count the pack items an Arffornia part consumes, and size
   stage 1 by time as the tutorial stage.

Stage 1 then costs about **1,300 pack items** (about 75 minutes for a newcomer) instead of about
**8,500** today (several hours).

## Goals

- Respect the decided direction: no points, specific Arffornia items, chains across several mods,
  gate only keystones, about 80 % of milestones plus the module.
- Stage 1 fits the curve: 1.5 hours for the reference player (design rules C, docs#81).
- Every part is makeable from a fresh world. Every input of another mod stays ungated (the rule
  found in Mods#107: a gated input breaks the completability of the milestones that ask for it).
- The chain teaches the stage 1 machines by using them: press and mixer, metallurgic infuser,
  inscriber.
- Automation pays: the machine route is cheaper and can be fed by belts and pipes.
- Module counts are fixed, never scaled by team size (generator decision 2).
- Ground it in the real data: the six milestones of `stage1-tutorial.json`, the parts of Mods#107,
  the generator output of 29 Nov 2026.

## Non-goals

- Final numbers for stages 2 to 11. The generator computes them once Q2 sets the unit; a sketch of
  stages 2 and 3 is below.
- New Arffornia production machines (spec 003 Constructor, Assembler). Stage 1 uses the pack's
  machines.
- The delivery block. The Noyau port is spec 025.
- A production ledger for unloaded chunks: still shelved (#27).

## Stage 1 today (real data)

Six milestones, from [`stage1-tutorial.json`](017-progression-model/stage1-tutorial.json). The
generator run of 29 Nov 2026 (`make progression-generate` with [`basics.json`](017-progression-model/basics.json))
gives them these deliveries. Every milestone is completable (356 of 356).

This table is the run of 29 Nov. [Spec 028](028-first-arffornia-materials.md) has changed the file since
(Mods#208): 7 milestones. First power unlocks the Create hand crank, and a new Water power milestone unlocks the
water wheel. The basin and the infusion pedestal are no longer locked. With the counts below plus Water power
(20 pack items), all 7 milestones and the module sum to 1,337 pack items.

| # | Milestone | Unlocks | Delivers today |
|---|---|---|---|
| 1 | First power | Create water wheel | 47 Drive Core, 47 Osmium Lattice, 190 andesite alloy |
| 2 | First automation | Create press, mixer, basin | 47 Osmium Lattice, 47 Charged Lens, 1 shaft |
| 3 | First electricity | Mekanism heat generator | 47 Charged Lens, 47 Drive Core, 190 iron sheets |
| 4 | Ore doubling | Mekanism enrichment chamber, with its infuser and steel casing | 47 Drive Core, 47 Osmium Lattice, 190 osmium ingots |
| 5 | First storage network | AE2 drive, 1k cell, terminal, with the inscriber, cores and cable | 47 Osmium Lattice, 47 Charged Lens, 190 osmium dust |
| 6 | Green thumb | Mystical Agriculture infusion altar and pedestal | 47 Charged Lens, 47 Drive Core, 190 inferium essence |
| | **Noyau module** | opens stage 2 | **500 Drive Core, 500 Osmium Lattice, 500 Charged Lens** |

The parts (Mods#107, crafting table, shapeless):

| Part | Recipe | Pack items per part |
|---|---|---|
| Drive Core | 2 `create:andesite_alloy` + 1 iron plate (`create:iron_sheet` or `immersiveengineering:plate_iron`) | 3 |
| Osmium Lattice | 2 `mekanism:ingot_osmium` + 1 redstone + 1 iron plate | 4 |
| Charged Lens | 1 `ae2:certus_quartz_crystal` or `mysticalagriculture:prosperity_shard` + 1 redstone + 2 glass | 4 |
| **Seed Core** (flagship) | 2 Drive Core + 2 Osmium Lattice + 1 Charged Lens | 18 |

**What that costs.** A *pack item* is an item of another mod or of vanilla that an Arffornia recipe
consumes, counted down through every Arffornia part. The module alone is about 5,500 pack items:
about 1,200 iron ingots, 1,000 osmium ingots and 1,000 redstone, so roughly 1,300 ores even with ore
doubling. Milestones add about 3,000. A newcomer mining about 4 ores a minute needs well over 5 hours
for stage 1, against 1.5 hours on the curve. The first milestone alone asks for 94 osmium ingots
before the player has any machine.

Two causes:

- The generator's load counts a delivered Arffornia part as 1 item, while one part hides 3 or 4
  pack items, and a Seed Core 18.
- The flagships exist but no module asks for them.

## Player experience

The tour ends. The player crafts a Space Elevator (spec 025, about 5 minutes) and targets **First
power**: 4 Drive Cores and 32 andesite alloy. They make an Immersive Engineering hammer, flatten
four iron ingots into plates, mix andesite alloy by hand, and craft four Drive Cores. First launch,
about 10 minutes after the Elevator.

Each next milestone asks a bit more and unlocks the machine that makes the next part faster. The
press and mixer turn andesite alloy and iron sheets into Drive Cores in a basin. The heat generator
powers the metallurgic infuser, which fuses osmium with carbon into lattices. The inscriber presses
lenses. By milestone 5 the player has three small lines, one per part, the first moment where
Create, Mekanism and AE2 meet on a belt.

At five of six milestones the stage band asks for the Noyau module: **32 Seed Cores**. The player
routes the three lines into a Fabricator, sets it to Seed Core, and runs its output into the
Elevator's Noyau port. When the 32nd core arrives, the mast gains its second section and stage 2
opens for the team.

## Design

### Rules for every stage

| # | Rule |
|---|---|
| N1 | A stage has a few **basic parts** and one **flagship** made from them. Milestones of the stage ask for basic parts; the Noyau module asks for the flagship only (Q1) |
| N2 | Each part recipe takes inputs from at least two mods along its chain, never an item that any milestone gates (Mods#107 rule), and preferably the products of the stage's own machines, so the chain teaches them |
| N3 | Each basic part has a **hand recipe** (crafting table) and a **machine recipe** in a pack mod's machine that costs about 20 % fewer pack items (Q4). The hand recipe keeps every part makeable from a fresh world, so completability never depends on the machine route |
| N4 | The flagship is assembled at the crafting table or the Fabricator (spec 025), so it can be automated before Create's mechanical crafter and AE2's pattern provider, both on stage 4 |
| N5 | The load rule counts **pack items**: the vanilla or other-mod items consumed by all the Arffornia recipes behind a part (Q2) |
| N6 | Module counts are fixed for solo players and teams |
| N7 | The graph tool proves the flagship craftable at its stage and not before (017 rule 8) |
| N8 | A magic variant replaces one input of one part, never adds a second module (017 D4). Stage 1: the Charged Lens takes a prosperity shard instead of certus (shipped) |

### The stage 1 chain

```mermaid
flowchart LR
  subgraph raw[World]
    AND[andesite]:::w
    IRON[iron ore]:::w
    OSM[osmium ore]:::w
    RED[redstone]:::w
    COAL[coal or charcoal]:::w
    CERT[certus quartz<br/>or prosperity shard]:::w
    SAND[sand]:::w
  end
  IRON -->|furnace, or Mekanism<br/>enrichment chamber x2| ING[iron ingots]
  OSM -->|furnace, or enrichment<br/>chamber x2| OSI[osmium ingots]
  ING -->|Create press<br/>or IE hammer| SHEET[iron sheets]
  AND -->|hand or Create mixer| ALLOY[andesite alloy]
  SAND --> GLASS[glass]
  ALLOY --> DC
  SHEET --> DC
  OSI --> OL
  RED -->|by hand| OL
  COAL -->|by infuser| OL
  CERT --> CL
  GLASS --> CL
  RED --> CL
  DC[Drive Core<br/>Create mixer + basin]:::part
  OL[Osmium Lattice<br/>Mekanism metallurgic infuser]:::part
  CL[Charged Lens<br/>AE2 inscriber]:::part
  DC -->|2| SC
  OL -->|2| SC
  CL -->|1| SC
  SC[Seed Core<br/>crafting table or Fabricator]:::flag -->|32| NP[Space Elevator<br/>Noyau port]
  classDef part fill:#f59e0b,stroke:#b45309,color:#1c1917
  classDef flag fill:#c2622f,stroke:#7c2d12,color:#fff
  classDef w fill:#e7e5e4,stroke:#78716c,color:#1c1917
```

| Part | Hand recipe (shipped) | Machine recipe (new) | Machine, and the milestone that opens it | Pack items, hand / machine | Mods |
|---|---|---|---|---|---|
| Drive Core | 2 andesite alloy + 1 iron plate | `create:mixing`: 3 andesite alloy + 2 iron sheets → 2 Drive Core | Create mixer on a basin, milestone 2 | 3 / 2.5 | Create, IE (hammer plates), vanilla |
| Osmium Lattice | 2 osmium ingots + 1 redstone + 1 iron plate | `mekanism:metallurgic_infusing`: 2 osmium ingots + 10 mB carbon infusion (one coal, or half a charcoal) → 1; redstone until 2026-12-25, which Mekanism turns into basic control circuits | Metallurgic infuser, milestone 4, powered by the heat generator of milestone 3 | 4 / 3 | Mekanism, vanilla |
| Charged Lens | 1 certus + 1 redstone + 2 glass | `ae2:inscriber`, press mode: certus on top, glass in the middle, redstone at the bottom → 1 | Inscriber, milestone 5 | 4 / 3 | AE2 or Mystical Agriculture, vanilla |
| **Seed Core** | 2 Drive Core + 2 Osmium Lattice + 1 Charged Lens | the same, as a Fabricator recipe | crafting table, or the Fabricator (spec 025) | 18 / 14 | all of the above |

The new recipes are datagen in the mod, under `recipe/component/`, each with a `neoforge:mod_loaded`
condition, as Mods#107 does. The machines' own recipe types are used, so JEI, Ponder and the
recipe dump see them like any other recipe.

### Stage 1 numbers

| # | Milestone | Proposed delivery | Pack items |
|---|---|---|---|
| 1 | First power | 4 Drive Core + 32 andesite alloy | 44 |
| 2 | First automation | 8 Drive Core + 8 Osmium Lattice + 1 shaft | 57 |
| 3 | First electricity | 12 Osmium Lattice + 12 Charged Lens + 32 iron sheets | 128 |
| 4 | Ore doubling | 16 Drive Core + 16 Osmium Lattice + 64 osmium ingots | 176 |
| 5 | First storage network | 16 Osmium Lattice + 16 Charged Lens + 64 osmium dust | 192 |
| 6 | Green thumb | 16 Charged Lens + 16 Drive Core + 32 inferium essence | 144 |
| | **Noyau module** | **32 Seed Core** (64 Drive Core, 64 Osmium Lattice, 32 Charged Lens) | **576** by hand, 448 by machine |
| | **Stage 1** | 5 of 6 milestones (threshold 0.8, Q5) plus the module | **about 1,300** |

The intermediates keep the tutorial file's choices; only the counts change. Spec 028 adds a Water power
milestone after First power (16 tarred planks and 4 shafts, 20 pack items), not shown in this table.

What the module asks from the world: about 160 iron ingots, 130 osmium ingots, 100 redstone,
32 certus, 64 sand and 256 andesite. That is about 160 ores with ore doubling.

| Player | Module | Stage 1, all included | Estimate basis |
|---|---|---|---|
| Newcomer, hand mining, crafting table | 40 min | about 75 min | about 4 ores a minute, crafting by shift-click |
| Modded veteran, three small lines and a Fabricator | 15 min | about 40 min | lines from milestone 5 on |
| Team of four | 10 min | about 25 min | parallel mining; counts not scaled |

These are estimates from ore counts. The first stage 1 playtest measures them with the 023
telemetry, and Brian tunes the counts in the editor.

### Stages 2 and 3, sketch

With pack items as the unit (Q2), the generator's load rule gives these modules, with the shipped
flagships:

| Stage | Load (pack items) | Module half | Flagship | Pack items each | Module |
|---|---|---|---|---|---|
| 2 | 7,000 | 3,500 | Relay Core: 2 Polymer Plate, 2 Energy Lattice, 2 Machine Core Pack, 1 Growth Matrix, **1 crushed raw osmium** | 55 | about 63 Relay Cores |
| 3 | 16,000 | 8,000 | Matrix Core: Control Frame + Living Core + **1 osmium clump** | 45 | about 180 Matrix Cores |

**Decided by the owner on 2026-12-09** (status-page D4, not the 017 D4 of N8; [decision log](../decisions/log.md)). Mods#107 ships the Relay Core and the Matrix Core
from basic parts only, and every basic part takes only ungated inputs (N2), so both flagships are
makeable from a fresh world and fail N7 (`module_too_early`). The decision keeps both rules: from
stage 2 on, a flagship also takes one item that is not gated itself but that only a keystone machine
of its stage makes.

| Flagship | Added input | Only made by | Keystone of |
|---|---|---|---|
| Relay Core | 1 `create:crushed_raw_osmium` | Create crushing wheels | stage 2, `create/sand_paper` |
| Matrix Core | 1 `mekanism:clump_osmium` | Mekanism purification chamber | stage 3, `mekanism/purification_chamber` |

The basic parts and the milestones that ask for them do not change, so Mods#107's reason for N2
still holds: no milestone asks for an item it cannot reach. The flagship stays a crafting-table
recipe (N4). The mod ships these recipes since [Mods#201](https://github.com/Arffornia/Arffornia_Mods/pull/201).
N7 holds only while the generator keeps those machines on those stages; the check proves it on every
run against a dump that has them.

Stage 2 alone means about 1,000 part crafts. Without the Fabricator or another station with ports,
all of them are by hand until stage 4. That is the main reason this spec depends on Q3 of spec 025.
The stage 2 and 3 machine recipes follow rule N3 in a later spec, once stage 1 is played.

### Generator and data changes

| Change | File | Why |
|---|---|---|
| `basics.json` gains a flagship per stage: `{"1": {"basics": [...], "flagship": "arffornia:seed_core"}}`; the old list form stays readable | [`basics.json`](017-progression-model/basics.json), `scripts/progression_gen.py` | N1 |
| The module asks `load × module_share / pack_items(flagship)` flagships, rounded to two significant digits | `progression_gen.py` `modules()` | N5 |
| A basic part delivered by a milestone weighs its pack items in the load split, not 1 | `progression_gen.py` delivery split | N5 |
| The tutorial file may set `counts` per item and the parts to ask, per milestone | [`stage1-tutorial.json`](017-progression-model/stage1-tutorial.json), schema `arffornia.progression-tutorial/1` | the ramp |
| `--load-base` stays 3,000 for stages 2 and up; stage 1 takes the tutorial file's counts | generator parameters | Q2 |
| A lint `module_too_early`: the flagship of stage N must need a keystone of stage N | `progression_check.py` | N7 |
| Recipe overrides: `recipe_graph.py compact --recipes` replaces or adds dump recipes by id, to try recipes before the mod ships them (`RECIPES=<file>`, off by default) | `scripts/recipe_graph.py`, `Makefile` | N2 and N7 (D4) |

## Testing

| Check | How |
|---|---|
| Every new machine recipe makes its part from pack items | GameTest per recipe, in the style of `ComponentRecipeGameTests` (Mods#107), with the mods loaded |
| Hand recipes still work, magic variant included | the 20 existing GameTests |
| No input of a part is gated in the generated progression | `make progression-generate` verdict `clean`, `make progression-check`: 0 `missing_link` |
| The module of stage 1 is the flagship, and each stage's module needs a keystone of that stage | generator unit tests, new lint |
| Stage 1 counts match this page | snapshot test on the generated stage 1 |
| Time | first stage 1 playtest: first join to stage 2, per persona, from the 023 telemetry |

## Decisions

The owner answered every question below with option A on 2026-12-05. Terms used: a **milestone** is one goal of the progression graph, completed by delivering items in
the Space Elevator. A **stage** opens when about 80 % of the previous stage's milestones are done and
its **Noyau module** is delivered: a fixed batch of Arffornia items for the whole team. A **part** is
an Arffornia item made from other mods' items, such as the Drive Core. A **flagship** is the stage's
top part, made from its basic parts: the Seed Core at stage 1. A **pack item** is one item of
another mod or of vanilla that goes into a part, counted all the way down.

| # | Question | Options | Recommendation and main tradeoff | Answer |
|---|---|---|---|---|
| Q1 | What does the **Noyau module** ask for? | **A.** The flagship only: 32 Seed Cores. **B.** The three basic parts, as the generator does today. **C.** Both: some flagships and some basic parts | **A.** One clear goal and a real assembly chain, as Satisfactory's space elevator phases. It also gives the shipped Seed Core a use; today nothing asks for it. Tradeoff: one missing part blocks the whole module; the Elevator screen shows which one | **A**, owner 2026-12-05 |
| Q2 | What does the "**3,000 items at stage 1, ×2.3 per stage**" rule count, and how big is stage 1? | **A.** It counts pack items; stage 1 is sized by time as the tutorial stage (about 1,300 pack items); stages 2 and up follow the rule. **B.** It counts pack items, stage 1 included (3,000, about 80 Seed Cores, about 2.5 hours). **C.** It counts delivered items, one part counting 1, as the generator does today (about 8,500 pack items, over 5 hours) | **A.** Pack items are what costs time, and only A keeps stage 1 within the 1.5 hours of the curve. Tradeoff: stage 1 no longer follows the formula, so stage 2 is a bigger step, about 5 times stage 1 instead of 2.3 | **A**, owner 2026-12-05 |
| Q3 | How are **parts made**? | **A.** Hand recipe plus a cheaper machine recipe in the stage's mod machines: Create mixer, Mekanism infuser, AE2 inscriber. **B.** Hand only, as shipped. **C.** A new Arffornia machine for all parts, the Constructor of spec 003 | **A.** Uses and teaches the machines that stage 1 unlocks, and lets parts be automated from day one. B leaves stages 2 and 3 to thousands of hand crafts. C is more Arffornia identity but a new machine and model before the beta | **A**, owner 2026-12-05 |
| Q4 | Should the **machine route be cheaper** than hand crafting? | **A.** Yes, about 20 % fewer pack items. **B.** No, the same cost | **A.** A reason to build the line, like Satisfactory's alternate recipes. Tradeoff: two prices for one part to explain; JEI shows both | **A**, owner 2026-12-05 |
| Q5 | How many of the six stage 1 milestones are needed? | **A.** 5 of 6, the default 80 %. **B.** 6 of 6 | **A.** A player who dislikes farming can skip Green thumb and still learn the rest. B makes every player see all four mods | **A**, owner 2026-12-05 |
| Q6 | How big is the **first milestone**? | **A.** Small: 4 Drive Cores and 32 andesite alloy, one kind of part, about 10 minutes. **B.** The generator's rule: two kinds of parts in turn, 47 each | **A.** The first delivery comes minutes after the tour, the goal of spec 023. It needs the tutorial file to set counts per milestone. B asks for 94 osmium ingots before the player has any machine | **A**, owner 2026-12-05 |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Machine recipes for Drive Core, Osmium Lattice, Charged Lens; Seed Core as a Fabricator recipe | Mods | Datagen with mod conditions; one GameTest per recipe; recipe dump shows them | S |
| 2 | Flagship modules and pack-item load in the generator | docs | Unit tests; stage 1 module = 32 Seed Cores; stages 2 and 3 match the sketch within rounding | M |
| 3 | Per-milestone counts in the tutorial file | docs | Schema and generator accept `counts`; stage 1 deliveries match this page | S |
| 4 | Lint `module_too_early` | docs | Fails on a fixture whose module is craftable a stage early | S |
| 5 | Regenerate, check, publish the stage 1 draft to staging | docs, Website | Verdict `clean`; 0 `missing_link`; snapshot imported on staging | S |
| 6 | Guide chapter "Noyau module" in EN and FR, with the chain | Mods | Pages render with `RecipeFor` for each part and both routes | S |
| 7 | Stage 1 playtest and tuning | all | Times per persona recorded; counts updated in the editor | M |

Depends on spec 025 for the Noyau port and the Fabricator ([docs#104](https://github.com/Arffornia/docs/pull/104)).
Until then the module is delivered by hand in today's Elevator, and the Seed Core is made at the
crafting table.
