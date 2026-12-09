# Keystone recipes reach the game as milestone-locked crafting recipes

Status: active, decisions D1 to D4 taken 2026-12-09 · Owner: agents for Brian (owner), docs#69 · Started: 2026-12-09 ·
Issue: https://github.com/Arffornia/docs/issues/69
Spec / ADR: [spec 017 generator](../../specs/017-progression-model/generator.md) step 3 and
[spec 001](../../specs/001-recipes-datapack.md) "Stage-locked wrapper" - today the generator still
specifies `gate_mode: machine`; the owner decisions of 2026-12-09 (decisions log) replace it.
Labels: the decisions log calls D1 to D4 of this plan R1 to R4.

## Goal

A generated keystone (the Water Wheel first) keeps its own crafting-table recipe in game, wrapped by
the mod's `arffornia:staged` milestone lock (L2, Arffornia_Mods#180), instead of being banned and
replaced by a Crafter Block recipe. The proposal stays proven completable with the locks applied.

Out of scope: the ingredient swap (Arffornia parts in keystone recipes, layer L1 of the machines
plan, spec 027), the mod's handling of other mods' craft grids (owner decision 2026-12-09, a mod
change), any deploy or import to staging. The Crafter Block is retired in the same lot of work
(owner decision 2026-12-09), so no keystone may still depend on a Crafter recipe.

## Context

The chain, as it is on `main` of each repo on 2026-12-09:

| Link | Where | Today | Missing |
|---|---|---|---|
| 1. Recipe dump | Arffornia_Mods `graph/RecipeGraphDump.java` | Every recipe with its id, type, serializer and full codec JSON (`json`) | Nothing. 13 iron jetpack upgrade recipes have no JSON |
| 2. Compact graph | docs `scripts/recipe_graph.py compact` | Ingredients and results only; the JSON is dropped | The original JSON of a keystone's recipes |
| 3. Generator | docs `scripts/progression_gen.py` (`unlock_row`, line ~942) | Every unlock is `gate_mode: machine`: bans the originals, adds one shapeless Crafter recipe `arffornia:<slug>_recipe` | Emitting `crafting` unlocks with the wrapped originals |
| 4. Completability check | docs `scripts/progression_check.py` | Treats the Crafter recipe as the way to make a keystone | Treat a wrapped original as enabled once its milestone is done |
| 5. Site import | Website `app/Progression/DraftWriter.php::unlocks` | Stores `gate_mode`, `recipes_to_ban` and one `Recipe` row (`type`, `machine`, `ingredients`, `result`) | A place for one opaque recipe body per wrapped original id |
| 6. Datapack | Website `app/Services/RecipeDatapackService.php`, `GET /api/progression/datapack` | `neoforge:false` at every banned path, `arffornia:machine` Crafter recipes gated `arffornia:milestone/<key>` | Writing `arffornia:staged` at the original's path instead of the ban |
| 7. Mod lock | Arffornia_Mods#180 `recipe/staged/` | `arffornia:staged` with `gate` and optional `title` `{en, fr}` wraps any crafting recipe; a craft without a player passes (D8 / G1) | Nothing for this plan |

So the missing links are 2 to 6: docs (compact graph, generator, checker, schema, spec text) and
Website (import, storage, datapack). No mod change is needed. The mod rule that matters: a staged
recipe must replace **every** original under the original's id, or the copy left in place still
crafts (`.claude/rules/recipes-progression.md` in Arffornia_Mods).

Measured on the full-pack dump of 22 Nov (35,619 recipes) against the proposal of 9 Dec
(356 milestones, 744 unlocks, all `machine`):

