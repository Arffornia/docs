# Progression graph generator (deterministic part)

| | |
|---|---|
| **Status** | Phase 3 of initiative [#28](https://github.com/Arffornia/docs/issues/28), first version, for Brian's review |
| **Input** | The compact recipe graph of [`recipe_graph.py compact`](https://github.com/Arffornia/docs/blob/main/scripts/recipe_graph.py), built from the dump of [Mods#59](https://github.com/Arffornia/Arffornia_Mods/pull/59) |
| **Output** | A draft snapshot that follows [`progression-model.schema.json`](progression-model.schema.json), its editor checks, a report and the [excluded or partial mods](excluded-mods.md) register |
| **Tool** | [`scripts/progression_gen.py`](https://github.com/Arffornia/docs/blob/main/scripts/progression_gen.py), `make progression-generate DUMP=<dir>` (under 10 seconds) |

The generator proposes, for every mod of the pack, a graph of milestones placed on stages. It
follows the game design rules of [spec 017](spec.md): a mod is never unlocked whole, its milestones
spread over the stages by power, only keystones are gated, and each milestone is completed by a
delivery to the Space Elevator ([ADR 0017](../../decisions/0017-milestones-complete-in-the-space-elevator.md)).
It does not touch the live tree: it writes files. Brian decides what goes into a draft.

There is no AI in this part. Every step is a rule on the recipe graph, so the same dump and the same
parameters give the same bytes. The AI layer of #28 comes later, on top of this output.

## Decisions (Brian, 28 Nov 2026)

Each one is a parameter with this default, so playtests can move it.

| # | Rule | Parameter |
|---|---|---|
| 1 | Stage sizes follow a bell curve, 12/24/28/28/26/24/20/16/12/10/8. Brian is mixed (a flat wall gives freedom): playtests decide | `--stage-weights` |
| 1 | A spine per stage: the milestones of a graph on one stage form a chain | `--no-spine` turns it off |
| 1 | Stage 1 is a tutorial of about 6 milestones that Brian picks by hand (29 Nov), see below | `--tutorial <file>` |
| 2 | Noyau module counts are fixed, never scaled by team size | none |
| 3 | Load: about 3,000 items at stage 1, ×2.3 per stage, about 12 million at stage 11 (replaces Q6 of the [fix batch](fix-batch-2026-11.md)). Counts follow what each mod can mass-produce: easy early, huge AFK factories late, never absurd | `--load-base`, `--load-growth`, `--module-share` |
| 4 | Magic branch from stage 2: a mod tagged `magic` starts at `magic_from` (29 Nov: tags replace the magic or tech split) | `--magic-from`, `--tags` |
| 5 | A milestone delivers 1 or 2 Arffornia basics of its stage plus 1 intermediate of its own mod | `--basics`, `--basics-per-milestone` |
| | Never break a mod's own mechanics: altar, ritual and infusion recipes stay as they are | none |
| | A mod that does not fit is listed with its reason in the [register](excluded-mods.md), not forced in | `--exclude` |
| | Pacing is not linear: a design lint pass runs after the checks, with room for the rules of the pacing research | `--design-lint` |

## Decisions (Brian, 29 Nov 2026)

| # | Rule | Where |
|---|---|---|
| 1 | **Tags, not magic or tech.** Each mod has one or more tags: tech, magic, farming, food, storage, logistics, power, processing, automation, tools, mobility, combat, building, exploration, decoration. The magic tag keeps the magic branch rule. Each graph of the snapshot carries its mod's tags (`graphs[].tags`) for the viewer filters; `branch` stays, derived from the magic tag | [`mod-tags.json`](mod-tags.json), `--tags` |
| 2 | **Stage 1 tutorial picked by hand.** Stage 1 holds only these milestones, in file order: first power (Create water wheel), first automation (Create press, mixer, basin), first electricity (Mekanism heat generator), ore doubling (Mekanism enrichment chamber), first storage network (AE2 drive, 1k cell, terminal), green thumb (Mystical Agriculture infusion altar). The player sees the whole graph; only stage 1 is selectable at first | [`stage1-tutorial.json`](stage1-tutorial.json), `--tutorial` |
| 3 | **The 12 hand graphs are a checklist, not a base.** The generator builds every graph, then lists for each hand graph where each hand unlock went and why, what it adds, and which machines stay free | `--checklist` |
| | Open: cap at 60 keystones for mods with more than 80, 40 for the rest. The parameters exist, off by default; the Mekanism comparison decides | `--max-per-big-mod`, `--big-mod` |

The tutorial file names the unlocks of each milestone, a title per locale, what it teaches, and
optionally what it delivers. A milestone cannot deliver what its own unlocks make, so each one
delivers a product of the one before (an andesite alloy, a shaft, an iron sheet, osmium ingots,
osmium dust, inferium essence). The generator adds to a tutorial milestone the keystones its picks
need (the enrichment chamber brings the metallurgic infuser and the steel casing; the AE2 drive brings
the inscriber, the cores, the 1k cell component and fluix cable), and stops with an error when a pick
is not an assembled item or needs a pick of a later milestone. A tutorial pick ignores the magic
floor: the infusion altar of Mystical Agriculture (tagged farming and magic) sits on stage 1.

A mod missing from the tags file gets `magic` when it owns a ritual, altar or spell recipe type, else
no tag; the report lists the graphs without an entry.

## Algorithm

1. **Assembled items.** An item is a candidate when every recipe that makes it is an assembly
   (crafting table, 2x2 grid, smithing, Create mechanical crafting, IE blueprint). An item that any
   machine, altar or ritual produces (ingot, plate, processor, essence, infused item) is never a
   candidate: gating the machine gates its products, and the mod's own mechanics stay untouched.
   World resources, grown essences, block drops, creative items, material storage blocks, building
   variants (stairs, slabs, bricks...), vanilla, the Arffornia hub and decorative or world-generation
   mods (Chipped, Rechiseled, Productive Trees, Biomes O' Plenty...) are never candidates.
2. **Keystones.** A candidate is a keystone when at least one of these holds:

   | Reason | Rule |
   |---|---|
   | `machine` | It is the machine of a recipe type (Mekanism enrichment chamber, AE2 inscriber) |
   | `builds:<mod>` | It is a single-item ingredient of a machine or block of **another** mod |
   | `shared:<n>` | It is a single-item ingredient of at least `shared_min` blocks of its own mod (casings, cores) |
   | `tier` | It is a step above the first of a tier ladder: advanced, elite, ultimate, 4k, 16k, tier 2, mk3... |

   At most `max_per_mod` keystones per mod are kept (`max_per_big_mod` for a mod with more than
   `big_mod` candidates, when set), machines first, then the ones that build the most blocks, then
   by item id. Tutorial picks are always kept.
3. **Gating.** Every original recipe of a keystone is banned, and a Crafter recipe with the
   ingredients of its shallowest original recipe replaces it (`gate_mode: machine`, as in the hand
   tree). A keystone that the gating makes unreachable is dropped.
4. **Scores.** On the gated pack, with every recipe enabled, a shortest-route search gives each item
   its **depth** (recipe steps on its shallowest route) and the keystones that route goes through.
   For each keystone: `needs` (keystones on its route), `reach` (items whose route goes through it),
   `tier` (from its name) and
   `power = depth + weight_tier × tier + weight_reach × log2(1 + reach)`.
5. **Stages.** The tutorial picks and the keystones they need go to stage 1; the other keystones are
   ranked by power and cut along the stage weights, stage 1 excluded when there is a tutorial. A
   keystone of a mod tagged magic is moved to `magic_from` at the earliest. Then a keystone is moved later until it is never
   before a keystone it needs, and never before a lower tier of its own family
   (`basic_energy_cube` ≤ `advanced_energy_cube` ≤ ...): a strong step never moves earlier.
6. **Milestones.** The tutorial file gives the milestones of the tutorial graph, in its order.
   Elsewhere, keystones of one mod, one stage and one dependency layer form a milestone,
   at most `max_unlocks` per milestone. A milestone requires the milestones that unlock what its
   keystones need, in any graph, plus the previous milestone of its graph on the same stage (the
   spine), reduced to the direct links. Every link points to an earlier layer or an earlier spine
   step, so the graph has no cycle by construction.
7. **Deliveries.** A milestone asks for `basics_per_milestone` Arffornia basics of its stage, taken in
   turn from the `--basics` list, plus one intermediate of its own mod: an ungated item its
   prerequisites let the player make, an ingredient of its unlocks first. The stage load
   `load_base × load_growth^(stage − 1)` is split between the Noyau module (`module_share`, only when
   the stage has basics) and the deliveries, by weight: 1 for an item a machine can mass-produce,
   0.25 for an assembled item, 0.02 for an item made only by a ritual, altar or other hand step,
   which is also capped at 16 (catalyst). Counts are rounded to two significant digits.
8. **Checks.** The proposal goes through [`progression_check.py`](completability.md#editor-checks-spec-019):
   the lint of spec 017 (cycles, backward links, unknown links) and the completability check
   (every milestone deliverable with the stages open at that point, unlocks usable right after,
   leaks, never craftable items, stage thresholds). The tool exits 1 on any error, leak, missing
   link, unusable unlock, milestone without delivery or stage below its threshold.
9. **Design lint.** Rules on the shape of the proposal, reported as warnings. Built in:
   `flat_effort`, three stages in a row whose median depth moves less than 10 %, and `graph_share`
   (design rule P1), one graph holding more than `1 - threshold` of a stage's milestones. A Python file
   passed with `--design-lint` adds its own `rules(model) -> list[finding]`; the lints of the
   [design rules](design-rules.md) plug in there.

## Design thresholds (Brian, 28 Nov 2026, docs#81)

Defaults of the design lints, written in the `thresholds` block of the `--design` file. Only the
catalyst cap and `graph_share` act today; the others wait for effort in minutes and the lints.

| Threshold | Default | Used by |
|---|---|---|
| Curve, hours per stage | 1.5, 4, 7, 5, 8, 10, 7, 10, 12, 8, 14 | C1 to C3 |
| One graph per stage | at most `1 - threshold` of its milestones | P1, `graph_share` (built in) |
| Hand work share | none at stage 1, 50 % at 2, 30 % at 3, 15 % at 4 to 6, 5 % from 7 | H1 |
| AFK time per module | 72 h at the reference factory; only aberrant values (two weeks) are rejected, since team size and chunk loaders vary | D2 |
| Rituals, bosses, colonies | small catalysts only: at most 16 per delivery line, 1 per 64 components | D4: the generator caps every item made only by a ritual, altar or other hand step at 16 |

## Inputs for the design rules

The lints of [design-rules.md](design-rules.md) need fields the snapshot schema does not have yet.
The website validates an import against its vendored copy of the schema, which rejects unknown
properties, so the generator writes them to sidecar files until the schema gains them as optional
fields (a docs PR, then a website vendor refresh). The snapshot's `effort` stays null: it means
minutes, which the generator does not estimate yet; the recipe depth is in `power.depth`.

| Field | File | Set by the generator |
|---|---|---|
| `shape` | `--design` (`arffornia.progression-design/1`), per milestone | `tutorial` for the tutorial graph, `capstone` for the last spine step of a graph with 3 or more milestones on a stage, `ritual` when a machine runs an altar, ritual or infusion type, `power` or `new_machine` for machines, `tier_up` for tier steps, `logistics` for storage and transport parts, else `new_chain` |
| `teaches` | same | The recipe types of the machines it unlocks, e.g. `mekanism:enriching`; empty for parts |
| `reason` | same | One templated sentence, e.g. "First Enrichment Chamber: new mekanism:enriching recipes." |
| `gives` | same | `automation` for machines, `power` and `storage` from item names, `throughput` for tier steps, `new_item` for parts |
| `effort` in minutes | same, `effort_minutes` | null |
| `intensity` | same, per stage | The plan of design rules C1 for 11 stages (normal, normal, peak, relief, normal, peak, relief, normal, peak, relief, peak); null for another stage count |
| Throughput register | `--throughput` (`arffornia.progression-throughput/1`) | Items per minute of one machine for every item a machine recipe makes: from the processing time the dump states (Create, vanilla, Oritech, IE, ID, XyCraft, Mekanism...), else 200 ticks; null for crafting and hand steps; `overrides` empty |

On the sample run: 16,802 items in the register, 3,200 with a rate from the dump, 4,454 with the
default, 9,148 crafted or hand-made. Shapes: 149 `tier_up`, 60 `new_chain`, 48 `new_machine`,
27 `capstone`, 16 `logistics`, 6 `tutorial`, 5 `ritual`, 2 `power`. The `kind` the design pass names
is this `shape`; the fit class of each mod is the [register](excluded-mods.md) for now.

## Parameters

| Flag | Default | Meaning |
|---|---|---|
| `--stage-weights` | 12,24,28,28,26,24,20,16,12,10,8 | Relative share of keystones per stage; their count is the number of stages |
| `--tutorial` | none | Stage 1 tutorial file (`arffornia.progression-tutorial/1`); without it stage 1 is cut by power like the others |
| `--tags` | none | Mod tags file (`arffornia.progression-mod-tags/1`) |
| `--no-spine` | off | Do not chain the milestones of a graph within a stage |
| `--magic-from` | 2 | First stage of a magic graph |
| `--max-unlocks` | 4 | Keystones per milestone outside the tutorial (the hand tree averages 3.6) |
| `--shared-min` | 3 | Own-mod blocks a part must build to count as `shared` |
| `--max-per-mod` | 40 | Keystones kept per mod |
| `--max-per-big-mod`, `--big-mod` | 0 (off), 80 | Keystones kept per mod with more than `big_mod` candidates |
| `--weight-tier`, `--weight-reach` | 3.0, 0.5 | Weights of the power score |
| `--load-base`, `--load-growth` | 3000, 2.3 | Items delivered on stage 1, growth per stage |
| `--module-share` | 0.5 | Share of the stage load that goes to the Noyau module |
| `--basics` | none | JSON `{"<stage>": ["arffornia:<item>", ...]}`: the Arffornia basics of each stage |
| `--basics-per-milestone` | 2 | Basics in each milestone's delivery |
| `--exclude` | none | Namespaces that get no graph, comma-separated |
| `--compare`, `--design-lint`, `--register` | none | Hand tree to compare with, extra design rules, register page to write |
| `--checklist` | none | With `--compare`: JSON of each hand graph against the proposal (status, stage, reason of every hand unlock; added keystones; free machines), Markdown next to it |
| `--design`, `--throughput` | none | Sidecar files for the design rules (below) |

## Sample run (29 Nov 2026)

Same dump and defaults, with the tags and tutorial files, `make progression-generate DUMP=<dir>`,
10 seconds: 63 mods with a graph (8 tagged magic) plus the tutorial, 619 keystones, 324 milestones,
324 ok badges, verdict clean. Stage 1 holds the 6 tutorial milestones (18 keystones: 11 picks and 7
they need). `make progression-check DUMP=<dir> MODEL=/tmp/arffornia-proposal.json`: 324 of 324
completable, 0 leaks, 0 never craftable. With `GEN_ARGS="--max-per-big-mod 60"`, only Mekanism (97
candidates) changes: 639 keystones, 331 milestones, verdict clean.

The checklist of the hand graphs (`/tmp/arffornia-checklist.md`). Create, Pneumatic Tool and EnderIO
have no unlock in the hand tree.

| Hand graph | Mods | Hand milestones | Generated milestones | Kept | Moved | Dropped | Added | Machines left free |
|---|---|---|---|---|---|---|---|---|
| Green thumb | mysticalagriculture | 24 | 8 | 1 | 3 | 103 | 7 | 0 |
| Mekanism | mekanism, mekanism_lasers, mekanism_turrets, mekanismadditions, mekanismgenerators | 32 | 30 | 5 | 26 | 121 | 22 | 1 |
| Industrial Foregoing | industrialforegoing | 14 | 4 | 0 | 4 | 45 | 2 | 0 |
| Refine Storage | refinedstorage, refinedstorage_mekanism_integration, refinedstorage_quartz_arsenal | 14 | 16 | 0 | 20 | 25 | 15 | 0 |
| Pneumatic Craft | pneumaticcraft | 21 | 10 | 1 | 8 | 49 | 7 | 1 |
| Create |  | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| AE2 | advanced_ae, ae2, ae2things, appflux, appmek, extendedae, megacells, refinedstorage | 33 | 66 | 11 | 82 | 68 | 54 | 1 |
| Oritech | oritech | 25 | 9 | 2 | 8 | 32 | 7 | 0 |
| Integrated Dynamic | integrateddynamics, integratedterminals, integratedtunnels | 18 | 5 | 0 | 5 | 50 | 1 | 0 |
| Pneumatic Tool |  | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Just Dire Things | justdirethings | 9 | 7 | 0 | 0 | 32 | 8 | 0 |
| EnderIO |  | 2 | 0 | 0 | 0 | 0 | 0 | 0 |

The snapshot schema gains an optional `tags` array on graphs. The website validates imports against
its vendored copy, which rejects unknown properties: refresh the vendored schema before importing a
proposal with tags.

## Sample run (28 Nov 2026)

Dump of 22 Nov 2026 (Provisioning `main`, 35,619 recipes, 29,495 items, 179 namespaces), default
parameters, no `--basics` (the pack has no Arffornia basics yet, see the questions),
`make progression-generate DUMP=<dir>`, 8 seconds.

| | Count |
|---|---|
| Mods with a graph | 60, 8 of them magic (Ars Nouveau, Ars Elemental, Occultism, Theurgy, Forbidden Arcanus, Iron's Spellbooks, Apothic Enchanting, Mystical Agriculture), plus the tutorial graph. The 11 mods of the hand tree's 12 graphs are all covered |
| Register | 116 mods without a graph, 10 with a partial one ([list](excluded-mods.md)) |
| Keystones gated | 615: 97 machines, 52 cross-mod parts, 149 shared parts, 348 tier steps (a keystone can have several reasons) |
| Milestones proposed | 313: 168 with one unlock, 55 with two, 28 with three, 57 with four, 5 tutorial milestones with five |
| Links | 302, of which 50 cross-graph (on 43 milestones) |
| Badges | 313 ok, 0 warning, 0 error |
| Not completable, missing links, unusable unlocks, leaks, never craftable, cycles, backward links | 0 each |
| Stages below their 80 % threshold | 0 |
| Design lint | 1 `flat_effort` (stages 1 to 3 share a median depth of 6); 6 `graph_share` on stages 9 to 11, where storage addons (MEGA Cells, Extra Storage, Applied Flux) and AE2 hold 4 to 7 of 11 to 18 milestones |
| Hand tree unlocks of the same mods that are keystones here | 176 of 675 (26 %) |

| Stage | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Target share of 313 | 6 (tutorial) | 33 | 38 | 38 | 36 | 33 | 27 | 22 | 16 | 14 | 11 |
| Milestones | 6 | 36 | 36 | 37 | 51 | 40 | 36 | 31 | 18 | 11 | 11 |
| Items delivered | 2,950 | 6,892 | 15,880 | 37,046 | 85,156 | 192,016 | 444,200 | 1,027,000 | 2,355,000 | 5,370,000 | 12,380,000 |

The weights cut keystones, not milestones, and the "never before what it needs" rule pushes some
later, so stage 5 is above its target and stage 9 below.

Largest graphs: AE2 18 milestones, Mekanism 16, Railcraft 15, Extreme Reactors 14, Applied Flux 14,
MEGA Cells 13. What the ladders look like:

| Graph | Stage: unlocks |
|---|---|
| Mekanism | 5 metallurgic infuser, basic energy cube · 6 enrichment chamber, purification chamber, chemical injection chamber, chemical crystallizer, advanced energy cube · 8 elite and ultimate energy cubes |
| AE2 | 2 energy acceptor · 3 charger · 4 inscriber · 6 formation core, pattern provider · 7 4k cells · 8 16k · 9 64k and 256k |
| Ars Nouveau | 2 magebloom fiber, spell prism · 4 imbuement chamber, scribes table · 5 sourcestone · 6 enchanting apparatus |

Why the recall against the hand tree is low: the hand tree also gates items that machines or altars
produce (100 Mystical Agriculture seeds made on the infusion altar), single parts that build nothing
(AE2 buses, armor pieces) and base tiers. The rules above leave them free on purpose; the cell
ladder, the Mekanism machines and the energy tiers match.

## Limits

- **Completable means consistent with the check's model of the pack.** Loot, mob drops, trades,
  rituals and multiblock formation are not recipes ([completability rules](completability.md#rules)).
- **No Arffornia basics yet.** The pack has 8 Arffornia items (crafter, Space Elevator, smelter
  parts), none of the spec 003 part families or the components of the
  [Noyau draft](personas-and-playthroughs.md#noyau-modules-and-components-for-stages-1-to-3)
  (Drive Core, Osmium Lattice, Charged Lens...). Without `--basics`, a milestone delivers only its
  mod intermediate and the Noyau modules stay empty.
- **Power is a proxy.** Depth, reach and tier words stand for the FE/t, ore multiplier, throughput
  and mobility of #28: the dump has no such numbers. The four Mekanism ore machines land on the same
  stage; mods with no tier words get no ladder.
- **The tutorial is a hand list.** A pick needs the keystones on its shortest route; another route
  could need fewer.
- **Shallowest route only.** Links follow one route per item. A route through another mod's machine
  adds a cross-graph link (the Mekanism enrichment chamber requires the Oritech centrifuge) that
  another route would avoid. The check stays clean; Brian may drop such a link and rerun.
- **Delivery counts are a split of the load**, not a throughput model: an item at stage 11 can ask
  for a million units of one intermediate. Producibility is known only from recipe types.
- **Crafter recipes are shapeless counts** of the original ingredients (the compact graph keeps no
  pattern), and a tag ingredient is kept only when a pack tag has exactly its members.
- **No descriptions or layout.** Stages are named `Stage N`; titles come from item ids.

## How Brian reviews a proposal

1. Run `make progression-generate DUMP=<dir>` and read `/tmp/arffornia-proposal.md`: verdict,
   counts and load per stage, design lint, comparison with the hand tree. The register is in
   `/tmp/arffornia-excluded-mods.md`; copy it over [excluded-mods.md](excluded-mods.md) when it changes.
2. Open `/tmp/arffornia-proposal.json` in the website editor with **Import**, on a local or preview
   website only. Import writes the current draft, and until the mod and the launcher leave the old
   routes those tables are live for them (`DraftWriter`), so never import it on staging or prod
   before deciding. The editor shows the badges of `/tmp/arffornia-proposal-checks.json`.
3. Per graph, check the stages of the machines and ladders, the cross-graph links and the items to
   deliver. A wrong keystone: add its namespace to `--exclude`, or note it for the exclusion lists.
4. Rerun with other parameters until the shape is right; every run is checked again.
5. Keep what you like by copying graphs into your own draft: the hand tree is not replaced. The AI
   layer of #28 will do this merge, keeping your graphs and extending them with the generated ones.

## Questions for Brian

1. Arffornia basics: use the components of the Noyau draft (stage 1 Drive Core, Osmium Lattice,
   Charged Lens) as `--basics` once the mod registers them, or placeholders before that?
2. Answered 29 Nov: tags instead of magic or tech; Mystical Agriculture is tagged farming and magic.
3. Mekanism has 97 keystones and keeps 40: cap at 60 for mods with more than 80? Pending, after the
   Mekanism comparison (hand graph against cap 40 and cap 60).
4. Answered 29 Nov: Brian picks the stage 1 tutorial by hand, in `stage1-tutorial.json`.
5. Answered 29 Nov: no merge; generate everything and compare with the hand graphs (`--checklist`).
