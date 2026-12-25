# Progression graph generator (deterministic part)

| | |
|---|---|
| **Status** | Phase 3 of initiative [#28](https://github.com/Arffornia/docs/issues/28), first version, for Brian's review |
| **Input** | The compact recipe graph of [`recipe_graph.py compact`](https://github.com/Arffornia/docs/blob/main/scripts/recipe_graph.py), built from the dump of [Mods#59](https://github.com/Arffornia/Arffornia_Mods/pull/59) |
| **Output** | A draft snapshot that follows [`progression-model.schema.json`](progression-model.schema.json), its editor checks, a report and the [excluded or partial mods](excluded-mods.md) register |
| **Tool** | [`scripts/progression_gen.py`](https://github.com/Arffornia/docs/blob/main/scripts/progression_gen.py), `make progression-generate DUMP=<dir>` (about a minute on the full pack) |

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
| 3 | Load: 3,000 × 2.3^(stage − 1) pack items, 6,900 at stage 2, about 12 million at stage 11 (replaces Q6 of the [fix batch](fix-batch-2026-11.md)). A pack item is an item of another mod or of vanilla that an Arffornia recipe consumes, counted down through every Arffornia part ([spec 026](../026-noyau-stage-1.md) Q2). Stage 1 is sized by time in the tutorial file instead, about 1,300. Counts follow what each mod can mass-produce: easy early, huge AFK factories late, never absurd | `--load-base`, `--load-growth`, `--module-share` |
| 4 | Magic branch from stage 2: a mod tagged `magic` starts at `magic_from` (29 Nov: tags replace the magic or tech split) | `--magic-from`, `--tags` |
| 5 | A milestone delivers 1 or 2 Arffornia basics of its stage plus 1 intermediate of its own mod; the Noyau module asks for the stage's flagship only (spec 026 Q1) | `--basics`, `--basics-per-milestone` |
| | Never break a mod's own mechanics: altar, ritual and infusion recipes stay as they are | none |
| | A mod that does not fit is listed with its reason in the [register](excluded-mods.md), not forced in | `--exclude` |
| | Pacing is not linear: a design lint pass runs after the checks, with room for the rules of the pacing research | `--design-lint` |

## Decisions (Brian, 29 Nov 2026)

| # | Rule | Where |
|---|---|---|
| 1 | **Tags, not magic or tech.** Each mod has one or more tags: tech, magic, farming, food, storage, logistics, power, processing, automation, tools, mobility, combat, building, exploration, decoration. The magic tag keeps the magic branch rule. Each graph of the snapshot carries its mod's tags (`graphs[].tags`) for the viewer filters; `branch` stays, derived from the magic tag | [`mod-tags.json`](mod-tags.json), `--tags` |
| 2 | **Stage 1 tutorial picked by hand.** Stage 1 holds only these milestones, in file order: first power (Create hand crank), water power (Create water wheel, spec 028), first automation (Create press, mixer), first electricity (Mekanism heat generator), ore doubling (Mekanism enrichment chamber), first storage network (AE2 drive, 1k cell, terminal), green thumb (Mystical Agriculture infusion altar). The player sees the whole graph; only stage 1 is selectable at first | [`stage1-tutorial.json`](stage1-tutorial.json), `--tutorial` |
| 3 | **The 12 hand graphs are a checklist, not a base.** The generator builds every graph, then lists for each hand graph where each hand unlock went and why, what it adds, and which machines stay free | `--checklist` |
| 4 | **Cap 60 for mods with more than 80 keystones, 40 for the rest**, after the Mekanism comparison. The cap counts units: a kin of tier ladders or a goal group is one unit, kept or cut whole | `--max-per-big-mod`, `--big-mod` |

## Fixes from the Mekanism comparison (29 Nov 2026)

Brian's hand Mekanism graph against the generated one showed five defects of the generator. All five are fixed:

| Defect | Fix | Lint |
|---|---|---|
| Tier ladders capped alphabetically: at cap 60, 2 of 9 elite factories kept; basic factories and cables never gated | Tier families: items of one mod with the same family name and two tiers or more. The first step is gated when the ladder has three tiers or more (`ladder_base`). Ladders ending with the same word are one kin (every factory, every tank); the cap keeps or cuts a kin whole, one tier of a kin shares a stage, and kins of one tier share milestones | none |
| Crusher on stage 4 although it needs only the tutorial's infuser and casing; Mekanism empty on stage 3 | Entry machines (tier 0, nothing to wait for after the mod opens) go on the mod's first stage, `max_unlocks` of them, the others on the next one. A gap inside a mod's span closes: the keystones after it move one stage earlier, or, when at most a quarter of the mod and no machine sits before it, those move later | `late_entry`, `stage_gap` |
| Up to 230,000 placed blocks asked in one line (17,000 laser turrets) | A placed block is asked in small counts outside the load split: a machine 1 to 4, another block 1 to 16, growing with the stage. The intermediate of a milestone is a material first. An item one machine makes below 1 per minute is a catalyst, 16 at most (design rules D4) | `placed_bulk` |
| Reactors, the SPS and endgame tools never gated | Goals: the key block of an endgame structure (`casing` or `controller` of a reactor, fission, fusion, SPS, turbine, boiler, induction matrix) and endgame equipment (jetpack, MekaSuit, Meka-Tool, atomic disassembler). A structure sits on the last stage of its mod; a goal group (the four MekaSuit pieces) is one milestone | none |
| Cap undecided | 60 for mods with more than 80 keystones, 40 for the rest, by default | none |

The tutorial file names the unlocks of each milestone, a title per locale, what it teaches, and
what it delivers: optional without counts, required with them (spec 026: `parts`, `deliver` and
`counts` together, delivering exactly those items, at least one). A milestone cannot deliver what its own unlocks make, so each one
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
   | `ladder_base` | It is the first step of a ladder of three tiers or more (basic factory, basic cable) |
   | `goal` | It is the key block of an endgame structure or endgame equipment (reactor casing, SPS casing, MekaSuit) |

   A **tier family** is the items of one mod with the same name once the tier words are removed
   (`basic_`, `advanced_`, `elite_`, `ultimate_smelting_factory`), with two tiers or more. Families
   ending with the same word form a **kin** (every `_factory`, every `_tank`). At most `max_per_mod`
   **units** per mod are kept (`max_per_big_mod`, default 60, for a mod with more than `big_mod`
   candidates): a kin or a goal group is one unit, any other keystone is its own. Units rank tutorial
   first, then machines, goals, the ones that build the most blocks, then by item id; the cap never
   splits a unit.
3. **Gating.** A keystone keeps every original recipe under its id, each wrapped by the mod's
   `arffornia:staged` milestone lock ([spec 001](../001-recipes-datapack.md), owner decisions of
   9 Dec 2026, [locked-recipes](../../exec-plans/active/locked-recipes.md) R1 to R4). The unlock is
   `gate_mode: crafting`, `recipes_to_ban` empty, `recipe` null, and one `recipes` entry per
   original: `{"id": <original id>, "body": {"type": "arffornia:staged", "gate":
   "arffornia:milestone/<key>", "title": <milestone title {en, fr}>, "recipe": <the dump's codec
   JSON, verbatim>}}`. The title is the curated name once the names file is applied. A player
   crafts the keystone once the milestone is done; a craft with no player (Create mechanical
   crafter, AE2) passes (R2). No unlock uses the Crafter Block, retired on 9 Dec 2026.
   A dump line the mod already ships inside its own lock (serializer `arffornia:staged`, the stage 1
   keystones of [spec 028](../028-first-arffornia-materials.md)) is read by `recipe_graph.py` as its
   inner recipe, so the wrapper carries that body and never a lock inside a lock. Its gate
   (`staged_gate`) is ignored here on purpose: the generator proposes the gates itself. The
   completability check applies it when no unlock wraps or bans the id and the dump says what the website
   pack changed (`pack` in `summary.json`) ([rules](completability.md#rules)).
   A dump taken with the website recipe pack loaded is read without that pack's changes.

   The lock wraps crafting recipes only and writes the inner recipe verbatim, so a candidate is a
   keystone only when every original is a `minecraft:crafting` recipe with codec JSON in the dump,
   whose inner type is not `kubejs:` and whose id sits under a namespace a mod owns (R4: KubeJS
   scripts and other datapacks add recipes such as `ftb:` and `dw20:` after or beside ours, so a
   wrapper at the same id would not hold). A KubeJS recipe written under a mod's own namespace with a
   vanilla type is not detected. The others are listed in the report ("Not keystones, as the milestone lock cannot wrap
   them") and the cap picks other units of their mod. An original that a keystone must keep for an
   owner rule gets a curated crafting-table recipe in [staged-equivalents.json](staged-equivalents.json)
   (`arffornia.staged-equivalents/1`: original id, reason, inner recipe): `recipe_graph.py compact
   --equivalents` writes it into the graph in place of the original (an id both overridden by
   `--recipes` and given an equivalent is refused), and the wrapper carries it at the original id, so
   the original route is gone. The report lists every equivalent used; for a model where no unlock
   wraps an equivalent, the completability check puts the original back (the graph keeps it as
   `equivalent_originals`, since the game then keeps it) and warns `unused_equivalent`. A graph compacted without `crafting_json` is refused.

   | Item (29 Nov 2026 dump) | Original | Outcome |
   |---|---|---|
   | `ironjetpacks:jetpack` | 13 recipes built in code by Cucumber's `DynamicRecipeManager` after the datapack recipes, no codec JSON | Not a keystone: a datapack ban never removed them, and a wrapper at the same id would duplicate the key and fail the recipe reload |
   | `immersiveengineering:component_iron`, `component_electronic`, `component_electronic_adv`, `electron_tube`, `light_bulb` | IE blueprint (engineer's workbench) | Not keystones; ungated, the IE machines that use them stay gated |
   | `refinedstorage:cable`, `exporter`, `importer` | One original each is a KubeJS cleaning recipe (`ftb:cleaning/refinedstorage/*`, Provisioning `15_ftb_colors.js`) | Not keystones; a Provisioning change that drops or re-ids those cleaning recipes would let them back |
   | `create:crushing_wheel` | Create mechanical crafting (5x5, mechanical crafter of stage 4) | Staged equivalent: 6 andesite alloy, 2 planks, 1 stone for 1 wheel. Without it the stage 2 Noyau module is not completable (the Relay Core's crushed raw osmium, decision docs#150) |

   A keystone that the gating makes unreachable is dropped.
4. **Scores.** On the gated pack, with every base recipe enabled (alternatives left out, spec 029), a
   shortest-route search gives each item its **depth** (recipe steps on its shallowest route) and the
   keystones that route goes through. With a tutorial, the search for `needs` runs a second time with
   what the tutorial opened as raw resources, so later routes go through it.
   For each keystone: `needs` (keystones on its route), `reach` (items whose route goes through it),
   `tier` (from its name) and
   `power = depth + weight_tier × tier + weight_reach × log2(1 + reach)`.
5. **Stages.** The tutorial picks go to stage 1 with the keystones they cannot do without, a machine of
   the pick's own mod first when both are on the picks' shallowest routes (the AE2 drive brings the
   charger and the inscriber, not another mod's crusher). A keystone the stage's flagship needs starts no
   later than that stage; the magic floor and the lower tiers of its family below can still move it later,
   and the module check then fails. The other keystones are
   ranked by power and cut along the stage weights, stage 1 excluded when there is a tutorial. A
   keystone of a mod tagged magic is moved to `magic_from` at the earliest. Then a keystone is moved later until it is never
   before a keystone it needs, and never before a lower tier of its own family
   (`basic_energy_cube` ≤ `advanced_energy_cube` ≤ ...). Pacing per mod follows:
   - **Entry machines first.** A tier 0 machine whose needs all sit on or before the stage its mod
     opens moves to that stage, the `max_unlocks` weakest of them, the others to the next stage.
   - **Late goals.** An endgame structure moves to the last stage of its mod's other keystones.
   - **Kin tiers together.** One tier of a kin sits on the latest stage of its members.
   - **No empty stage inside a mod.** The keystones after a gap move one stage earlier, a kin tier as
     a whole, never before what they need (2, 4, 5 becomes 2, 3, 4). When at most a quarter of the
     mod and no machine sits before the gap, those move later instead, never after what needs them,
     so a lone early part of a late mod (6, 10, 11) does not pull its late game early. Gap closing
     and the entry pull run a few rounds.
6. **Milestones.** The tutorial file gives the milestones of the tutorial graph, in its order.
   Elsewhere, keystones of one mod, one stage and one dependency layer form a milestone,
   at most `max_unlocks` per milestone. A kin tier is never split, and the kin tiers of one mod,
   stage and tier share milestones up to the size of the largest (the nine elite factories, then the
   elite cables together); a goal group is one milestone. Groups caught in a loop of needs are split. A milestone requires the milestones that unlock what its
   keystones need, in any graph, plus the previous milestone of its graph on the same stage (the
   spine), reduced to the direct links. Every such link points to an earlier layer or an earlier
   spine step. The links of step 7 are added only when they close no loop, so the graph has no cycle.
7. **Deliveries.** A milestone asks for `basics_per_milestone` Arffornia basics of its stage, taken in
   turn from the `--basics` list, and requires the milestones that open them; a basic behind its own
   unlocks, behind a milestone that waits for this one, or behind a later stage is passed over for the
   next one. It adds one intermediate of its own mod: an ungated item its
   prerequisites let the player make, a material (not a placed block) first, then an ingredient of
   its unlocks. With neither, it asks an item its direct prerequisites unlock. The stage load `load_base × load_growth^(stage − 1)`, in pack items, is split between
   the Noyau module (`module_share`, when the stage has basics or a flagship) and the material
   deliveries, by weight: 1 for an item a machine can mass-produce, 0.25 for an assembled item, 0.02
   for an item made only by a ritual, altar or other hand step, which is also capped at 16
   (catalyst). An item's count is its share divided by its pack items, so a Drive Core (3 pack items)
   is asked a third as often as an item of another mod with the same share. Pack items follow the
   hand recipe of each Arffornia part, the route every player has (spec 026 rule N3); the cheaper
   machine routes of Arffornia_Mods#179 open during the stage. The module asks
   `load × module_share / pack items of the flagship` flagships; stage 1 takes the module of the
   tutorial file. A tutorial milestone may name its `parts` and fix `counts`; a milestone with
   counts states both `parts` and `deliver` (either may be empty), delivers exactly those items, and
   gives each a whole count of at least 1, or the generator stops. Fixed counts stay and their pack items come off the stage's share first. Counts are
   rounded to two significant digits. A placed block stays out of the split and is asked in small counts that grow
   with the stage: a machine `round(4 × stage / stages)`, another block `round(16 × stage / stages)`,
   at least 1. An item whose best machine makes less than 1 per minute (throughput register) is a
   catalyst too, 16 at most (design rules D4).
8. **Checks.** The proposal goes through [`progression_check.py`](completability.md#editor-checks-spec-019):
   the lint of spec 017 (cycles, backward links, unknown links) and the completability check
   (every milestone deliverable with the stages open at that point, unlocks usable right after,
   leaks, never craftable items, stage thresholds, and each Noyau module makeable at its stage and
   not before: `module_too_early`, `module_not_completable`). The tool exits 1 on any error, leak, missing
   link, unusable unlock, milestone without delivery or stage below its threshold.
9. **Design lint.** Rules on the shape of the proposal, reported as warnings. Built in:
   `flat_effort`, three stages in a row whose median depth moves less than 10 %, and `graph_share`
   (design rule P1), one graph holding more than `1 - threshold` of a stage's milestones; `stage_gap`, a
   graph with no milestone on a stage inside its span; `late_entry`, an entry machine (tier 0, every
   keystone on its route, `power.needs`, and every prerequisite outside its own stage on or before the
   stage its graph opens) two stages or more after that stage; `placed_bulk`, a placed block asked above
   4 (machine) or 16 (other block). A Python file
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

## A pinned order

`--pin <file>` builds a hand-made order instead of proposing one. The first is the private demo,
[`slice-2026-12.json`](slice-2026-12.json): 43 milestones in four stages, from the [demo journey](../../game-design/demo/index.md).

| Field | Meaning |
|---|---|
| `mods` | Mods of the pack. A delivery or an unlock of another mod is refused |
| `free` | Items no milestone may lock |
| `stages` | In order: `module` (item to count) and `threshold`, 0.8 when absent |
| `milestones` | `key`, `stage`, `requires`, `deliver` (item to count), `unlocks`, `title` and `description` (`en`, `fr`). A tutorial milestone without them takes the texts of the tutorial file |

The generator changes nothing in it: no score, no placement, no count, so `power` is null and `source` is `manual`. It
adds the recipe locks, then runs the editor checks of a proposal, without the design and name lints. It stops on an
unknown field, milestone or unlock, an item opened twice, a free item locked and an unlock the milestone lock cannot
wrap. The checker reports cycles, links to a later stage, and deliveries that are unknown or behind a lock.

The texts of a pinned order live in its file, not in `milestone-names.json`: the same key can open other items in the
full tree (`ae2/energy_acceptor` opens the ME controller in the demo). Same limits as below: 28 characters for a name, 90 for
a line. `scripts/test_demo_order.py` checks both, in both languages; the tutorial lines, shared with the full tree, are exempt
from the 90.

`scripts/test_demo_order.py` compares the result with the tables of the demo journey, row by row, and plays it from an
empty world. To change the order, edit the page and the file in the same PR.

## Milestone names

[milestone-names.json](milestone-names.json) holds a `name`, `name_fr`, `description` and
`description_fr` per milestone, keyed by milestone key. The generator replaces the mechanical
title and sets the description from them; tutorial milestones keep the titles of the tutorial file.
Without an entry, a milestone's description is its tutorial `teaches` text, or none. It never lists
the unlocked items: the viewer shows them with their display names.

| Rule | Detail |
|---|---|
| Key | `<graph>/<slug of the lead unlock>`: the same dump and parameters give the same keys |
| Lead changes | An entry keyed by any other unlock of the milestone still applies, reported `name_rekeyed`; rename the key |
| Lint | In the report: `unnamed` (no entry), `name_stale` (entry matches nothing), `name_long` (over 28 characters), `description_long` (over 90) |
| Tone | Chill, friendly, factory pride; French written as French, not translated word for word; never claim a mechanic the unlocks do not have |

## Parameters

| Flag | Default | Meaning |
|---|---|---|
| `--stage-weights` | 12,24,28,28,26,24,20,16,12,10,8 | Relative share of keystones per stage; their count is the number of stages |
| `--tutorial` | none | Stage 1 tutorial file (`arffornia.progression-tutorial/1`); without it stage 1 is cut by power like the others |
| `--tags` | none | Mod tags file (`arffornia.progression-mod-tags/1`); its `names` give each graph the name players read, a mod missing there gets its id in title case |
| `--no-spine` | off | Do not chain the milestones of a graph within a stage |
| `--magic-from` | 2 | First stage of a magic graph |
| `--max-unlocks` | 4 | Keystones per milestone outside the tutorial (the hand tree averages 3.6) |
| `--shared-min` | 3 | Own-mod blocks a part must build to count as `shared` |
| `--max-per-mod` | 40 | Keystone units kept per mod |
| `--max-per-big-mod`, `--big-mod` | 60, 80 | Units kept per mod with more than `big_mod` candidates |
| `--weight-tier`, `--weight-reach` | 3.0, 0.5 | Weights of the power score |
| `--load-base`, `--load-growth` | 3000, 2.3 | Pack items delivered on stage 1 when the tutorial file does not size it, growth per stage |
| `--module-share` | 0.5 | Share of the stage load that goes to the Noyau module |
| `--basics` | none | JSON `{"<stage>": {"basics": ["arffornia:<item>", ...], "flagship": "arffornia:<item>"}}`: the Arffornia basics and flagship of each stage; the older `{"<stage>": [...]}` still reads, and its module splits over the basics. `make progression-generate` passes [basics.json](basics.json). A stage with no entry delivers only its mod intermediate |
| `--basics-per-milestone` | 2 | Basics in each milestone's delivery |
| `--exclude` | none | Namespaces that get no graph, comma-separated |
| `--compare`, `--design-lint`, `--register` | none | Hand tree to compare with, extra design rules, register page to write |
| `--checklist` | none | With `--compare`: JSON of each hand graph against the proposal (status, stage, reason of every hand unlock; added keystones; free machines), Markdown next to it |
| `--design`, `--throughput` | none | Sidecar files for the design rules (below) |
| `--names` | none | Curated names file (`arffornia.progression-names/1`); `make progression-generate` passes [milestone-names.json](milestone-names.json) |
| `--emit-029` | off | Writes the spec 029 fields: top-level `machines` and `components` (asked by a milestone or module, or consumed behind an unlock), `machines` per milestone, `categories` per graph (the tutorial graph loses its `mod_id`). Off until the website and launcher readers accept them |
| `--catalogue` | [machines.json](machines.json) | Machine catalogue (`arffornia.machine-catalogue/1`) |

## Cross-mod alternatives (spec 029)

`scripts/alternatives.py` reads the `routes` that `recipe_graph.py compact` keeps for every
`arffornia:machine` recipe (route, drive, process, roles) and prices them with the raw cost `R`.
`progression_check.py` and the generator call it whenever the graph has an alternative.

| Topic | Rule in the code |
|---|---|
| Pricing of counts | Pack items of a component skip its alternatives (X12): the base route sets the counts |
| Raw cost | Raw item or world resource 1 (1 per 1,000 mB), water, lava and drives 0, a made item its cheapest recipe less byproduct credits, per item, floored at 0. An item only ever made as a byproduct costs the floor (0.25). Cut at depth 8 or on a cycle (counts as raw). An Arffornia component inside another is priced on its own, so a price does not depend on the order of the questions. Multiplier recipes (more of a resource family out than in, Mystical Agriculture essence, Arffornia components aside) only in the cheap-filler price |
| Guards | A byproduct pays for at most half a craft (`CREDIT_CAP`), and a recipe with more than 4 outputs (a lossy read of sequenced assembly or loot) prices nothing. Without them, recycling and ore lines of the full pack credit each other around cycles until every price is 0 |
| Gain | `R_base / R_alt` of the component, inputs priced without alternatives. Extra currencies: mod items, mod-only tags, fluid tags no fluid of the pack matches, and a drive other than the firebox |
| Opening stage | First stage where the recipe, its drive and its controller are reachable with every milestone of that stage and earlier done; `first_milestone` is the milestone of that stage that opens it |
| Breadth | Per stage, `L_base` and `L_best` over the counts its milestones and module ask, components only and whole stage |
| `alt_loop` | Linear program (scipy) per strongly connected component holding an alternative. Only a loop the alternatives add is reported: the full pack already has loops of its own (AE2 sky stone and quartz blocks). On the safe side: an honest alternative that feeds on a loop the pack already has can be reported too; none is on the 22 Dec dump |
| CI | `make progression-alt-check`, part of `make check`: the 028 recipes and the E1 to E7 examples of spec 029 in [scripts/fixtures/029-alternatives](https://github.com/Arffornia/docs/tree/main/scripts/fixtures/029-alternatives) |
| Full-pack proof | `make progression-proof`, part of `make check`: compacts the 22 Dec 2026 dump (Arffornia_Mods f26e5c5; 35,820 recipes dumped, 33,257 kept by `compact`; `nopack`, 1.6 MB as [nopack.tar.xz](https://github.com/Arffornia/docs/tree/main/scripts/fixtures/pack-2026-12-22)), generates the tree and fails on any error of `recipe_graph.py check`, `progression_check.py` or `alternatives.py --model`. It then adds the spec 029 alternatives E1 to E7, and the Polymer Plate base the dump lacks (`scripts/fixtures/029-alternatives/pack-overlay.jsonl`), over the same pack; every other recipe stays the pack's own. It generates a second tree from that graph and checks it, so the base-only pass (`alt_only_route`) runs on a tree the generator built with alternatives present. The dump is checked against `SHA256SUMS` first. On that dump: 369 milestones, 369 ok, 30 machine routes, 0 error; with the examples 14 alternatives, 0 error. About 4 minutes. A failing step prints its report. To move it to a newer dump, replace the archive and its `SHA256SUMS` in the same PR as the code that needs it |

How the owner rules are held on the shipped pack:

| Rule | Held by |
|---|---|
| Machines are the real ones | Every catalogue controller must be in the full-pack dump (`machine_unmapped`, error), and a machine recipe whose machine is not in the catalogue fails the same lint. A controller must be makeable without alternatives by its catalogue stage (`machine_forces_mod`); the other mandatory blocks of a structure are not checked, since the dump does not list them. Every id in `decided_inputs` must be in the dump (`decided_input_unknown`, error). The committed dump is a snapshot: a machine renamed in the mod fails here only once the dump is refreshed. The list of machine types and their `drives` are copied by hand from Mods `MachineTypes` and the multiblock files (checked 2026-12-17); a Mods-side test (029 a4) or a machine export in the dump will replace the hand copy |
| No other mod's energy in a base recipe | Until the mod ships the `drive` recipe field (029 a4), a machine recipe runs on any drive its structure accepts, so the rule is held per machine: `machine_forces_mod` fails a machine that accepts neither the firebox nor FE, or that needs FE before FE is neutral. A machine's stage is the earliest stage its recipes open, else its catalogue stage; a machine with neither (today the Particle Injector) is reported as `machine_stage_unset` (info). A machine with no drive (Settling Tank, Accelerator Detector) is passive and needs no energy. FE is neutral at a stage only when generators of two mods run with every earlier stage done (measured on the 16 Dec dump: from stage 2). Once recipes carry `drive`, `base_needs_drive` fails a base recipe that asks for one |
| No mandatory alternative | `progression_check.py` runs the completability pass a second time without alternatives; a milestone, an unlock or a module that passes only with them, or a milestone that then needs a link it does not have, is `alt_only_route` (error). The seven alternatives the mod ships and the E1 to E7 examples both go through this pass |
| Proof on the real pack | `make progression-proof` above, in CI. The dump has item tags only: a fluid tag such as `#c:plantoil` (defined by IE and Create Crafts & Additions) looks empty to the checker and counts as a mod-only currency until the dump exports fluid tags. Not gated: `base_forces_mod` stays a warning. Spec 029 D11 (2026-12-21) made the Create shaft, the Create cogwheel and lead decided inputs of the stage 1 bases; 3 warnings remain on the 22 Dec dump: the spec 028 combos (`thermopile_constantan`, `crystal_detector_certus`, `crucible_steel_coke`), which ship without a `route` and so read as base recipes |

Lints in code: `alt_only_route`, `base_needs_drive`, `base_forces_mod`, `alt_handcraft`,
`alt_same_currency`, `alt_gain_band`, `alt_gain_tier`, `alt_gain_mismatch`, `alt_cheap_filler`,
`alt_speed`, `alt_random_output`, `alt_loop`, `alt_why_missing`, `alt_earlier_than_base`,
`alt_chain_gain`, `breadth_reward_band`, `breadth_stage_share`, `machine_unmapped`,
`machine_forces_mod`, `machine_process_mismatch`, `decided_input_unknown`, and from part b `ingredient_role_mismatch` and
`alt_crowded`. Not yet: `machine_single_category`, `category_no_component`, `alt_coverage`,
`alt_native_magic_agri` and the skip-one-mod report.

## Sample run (16 Dec 2026, fresh dump after the spec 028 stage 1 keystones)

Full-pack dedicated server (Provisioning server lock, 326 mods) with the mod of Arffornia_Mods `main`
at f9a94ae (after Mods#230, #232, #234 and #236), no website pack: 35,812 recipes, 29,596 items,
3,460 tags, `pack.loaded=false`. `make progression-generate DUMP=<dir>` then `make progression-check`
on docs `main` at 8bf26f5, against the dump of 16 Dec taken before those merges (the Mods#208 branch, also 35,812 recipes).

| | Before | After |
|---|---|---|
| Milestones, keystones | 370, 735 | 370, 735 |
| Completable with own prerequisites | 370 of 370 | 370 of 370 |
| Leaks, never craftable, unwrapped originals, mod locks | 0, 0, 0, 0 | 0, 0, 0, 0 |
| Pack items per stage, 1 to 11 | 1,337, 6,881, 16,052, 35,596, 84,594, 192,427, 437,836, 1,026,012, 2,320,000, 5,380,000, 12,540,000 | same |
| `progression:import-draft` | Errors 0 | Errors 0 |

No milestone moved stage or delivery. Five Refined Storage unlocks differ only in the order of
alternatives inside a recipe. The seven stage 1 keystone ids of spec 028 come out wrapped at their tutorial milestones. Six carry
the recipe the mod ships: the Water Wheel (tarred plank, bushed hub) at `tutorial/water_power`, the
mechanical press and mixer (steel gear) at `tutorial/first_automation`, the heat generator
(thermopile) at `tutorial/first_electricity`, the enrichment chamber (crusher jaw) at
`tutorial/ore_doubling` and the ME Drive (crystal detector) at `tutorial/first_storage`. The hand
crank keeps its original recipe, locked at `tutorial/first_power`.

On 16 Dec, website packs built before this run overrode those ids. Loaded on the same server, the
staging pack of 15 Dec wrote the six ids that have a new recipe with their old one, the Water Wheel
at `tutorial/first_power`. The production pack of that day banned the same six (`neoforge:false`).
The proposal of this run was published on staging as version 6, whose pack carries the new recipes.

## Sample run (9 Dec 2026, locked keystones, Crafter retired)

Dump of 29 Nov 2026 (35,636 recipes) with the flagship overrides of the run below (`RECIPES=<file>`),
default parameters, before (`main` at 496c658) and after the switch to wrapped originals.
`make progression-generate` then `make progression-check MODEL=/tmp/arffornia-proposal.json`.

| | Before (`machine`) | After (`crafting`) |
|---|---|---|
| Keystones, milestones | 744, 356 | 735, 366 |
| Unlocks by gate mode | 744 `machine` (744 Crafter recipes) | 735 `crafting`, 0 `machine` |
| Wrappers | 0 | 1,055 (610 shaped, 267 shapeless, 177 other crafting serializers, 1 staged equivalent), inner recipe equal to the dump's JSON |
| Completable with own prerequisites | 356 of 356 | 366 of 366 |
| Never craftable, leaks, unusable unlocks | 0, 0, 0 | 0, 0, 0 |
| `unwrapped_original`, `crafter_retired` | not checked | 0, 0 |
| Noyau modules | stages 1 to 3 ok | stages 1 to 3 ok |
| Curated names | 356 of 356 | 332 of 366 (34 `unnamed`, warnings) |

Verdict: clean, before and after. 229 of the 735 keystones moved one stage or two: scores now come
from the real originals, not from a Crafter recipe that needed the Crafter Block on every route. The
34 new milestone keys need curated names; until then their 54 wrappers carry an English title only. Without the crushing wheel equivalent the same run gives
`module_not_completable` on stage 2. On the dump of 22 Nov (35,619 recipes, before the Arffornia
components exist) both runs fail the same way on the missing basics (before 211 `not_completable`,
106 milestones; after 213, 107) with 0 never craftable, 0 `unwrapped_original` and 0
`crafter_retired` after.

## Sample run (9 Dec 2026, flagship recipe overrides, owner decision of 9 Dec 2026)

Same dump and parameters as the run below, with the Relay Core and Matrix Core recipes of
[Arffornia_Mods#201](https://github.com/Arffornia/Arffornia_Mods/pull/201) written as dump-format `recipes.jsonl` lines
(one recipe per line, keyed by `id`) and given to `compact --recipes` (`RECIPES=<file>`), since the dump
predates them. They add a crushed raw osmium to the Relay Core and
an osmium clump to the Matrix Core (spec 026, stages 2 and 3 sketch). Keystones and stages are
unchanged. A dump taken after Mods#201 should give the same result with no override (not run yet: no such dump
exists).

| | Count |
|---|---|
| Noyau modules, stages 1 to 3 | 32 Seed Cores, 63 Relay Cores (55 pack items each), 180 Matrix Cores (45) |
| Pack items, stages 1 to 3 | 1,317, 7,001, 16,045 |
| Badges ok / warning / error; completable | 356 / 0 / 0; 356 of 356 |
| Noyau modules | stages 1, 2 and 3 ok |

Verdict: clean.

## Sample run (9 Dec 2026, spec 026)

Same dump of 29 Nov 2026 (35,636 recipes; it predates the machine routes of Arffornia_Mods#179,
which do not change the counts since pack items follow the hand recipes), default parameters,
[basics.json](basics.json) with a flagship per stage and the [tutorial file](stage1-tutorial.json)
with the counts of spec 026. `make progression-generate DUMP=<dir>`, 14 seconds.

| | Count |
|---|---|
| Stage 1 deliveries | as spec 026: 44, 57, 128, 176, 192, 144 pack items per milestone |
| Noyau modules, stages 1 to 3 | 32 Seed Cores (576 pack items), 64 Relay Cores, 180 Matrix Cores |
| Pack items per stage, 1 to 11 | 1,317, 6,992, 15,865, 36,158, 83,807, 192,525, 442,640, 1,020,000, 2,316,013, 5,520,000, 12,540,000 |
| Badges ok / warning / error; completable; leaks; never craftable | 356 / 0 / 0; 356 of 356; 0; 0 |
| Noyau modules | stage 1 ok; stages 2 and 3 `module_too_early` |

Verdict: `module_too_early` on stages 2 and 3. Every part of Arffornia_Mods#107 takes only ungated
inputs (rule N2), so the Relay Core and the Matrix Core are makeable from a fresh world and need no
keystone of their stage (rule N7). The fix belongs to the mod or to the gating of the flagship
itself; stage 1 is not affected.

## Sample run (29 Nov 2026, with basics)

Dump of 29 Nov 2026 from a full-pack server with the 16 components of Arffornia_Mods#107 (35,636
recipes, 29,513 items), default parameters with [basics.json](basics.json): 11 basics for stages 1
to 3, none above. `make progression-generate DUMP=<dir>` then `make progression-check DUMP=<dir>
MODEL=/tmp/arffornia-proposal.json`, 10 seconds each.

| | Count |
|---|---|
| Mods with a graph | 63 (8 tagged magic) plus the tutorial; register: 116 without a graph, 7 partial |
| Keystones, milestones | 744, 356: 184 with one unlock, 73 with two, 32 with three, 55 with four, 12 tutorial milestones with more |
| Links | 355, of which 61 cross-graph (on 51 milestones) |
| Curated names | 356 of 356; 0 `unnamed`, `name_stale`, `name_rekeyed` |
| Badges ok / warning / error; completable; leaks; never craftable | 356 / 0 / 0; 356; 0; 0 |
| Design lint | 2 `flat_effort` (stages 1 to 3, 7 to 9), 8 `graph_share` (Mekanism on 7 to 9, storage addons on 10 and 11) |
| Hand tree unlocks of the same mods that are keystones here | 279 of 675 (41 %) |

Every milestone of stages 1 to 3 (106) delivers 2 basics plus its mod intermediate, the basics
taken in turn: Drive Core, Osmium Lattice and Charged Lens 4 times each on the 6 tutorial milestones;
the 4 basics of stage 2 and of stage 3 23 to 27 times each. Stages 4 to 11 (250 milestones) deliver
only their mod intermediate and the materials. Items delivered per stage, 1 to 11: 3,015, 6,893,
15,847, 36,158, 83,807, 192,525, 442,640, 1,020,000, 2,316,013, 5,520,000, 12,540,000. The
`arffornia` namespace now has 26 items, still excluded from graphs.

## Sample run (29 Nov 2026, Mekanism fixes)

Same dump, tags and tutorial, `make progression-generate DUMP=<dir>` then `make progression-check
DUMP=<dir> MODEL=/tmp/arffornia-proposal.json`, 9 seconds each. Before: `main` at 7933b8b (cap 40
for every mod; the cap 60 column is `GEN_ARGS="--max-per-big-mod 60"`). The design lint counts come
from the new lints run on each proposal.

| | Before, cap 40 | Before, cap 60 | After (defaults) |
|---|---|---|---|
| Milestones, keystones | 324, 619 | 331, 639 | 356, 744 |
| Badges ok / warning / error; completable; leaks; never craftable | 324 / 0 / 0; 324; 0; 0 | 331 / 0 / 0; 331; 0; 0 | 356 / 0 / 0; 356; 0; 0 |
| Ladders whose steps the cap splits | 7 | 21 | 0 |
| Ladders of three tiers or more with a free base | 41 | 41 | 0 |
| Mekanism elite factories, basic factories, cables gated | 0/9, 0/9, 0/20 | 2/9, 0/9, 5/20 | 9/9, 9/9, 20/20 |
| `late_entry`; Mekanism crusher stage | 5; 4 | 6; 4 | 0; 2 |
| `stage_gap`; Mekanism stages | 22; 2, 4 to 8 | 20; 2, 4 to 8 | 0; 2 to 9 |
| `placed_bulk`; largest placed-block line | 98; 230,000 | 105; 230,000 | 0; 13 |
| Goals gated (structures and equipment) | 0/20 | 0/20 | 20/20 |
| `graph_share`, `flat_effort` | 6, 1 | 6, 1 | 8, 2 |
| Mekanism graphs (5 mods): milestones, keystones | 28, 49 | 33, 69 | 55, 140 (hand graph: 32 milestones) |

Keystone reasons after: 97 machines, 54 cross-mod parts, 149 shared parts, 407 tier steps, 47 ladder
bases, 20 goals, 18 tutorial. Load per stage is unchanged (3,000 to 12.5 million): placed blocks left
the split and materials carry it. Still open: Mekanism holds a fifth to a quarter of stages 7 to 9
(`graph_share`), since its ladders are now gated whole, and its five graphs have 55 milestones against
32 in the hand graph.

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

The snapshot schema gains an optional `tags` array on graphs. The website vendors it since
Arffornia_Website#202, which stores the tags and shows them as filter chips in the viewer.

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
- **Basics stop at stage 3.** [basics.json](basics.json) lists the components of
  Arffornia_Mods#107 for stages 1 to 3. Stages 4 to 11 have none yet, so their milestones deliver
  only their mod intermediate; add a stage entry when the mod registers its components.
- **Power is a proxy.** Depth, reach and tier words stand for the FE/t, ore multiplier, throughput
  and mobility of #28: the dump has no such numbers. The four Mekanism ore machines land on the same
  stage; mods with no tier words get no ladder.
- **The tutorial is a hand list.** A pick needs the keystones on its shortest route; another route
  could need fewer.
- **Shallowest route only.** Links follow one route per item. A route through another mod's machine
  adds a cross-graph link (the Mekanism enrichment chamber requires the Oritech centrifuge) that
  another route would avoid. The check stays clean; Brian may drop such a link and rerun.
- **Delivery counts are a split of the load**, not a throughput model: a material at stage 11 can
  ask for a million units; only placed blocks and items below 1 per minute are bounded. Producibility is known only from recipe types.
- **The graph carries the codec JSON** of every crafting recipe (18,183 on the full pack), so the
  wrappers need no second input: the compact graph grows from 9.1 to 14.3 MB.
- **Staged equivalents are curated by hand**: one file, reviewed in a docs PR; the generator never
  invents a recipe.
- **No layout.** Stages are named `Stage N`. Milestone names come from the names file (below); a milestone without an entry falls back to `<lead item> and N more`.

## How Brian reviews a proposal

1. Run `make progression-generate DUMP=<dir>` and read `/tmp/arffornia-proposal.md`: verdict,
   counts and load per stage, design lint, comparison with the hand tree. The register is in
   `/tmp/arffornia-excluded-mods.md`; copy it over [excluded-mods.md](excluded-mods.md) when it changes.
2. Load `/tmp/arffornia-proposal.json` into the website editor's draft: **Import JSON** in
   `/admin/progression`, or `php artisan progression:import-draft /tmp/arffornia-proposal.json`
   (Arffornia_Website#202). Import only replaces the editor draft; the live tables, which the mod
   reads, change when an admin publishes from **Review and publish**. So import on staging is safe,
   publish is the decision. The editor shows the badges of `/tmp/arffornia-proposal-checks.json`.
3. Per graph, check the stages of the machines and ladders, the cross-graph links and the items to
   deliver. A wrong keystone: add its namespace to `--exclude`, or note it for the exclusion lists.
4. Rerun with other parameters until the shape is right; every run is checked again.
5. Keep what you like by copying graphs into your own draft: the hand tree is not replaced. The AI
   layer of #28 will do this merge, keeping your graphs and extending them with the generated ones.

## Questions for Brian

1. Answered 29 Nov: the components of Arffornia_Mods#107 are the basics of stages 1 to 3, in
   [basics.json](basics.json); stages 4 to 11 get theirs when the mod registers them.
2. Answered 29 Nov: tags instead of magic or tech; Mystical Agriculture is tagged farming and magic.
3. Answered 29 Nov: cap 60 for mods with more than 80 keystones, 40 for the rest, counted in units.
4. Answered 29 Nov: Brian picks the stage 1 tutorial by hand, in `stage1-tutorial.json`.
5. Answered 29 Nov: no merge; generate everything and compare with the hand graphs (`--checklist`).