| What | Count |
|---|---|
| Keystones whose originals are all `minecraft:crafting` type with codec JSON (wrappable by `arffornia:staged`) | 737 of 744 |
| Keystones with an Immersive Engineering blueprint or a Create mechanical crafting original | 6 (6 originals: 5 IE blueprints, 1 Create mechanical crafting) |
| Keystone whose originals have no codec JSON | 1 (`ironjetpacks:jetpack`, 13 originals) |
| Original recipes to wrap | 1,077: 613 shaped, 272 shapeless, 192 other serializers (Mekanism `mek_data` 69, AE2 cell upgrade 60, Sophisticated upgrades 22, ComputerCraft 12, Iron Jetpacks 12, IE blueprint 5, others 12) |
| Originals with no codec JSON in the dump | 13 (Iron Jetpacks: 12 tier upgrades and the wood jetpack, all built in code by Cucumber's `DynamicRecipeManager`) |

The Water Wheel today: milestone `tutorial/first_power`, ban `create:crafting/kinetics/water_wheel`,
Crafter recipe of 8 planks and 1 shaft.

## Acceptance criteria

- [ ] The generator emits, for each wrappable keystone, `gate_mode: crafting` with one wrapper per
      original id (shape decided in D3), the inner recipe verbatim from the dump
- [ ] The schema and spec 017 generator step 3, spec 001 wrapper example (`gate`, not `stage`) match
- [ ] `make progression-check` on the regenerated proposal: every milestone completable, no new
      `never_craftable`, a wrapped keystone counts as craftable from its own milestone on
- [ ] No keystone is left without any way to be crafted once its milestone is done: an item whose
      originals cannot be wrapped (D4) is not a keystone, or gets a staged equivalent, and is reported
- [ ] The Website stores and serves the wrapper: the datapack has `arffornia:staged` at
      `data/create/recipe/crafting/kinetics/water_wheel.json` with gate
      `arffornia:milestone/tutorial/first_power`, and no `neoforge:false` at that path
- [ ] `make check` green in docs; `make check` green in Website with a datapack feature test

## Plan

1. docs: keep the codec JSON of keystone recipes. `recipe_graph.py compact` stores `json` for
   recipes of type `minecraft:crafting` (or the generator reads `recipes.jsonl` beside the compact
   graph) - verify: `make test-scripts`, a new test that a compact graph round-trips a shaped
   recipe's JSON; ships with step 2.
2. docs: generator emits `crafting` unlocks (shape per D3, title from the milestone name, gate
   `arffornia:milestone/<key>`), schema updated, generator.md step 3 rewritten - verify:
   `make test-scripts` (tests written first from this plan, shown failing), then
   `make progression-generate DUMP=<dir>`: Water Wheel unlock is `crafting` with one wrapper for
   `create:crafting/kinetics/water_wheel`; one PR.
3. docs: completability checker treats a wrapped original as enabled after its milestone, a
   wrapper with a missing or unwrapped original as an error (`unwrapped_original`) - verify:
   `make progression-check DUMP=<dir> MODEL=/tmp/arffornia-proposal.json` reports 0 not
   completable, 0 never craftable, 0 unwrapped, 0 unlocks still needing the Crafter; same PR as step 2.
3b. docs: D4 answer in the generator (an item with an original that is not a `minecraft:crafting`
   recipe with codec JSON is not a keystone candidate, or gets a curated staged equivalent at the
   original id), the excluded items listed in the report and in this plan - verify: step 3's command.
4. Website: migration adds a nullable JSON body to `recipes` (or a `staged_recipes` table, D3);
   `DraftWriter` stores the wrappers; `ModelSerializer` and `ModelDiff` round-trip them;
   `RecipeDatapackService` writes the body at the original's path, validated (type
   `arffornia:staged`, gate matches the milestone, inner type `minecraft:crafting_*` or a known
   crafting serializer, resource ids per `isResourceId`), and never writes the ban at a wrapped
   path - verify: `make check`, a feature test `DatapackStagedRecipeTest` building the zip from an
   imported Water Wheel unlock; one PR.
5. Proof before owner test: import the regenerated proposal into a local site, fetch the datapack,
   load it on a local server with Mods#180 merged, try the Water Wheel before and after
   `/arffornia progression add` (owner runs or grants the game run).
6. Mods: retire the Crafter (block, block entity, menu, screen, recipes, lang, tutorial, docs), keep
   worlds that hold Crafters loading, ship the Water Wheel staged wrapper for the tutorial - verify:
   `make check`, GameTests, both tutorial playthroughs; one PR.

## Progress

- [x] (2026-12-09 UTC) Chain traced across docs, Website and Mods#180; counts measured on the
      22 Nov dump against the 9 Dec proposal
- [x] (2026-12-09) D1 to D4 decided by the owner; the Crafter retirement is decided the same day
- [x] (2026-12-09) Steps 1, 2, 3 and 3b in one docs PR, [docs#156](https://github.com/Arffornia/docs/pull/156) (branch `feat/69-staged-keystones`): compact keeps the
      codec JSON of crafting recipes (`crafting_json`) and applies `staged-equivalents.json`; the generator emits
      `crafting` unlocks with one wrapper per original; the checker counts a wrapped original from its milestone on
      and reports `unwrapped_original` and `crafter_retired`; schema `recipes` added; D4 answered (below)
- [ ] Step 4 Website PR
- [ ] Step 5 proof
- [x] (2026-12-09) Docs: spec 017 generator step 3 and sample run, completability rules and codes, spec 001
      wrapper example (`gate`, `title`), glossary, components/mod.md, Crafter marked retired in specs 002, 004,
      005, 021, 023, 025 and design rules R4
- [ ] Website AGENTS.md datapack line (with step 4)
- [x] PR opened: this plan (docs#149), steps 1-3b (docs#156)

## Decision log

| Date | Decision | Options considered | Why | Decided by |
|---|---|---|---|---|
| 2026-12-09 | Plan instead of code: the spec still says `machine`, and the options below change what players can craft | implement now / plan first | Brief rule: do not implement when the spec leaves a real choice open | agent (reversible) |
| 2026-12-09 | **D1 = (c).** Lock the original recipe with `arffornia:staged` now; swap in Arffornia ingredients per stage later (spec 027) | options in the rows below | Smallest change that uses the lock already built | owner |
| 2026-12-09 | **D2 = (a).** A player is locked until the milestone; automation passes | options below | As Mods#180 implements it | owner |
| 2026-12-09 | **D3 = (a).** The snapshot carries the wrapped recipe body: `recipes: [{id, body}]` per unlock | options below | The snapshot stays the single input of the datapack | owner |
| 2026-12-09 | **D4: the Crafter is retired now**, so (a) is gone. The agents pick the answer for the 18 unwrappable recipes and report it in this plan | options below | "The Crafter can be removed now, it is no longer the meta we want; just make sure no craft breaks" | owner |
| 2026-12-09 | **D4 answer.** A candidate is a keystone only if every original is `minecraft:crafting` with codec JSON in the dump and not added by a KubeJS script or another datapack (inner type `kubejs:`, or an id namespace no mod owns). Not keystones: `refinedstorage:cable`, `exporter`, `importer` (one original each is a KubeJS cleaning recipe, `ftb:cleaning/refinedstorage/*`, added after the datapack recipes, found in review); `ironjetpacks:jetpack` (13 originals built in code by Cucumber's `DynamicRecipeManager` after the datapack recipes: a ban never worked there, and a wrapper at the same id would duplicate the key and fail the reload) and `immersiveengineering:component_iron`, `component_electronic`, `component_electronic_adv`, `electron_tube`, `light_bulb` (IE blueprints). Staged equivalent: `create:mechanical_crafting/crushing_wheel` becomes a crafting-table recipe at its id (6 andesite alloy, 2 planks, 1 stone for 1 wheel) | Exclude only; equivalents for all 10; re-dump the jetpacks | Excluding the crushing wheel makes the stage 2 Noyau module uncompletable (Relay Core's crushed raw osmium, docs#150: its only recipe needs the stage 4 mechanical crafter); the 9 others leave every milestone completable (366 of 366) | agent, per owner delegation |
| 2026-12-09 (options) | **D1. Gate mode of keystones in the next proposal.** | (a) `crafting` for every wrappable keystone now: original recipe, L2 lock only; no Arffornia part needed. (b) `ingredient` + wrapper now: swap one input for a stage part (machines plan v2 section 1.2), L1 and L2; only stages 1 to 3 have parts (`basics.json`), so stages 4 to 11 have no part to swap. (c) (a) now, (b) per stage once its parts exist | **(c)**. (a) is the smallest change that makes the real Water Wheel change, uses the lock just built and drops the Crafter from the generated pack. Its cost: until L1 lands, a team with a Create mechanical crafter or AE2 autocrafting can make any keystone early (decision 2026-12-08 accepted this leak because L1 bounds it; under (a) nothing bounds it yet) | owner, decided above |
| 2026-12-09 (options) | **D2. What "keystones are always craftable" means.** | (a) A player is locked until the milestone; automation passes (Mods#180 today). (b) A keystone a milestone needs to deliver is never locked for players | **(a)**, as the mod implements it. Under (b) the Water Wheel would never be locked, which undoes the tutorial's first unlock | owner, decided above |
| 2026-12-09 (options) | **D3. Shape of a wrapped unlock in the snapshot and on the site.** | (a) `recipe` becomes a list `recipes: [{"id": <original id>, "body": {"type": "arffornia:staged", "gate": ..., "title": ..., "recipe": <verbatim>}}]`, stored as a JSON body per row in `recipes`. (b) Unlock keeps only `recipes_to_ban`; the site fetches the originals' JSON from an uploaded dump at datapack build. (c) The mod wraps by id at load time from a list of ids and gates (mod change) | **(a)**. The snapshot stays the single input of the datapack (spec 017: "the datapack is generated from the same snapshot"); (b) adds a dump upload to production; (c) moves work into the mod, outside this plan | owner, decided above |
| 2026-12-09 (options) | **D4. Keystones that cannot be wrapped** (5 non-crafting originals, 13 jetpacks without JSON) | (a) Keep `machine` mode for them while the Crafter exists. (b) Drop them from keystones (generator reports them). (c) Re-dump with fixed codecs for the jetpacks, (a) for the 5 others | **(a)** now, (b) when the Crafter is retired. 18 of 1,077 recipes; the Crafter stays until its retirement plan anyway | owner, decided above |

## Verification evidence

```text
$ python3 (read-only) over recipes.jsonl of the 22 Nov dump and /tmp/arffornia-proposal.json of 9 Dec
dump recipes 35619
per keystone: crafting_only 738, IE blueprint 4, Create mechanical_crafting 1, IE blueprint + crafting 1
serializers of the 1,077 originals: crafting_shaped 613, crafting_shapeless 272, mekanism:mek_data 69,
  ae2:storage_cell_upgrade 60, sophisticatedcore:upgrade_next_tier 22, computercraft:impostor_shaped 12,
  ironjetpacks:crafting_jetpack_upgrade 12, immersiveengineering:blueprint 5
originals without codec JSON: 13 (ironjetpacks)
proposal gate modes: machine 744
```

Steps 1 to 3b (2026-12-09), dump of 29 Nov (35,636 recipes) plus the flagship overrides of Mods#201
(`RECIPES=`), before = `main` 496c658, after = this branch:

```text
                          before            after
keystones, milestones     744, 356          735, 366
gate modes                machine 744       crafting 735
wrappers                  0                 1,055 (inner == dump JSON for 1,054, 1 equivalent; schema valid)
completable               356 of 356        366 of 366
never craftable / leaks   0 / 0             0 / 0
unwrapped / crafter       not checked       0 / 0
verdict                   clean             clean
22 Nov dump (35,619, no Arffornia components): before 211 not_completable on 106 milestones, after 213 on 107,
  0 never craftable, 0 unwrapped_original, 0 crafter_retired; the failures are the missing basics in both
without the crushing wheel equivalent: module_not_completable on stage 2
```

- Tests added: `StagedTest` (7) and 4 `CompactTest` cases (test_recipe_graph.py), 8 `KeystoneTest` cases
  (test_progression_gen.py), `StagedUnlockTest` (test_progression_check.py); written first, they failed before
  the change (16 in the first round, 5 more after the review round).
- Manual / e2e evidence: none (no game run in this step).

## Surprises and follow-ups

- Dropping the Crafter slot moves 229 of 735 keystones by a stage or two (scores now follow the real originals),
  and 34 milestones get new keys without a curated name (54 wrappers carry an English-only title until they do).
- Refined Storage cable, exporter and importer are no longer keystones because a KubeJS cleaning recipe in
  Provisioning (`15_ftb_colors.js`) reuses an id the lock would need; a Provisioning change could let them back.
- The compact graph grows from 9.1 to 14.3 MB with the crafting JSON; kept in the graph so the generator and
  checker need one input.

- The lock design (L1/L2, ingredient swap) lives in an ops draft (`ops/morning-2026-12-08/machines-plan-v2.md`),
  not in a spec; spec 017 generator step 3 still says `machine`. Step 2 rewrites it.
- Spec 001's wrapper example uses `"stage"`; the mod reads `"gate"` and `"title"`. Step 2 fixes the example.
- Owner decision 2026-12-09 (other mods' craft grids respect the lock) contradicts the current rule in
  Mods#180 (`.claude/rules/recipes-progression.md`: those grids pass). A mod follow-up, not this plan.
- `RecipeDatapackService::files()` writes bans first, then recipes at the same path map: a wrapper
  written at a banned path overwrites the ban today, but only by ordering; step 4 makes it explicit.
- Decisions log 2026-12-09: after the tutorial, a small Create micro-milestone unlocks the Water Wheel.
  The proposal still gives it to `tutorial/first_power`; the gate in the acceptance criteria follows
  whatever milestone the generator assigns (spec 027 work).
