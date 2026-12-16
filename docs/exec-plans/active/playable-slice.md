# Brian plays a proven slice: Create, AE2, Ars Nouveau and Farmer's Delight from the tour to the Relay Core

Status: active, draft. It waits on owner decisions D1 to D6 (Decision log) · Owner: agents for Brian (owner) ·
Started: 2026-12-16 · Issue: none yet. The PR of this plan tracks it until D1 to D6 are answered.
Spec / ADR: [spec 017](../../specs/017-progression-model/spec.md) (model, generator, completability,
personas), [spec 026](../../specs/026-noyau-stage-1.md) (Noyau modules and basics),
[spec 028](../../specs/028-first-arffornia-materials.md) (first materials, Assembler, combos),
[ADR 0016](../../decisions/0016-playtest-slots.md) (playtest slot), owner vision of 2026-12-16.

## Goal

Brian joins the test slot and plays a short but complete progression. It starts with the stage 1 tour and ends
when the stage 2 Noyau module, the Relay Core, is delivered at the Space Elevator. It is followed by a
preview of stage 3. Only the four slice mods carry the graph: Create, AE2, one magic mod and one agriculture
mod. Mekanism and Mystical Agriculture come in only through the tour. Arffornia machines gate the big
steps. Each slice basic has a route that forces no mod. Optional alternative recipes in Arffornia machines
reward combining mods, with at most +100 % yield and never speed. Before Brian plays, every claim was proven
by an agent that did not build the thing:

- statically: completability, no leak, alternatives never the only route, the full graph unchanged;
- by simulation: five personas, with timings against targets;
- in game: GameTests, a ladder test of every milestone, an agent run with screenshots, a separate evaluator.

Brian's session is a play session, not a review of spreadsheets.

Out of scope:

- rebalancing stages 4 to 11 of the full graph;
- the quest runtime of spec 027 (item 7) and the `check-content` pipeline: the playtest uses a fixed
  admin kit, not path kits;
- the Engraving Bench and any machine past the two of D3;
- production, tags and releases, which stay Brian's;
- the full 370-milestone graph on staging, which stays intact except during the window of D5.

## Context

Read first:

- `ops/burst-2026-12-16/` in the workspace, outside this repo: `slice-candidates.md`, `graph-audit.md`,
  `machine-inventory.md` and `kits-quests.md`;
- `ops/beta1-gaps-2026-12-16.md`;
- the [decisions log](../../decisions/log.md).

Terms:

| Term | Meaning here |
|---|---|
| Slice | The four mods above plus vanilla, Arffornia, and the tour carry-ins (Mekanism, Mystical Agriculture). Every other content mod is absent from the slice pack (D5) |
| Basic | An Arffornia part a milestone delivers (`basics.json`). Stage 2 has Polymer Plate, Energy Lattice, Machine Core Pack and Growth Matrix. The flagship is the Relay Core |
| Base route | The recipe of a part that needs no optional mod and runs on the neutral drive (firebox) |
| Alternative | A second recipe for the same part that needs another mod's item, fluid or drive and gives a bounded bonus (+100 % yield at most, never speed; spec 028, log 2026-12-08 and 2026-12-09 (3)) |
| Drive | What powers an Arffornia machine: firebox (neutral, vanilla fuel), FE port, Create kinetic port; optionally Ars Source (D3) |
| Slice dump | `/arffornia dump recipes` taken on a server running the slice pack (`recipes.jsonl`, `items.jsonl`, `tags.json`) |

State on `origin/main`, 2026-12-16. Mods is at a7a8513 and docs at ae9d85a.

| Piece | Today | Gap for the slice |
|---|---|---|
| Arffornia machines with recipes | Smelter (5), Alloy Furnace (1), Assembler (9), all stage 1, firebox/FE/rotation | No heavy forming, no chemistry. Each 028 part serves one mod |
| Assembler model | Concept C3 "walking beam" picked 2026-12-16; Blockbench next (Assets#26, G4) | Its stations (brick hearth, cam tilt hammer, lever press, tar and wax pots) are the parts library the new machines reuse |
| Stage 2 basics (Mods#201) | Crafting-table recipes that force Oritech (Energy Lattice, Machine Core Pack) and Industrial Foregoing (Polymer Plate, Growth Matrix) | The slice cannot close. It also breaks "never force a mod" (log 2026-12-09 (2)) |
| Recipe graph | `recipe_graph.py` maps every `arffornia:machine` recipe to `arffornia:machine_casing` ([docs#155](https://github.com/Arffornia/docs/issues/155), open) | Every proof through an Arffornia machine is wrong |
| Generator | `progression_gen.py` has `--exclude` but no "only these mods" option. It excludes the `arffornia` namespace, writes `effort: null` and has 5 of about 45 design lints | No slice snapshot, no machine requirement on milestones, no effort data |
| Alternatives | 3 combos in spec 028. There is no field in the model, the generator or the checker | A proof cannot tell a base route from an alternative |
| Personas | `personas-and-playthroughs.md` is a hand estimate of the July tree. No simulator | No timing claim can be checked |
| In-game replay | `make playthrough TUT=new_player\|first_steps` replays the two tours (Mods#237, in CI) | Nothing replays milestones after the tour |
| Staging and slot | The slot (`test.arffornia.com:25566`) reads the **staging** website API (ADR 0016). Staging serves snapshot v6, 370 milestones | One published graph per website. The slice needs its own snapshot (D5) |
| Display | `/progression` and `/mods` already have tag chips (`packages/progression-graph/src/view.ts`). `mod-tags.json` lists 3 absent mods and misses about 45 | Category words differ from Brian's ("farming" = agriculture, "power" = energy). Cards do not show which machine a milestone needs |

Parallel drafts opened on 2026-12-16, which this plan depends on but does not duplicate. These are the docs
branches `docs/spec-cross-mod`, `docs/machine-catalogue` and `docs/pipeline-catalogue`. The cross-mod spec
owns the general `alternatives` data shape and the reconciliation with log 2026-12-09 (2). The machine
catalogue owns process sheets for the whole game. If the cross-mod spec has not merged when M3 starts, this
plan uses a sidecar file, `alternatives.json`, in the slice spec folder. M3 then migrates it when that spec
lands.

### Slice content (the proposal M1 turns into the spec)

Milestones are from the docs#168 proposal (16 Dec dump, 35,812 recipes), with the adjustments of
`slice-candidates.md` section 4.

| Stage | Create | AE2 | Ars Nouveau (D1) | Farmer's Delight (D2) | Carry-in |
|---|---|---|---|---|---|
| 1 (tour, 7) | First power, Water power, First automation | First storage network | | | First electricity, Ore doubling (Mekanism), Green thumb (Mystical Agriculture) |
| 2 | Crush It Polish It, Saw and Spill, Grind Never Stops | AE2 on the Grid, delivering an inscriber-chain intermediate instead of 13 wireless boosters | You're a Wizard Now (imbuement chamber). A Source milestone (agronomic or mycelial sourcelink, jar, relay) replaces Flower Power | Rich soil and compost line. Cutting board and cooking pot open (hand path, log 2026-12-09 (4)). Fall Guys Approved | Mystical Agriculture: Wake Up Neo, A Seed Refined |
| 3 preview | Big Fan of This | Good Vibrations Only | Set in Sourcestone, Enchanting Apparatus (pulled from stage 4) | On Canvas, with canvas and rope through the Arffornia machines | |

Arffornia machines (D3):

| Machine | State | Role in the slice | Reuse |
|---|---|---|---|
| Smelter | shipped, GeckoLib model | wood tar, blister and crucible steel, galena | as is (Smelter redo docs#66 is not a blocker) |
| Alloy Furnace | shipped, drawn as its kilns | gunmetal | as is |
| Assembler | shipped, model in progress (C3) | 028 parts. Assembles the Energy Lattice (voltaic pile), the Growth Matrix (compost) and the Gramme dynamo of the Machine Core Pack | model from Assets#26 |
| Space Elevator, Noyau | shipped | deliveries, Relay Core | delivery gate G9 must be on |
| **Chemistry vessel**: Steam Digester / Reaction Vat, one machine, name and process sheet from the machine catalogue | new | Organic chemistry from farm and food byproducts: animal glue (bones), tannin (tree bark), starch paste (rice), compost tea. Its fluids feed the Assembler and the Press | Smelter brick hearth and firebox under it. Settling Tank casing and fluid code (spec 022) for the vessel. Copper and riveted steel, no glass glow |
| **Heavy press**: Hydraulic Press / Drop Forge, one machine | new | Hard parts and hot-pressed laminates: phenolic laminate (Polymer Plate), forged ring of the Gramme dynamo. This is Brian's "heavy hammer for hard metal parts" | Assembler C3 cam tilt hammer and lever press, scaled up. Low frame, nothing tall on top |

Slice-native base routes of the stage 2 basics. The current recipes become alternatives (D4):

| Basic | Base route | Machine | Real story | Alternatives (optional, bounded) |
|---|---|---|---|---|
| Growth Matrix | Farmer's Delight organic compost (or compost tea) instead of IF fertilizer | Assembler | compost is the oldest fertiliser | IF fertilizer (current recipe); Mystical Agriculture fertilized essence |
| Polymer Plate | phenolic laminate: wood tar resin + canvas layers, hot-pressed | Heavy press | Micarta and Tufnol, 1910s | IF plastic (current); with Create rotation **and** animal glue from the vessel: x2 (Brian's "rotation plus a fluid" example) |
| Energy Lattice | voltaic pile: copper and Create zinc discs, brine-soaked canvas | Assembler | Volta, 1800 | Oritech battery (current); Ars source gem as separator: +50 % |
| Machine Core Pack | Gramme dynamo: waxed wire on a forged crucible-steel ring, gunmetal frame, plus a steel gear | Heavy press (ring), Assembler (dynamo) | Gramme, 1871 | Oritech machine core II and motor (current); magebloom fiber instead of string in the waxed wire: x2 wire |

Every count above is a starting proposal. The spec of M1 fixes them from the proof and simulation runs
(M5, M6). The base route must not need Ars Nouveau, Farmer's Delight or Create rotation unless the basic
serves that mod's content. The Growth Matrix serves farming, so Farmer's Delight compost in its base route
follows log 2026-12-08 ("a machine needs Create power only when it makes components for Create content,
same for magic"). The spec states it for each basic. If Brian rejects that reading, the base route uses
bone meal.

## Acceptance criteria

- [ ] Slice spec merged, with mods, milestones, machines with process sheets and storyboards, routes with
      counts, persona targets and acceptance tests. Owner decisions D1 to D6 are in the decisions log
- [ ] `make slice-check` on the slice dump reports 0 not completable, 0 leaks, 0 never craftable,
      0 `alternative_only_route`, 0 `alternative_bonus_cap` and 0 `machine_unreachable`. Every
      `arffornia:machine` recipe needs its real controller
- [ ] Equivalence: the full-pack dump with the slice recipes keeps every slice milestone on the same stage
      as the slice dump. The full 370-graph proof stays 370/370 completable, and the diff report lists only
      the intended changes
- [ ] The slice proof runs in docs CI on a committed, trimmed slice graph fixture (under 2 MB gzipped)
- [ ] The persona simulator runs on the slice snapshot for the 5 personas of spec 017 and meets the targets
      of the spec. Draft targets, which the spec fixes: newcomer first Elevator delivery 20 min or less after
      the tour (G3, idea I12); newcomer opens stage 2 within 3 sessions; no persona waits more than 10 min
      with nothing to do; team of 4: no member idle more than 15 % of a session. A separate evaluator agent
      reads the report and agrees
- [ ] Mods: both new machines form with each drive, run every base and alternative recipe, and stop without
      power. A world without Create blocks runs every base route. `SliceLadderGameTest` delivers every slice
      milestone in order and checks that its unlocks become craftable
- [ ] Both new machines and their screens (vanilla grey frame, animated process diagram) score 7/10 or more
      from the visual evaluator on screenshots only, with no glow, belts or tall busy top. Brian picked each
      concept before Blockbench
- [ ] The slice is live on the test slot per D5. An agent run joined as admin and non-admin, in FR and EN,
      and reached the Relay Core delivery with the playtest kit, with screenshots per step. `curl` of the
      snapshot, datapack and slot port is green
- [ ] Brian played and filled the feedback form. His verdicts are in the decisions log, and the follow-ups
      have issues

## Plan

Milestones are ordered; M2, M3 and M4 can run in parallel after M1. Each ends in mergeable PRs. Make targets
named here (`slice-generate`, `slice-check`, `slice-sim`) are created by the milestone that first needs them.

**M0. Owner decisions.** Brian answers D1 to D6 from one French "à décider" block on the status page.
Answers go to the decisions log the same day.
Verify: `grep -c "playable-slice.md" docs/decisions/log.md` → 6 or more rows dated on or after
2026-12-16, one per decision, each linking this plan.

**M1. Slice spec.** Write `docs/specs/NNN-playable-slice.md`, using the next free number at merge time, plus
the folder `NNN-playable-slice/`. The folder holds:

- `slice.json`: mod namespaces in and out, carry-ins, stages kept, milestone picks, edits and removals;
- `recipes.jsonl`: the new recipes as `RECIPES=` overrides, before the mod ships them;
- `items.jsonl`: the new items;
- `alternatives.json`, the sidecar, if the cross-mod spec has not merged;
- `persona-targets.json`.

For each new machine, the spec carries:

- the process sheet: stations, real-world process, what the player sees move;
- the storyboard of a cycle;
- the drives, ports and footprint;
- the screen diagram, per the 2026-12-16 GUI direction.

It follows the house template, has a "Testing" table and a work breakdown that matches this plan. It is
reviewed by `/arffornia:challenge against` before Brian sees it.
Verify: `nix develop -c make check` → `mkdocs build --strict` passes, with no warning;
`jq . docs/specs/NNN-playable-slice/slice.json >/dev/null`.

**M2. Proof tools for the slice** (docs, three PRs).

- 2a. Land [docs#155](https://github.com/Arffornia/docs/issues/155): map `arffornia:machine` to its
  `machine` field. Verify: `make test-scripts` includes a test that an Assembler recipe needs
  `arffornia:assembler_controller`. Then `make progression-check DUMP=<16 Dec dump>
  MODEL=/tmp/arffornia-proposal.json` still reports 370/370 completable. If not, the report names the
  stage 1 milestones that moved, and they are fixed before 2b.
- 2b. Slice mode. `progression_gen.py --only <namespaces>` or `--slice slice.json`, which keeps the slice
  graphs, applies the spec's milestone edits, and sizes stage thresholds and loads on the slice's own
  milestone counts. Arffornia machines get `requires_machine` on milestones whose deliveries need them.
  The viewer shows it (M7). Make targets `slice-generate` and `slice-check` take `DUMP=` and `SLICE=`.
  Verify: `make test-scripts` (new `SliceModeTest` with a fixture of two mods in and one out);
  `make slice-generate DUMP=<16 Dec dump> SLICE=docs/specs/NNN-playable-slice/slice.json RECIPES=docs/specs/NNN-playable-slice/recipes.jsonl`
  → `/tmp/arffornia-slice.json` with the milestone count of the spec, no milestone of an off-slice graph
  (`jq '[.milestones[].graph]|unique'`), verdict `clean`.
- 2c. Machines and drives in the recipe graph. Multiblock formation is a source of the controller. A
  machine recipe's drive slot says firebox (always available), FE (needs a generator item reachable at the
  stage) or rotation (needs a Create source reachable). New finding `machine_unreachable`. Verify: unit
  tests with fixtures where the only drive is rotation and no rotation source exists → error.

**M3. Alternatives in data and proof** (docs, plus Mods for the recipe field). An alternative is marked in
the recipe data: the cross-mod spec's field, or the sidecar until then. It lists the base recipe it
improves, the extra mods, fluids and drives it needs, and its yield ratio. Checker rules:

- `alternative_only_route`: removing every alternative changes no milestone's completability or stage;
- `alternative_bonus_cap`: output ratio over the base is at most 2.0;
- `alternative_speed`: time per craft is not shorter than the base;
- `alternative_unreachable_base`: the base recipe is reachable at the same stage.

The snapshot gets an optional per-milestone `alternatives` list for the viewer, which needs a schema bump.
Verify: `make test-scripts`, with one failing fixture per rule; then `make slice-check` → 0 alternative
findings.

**M4. Cheap design lints and throughput cap** (docs). Implement, at warning level, the lints that need no
effort data: `stage_size`, `delivery_lines`, `delivery_monotony`, `no_slack`, `motivation_mix`,
`branch_missing`, `repeat_ask` and `cost_ratio`. Two more are errors in slice mode: `graph_share`, so no
slice mod holds more than its share of a stage, and an approximate `throughput_infeasible` from the
throughput register.
Verify: `make test-scripts`; `make slice-check` → the lint table in `/tmp/arffornia-slice-checks.md` with 0
errors.

**M5. Mods: machines, routes, ladder test** (Mods, Assets; L). Write one issue per item:

1. chemistry vessel: multiblock, fluid outputs, recipes, GameTests per drive, JEI, Ponder, guide page en/fr;
2. heavy press: the same;
3. basics' base routes and alternatives as data recipes. The old crafting-table recipes of Mods#201 become
   alternatives per D4. One GameTest per alternative proves the base still runs;
4. `SliceLadderGameTest`: for each milestone of a fixture copy of the slice snapshot, in order, give the
   delivery, deliver through the Elevator API, assert the unlocks craft;
5. screens for both machines in the vanilla frame with the animated process diagram (G7 layout);
6. Assets: concept tournament (`visual-tournament`), Brian's pick, Blockbench, evaluator 7/10 or more;
7. `/arffornia slice kit`: an admin command, config-gated to staging and the slot like the account
   reset (Mods#221). It gives the stage 2 midpoint inventory and completes the milestones before it, as
   listed in `slice.json`.

Each machine starts from the M1 process sheet, so no new concept round follows Brian's pick (log 2026-12-16).

Verify, from the Mods worktree:

- `nix develop -c make check`;
- `./gradlew runGameTestServer --no-daemon -Dorg.gradle.jvmargs=-Xmx2g` → `All N required tests passed`,
  including `sliceLadder*`, `sliceKitOnlyOnTestProfiles`, `pressRunsOnFirebox`, `vesselRunsOnFirebox` and `noBaseRouteNeedsCreate`;
- `nix develop -c make gui-lint-check`.

**M6. Slice dump, proofs and persona simulation** (docs; needs the single game slot for the dump).

- 6a. Slice pack and dump (D5). Build a Provisioning branch `slice/2026-12` with only the slice content mods
  plus libraries and QoL. Never merge it. Take `/arffornia dump recipes` on a local server with the M5 mod
  build, under the shared lock:
  `systemd-run --user --unit=arf-slice-dump -p MemoryMax=6G timeout 20m …`. Stop it after; the unit list
  must be empty. Commit the trimmed slice graph fixture: `tests/fixtures/slice-graph.json.gz` in docs.
- 6b. Proofs: `make slice-check DUMP=<slice dump> SLICE=…` → the zeros of the acceptance criteria. Then the
  equivalence run, `make progression-generate DUMP=<full dump> RECIPES=<slice recipes>`, with a diff
  against v6 and every change explained in the plan. CI target `slice-check-fixture` added to `test-scripts`.
- 6c. Persona simulator: `scripts/persona_sim.py`, deterministic and stdlib only, `make slice-sim`.
  - Inputs: snapshot, compact graph, throughput register, `persona-targets.json`, and effort minutes per
    milestone estimated from recipe depth, hand steps, machine builds and counts against throughput.
    Effort is written into the snapshot, ending `effort: null` for the slice.
  - Output: a per-persona timeline (minutes to each milestone and each stage), idle gaps, first delivery
    time, hand-craft counts, and which alternatives each persona would take. It is written as JSON and
    Markdown.
  - Calibration: the tour's real times from the CI playthrough timings where they exist. Every other number
    is marked as an estimate.
  - A separate evaluator agent sees only the report and the spec targets, and gives a verdict per target.
  - Verify: `make test-scripts` (`PersonaSimTest` on a three-milestone fixture with known answers);
    `make slice-sim` → every target `ok`. Two rounds below target on the same point: stop, change the
    method, and ask Brian with options.

**M7. Display** (Website, docs; S).

- Fix `mod-tags.json`: drop `botania`, `bloodmagic` and `ars_additions`; tag the slice-relevant untagged
  mods; tag `createaddition`; drop `mod_id` on the tutorial graph.
- Map the tags to Brian's words in the viewer legend and on `/mods` (agriculture = farming,
  energy = power).
- Show `requires_machine` and, if present, the `alternatives` on milestone cards.
- Add stage names in FR and EN.

Verify: docs `make test-scripts`; Website `make check`, plus a Playwright spec that loads `/progression`
with the slice snapshot fixture and finds a category chip, a machine badge on a card, and FR stage names.

**M8. Deploy to the test slot and the agent's own playtest** (Website, Playtest, infra read-only).

1. Per D5, import the slice snapshot: `php artisan progression:import-draft /tmp/arffornia-slice.json`
   on staging, which reports 0 errors.
2. Before publishing, save v6's JSON from `GET /api/progression/model` to the plan's evidence, so it can be
   restored.
3. Publish, and confirm the datapack serves the slice locks.
4. `playtest up` with the slice Provisioning ref and the M5 mod tag.
5. The agent plays with the headless client and the playtest kit: tour, then kit, then the stage 2
   milestones, then the Relay Core delivery. It takes screenshots per milestone as admin and non-admin, in
   FR and EN.
6. The evaluator sees only the screenshots and on-screen text. For each screen it says what the player
   does next and where.

Verify:

- `curl -fsS https://staging.arffornia.com/api/progression/model | jq '.milestones|length'` → the slice
  count;
- `nc -zv test.arffornia.com 25566`;
- the screenshot folder linked in the evidence;
- the evaluator verdict 7/10 or more on every screen.

After Brian's session, and after D5's window, republish v6 and verify that the count is 370 again.

**M9. Brian plays** (owner). Protocol below. His verdicts go to the decisions log, and each follow-up gets
an issue. Then the plan closes, or a second slice round starts with the changes.

### What Brian tests, and how

Everything below goes on the status page as one French "à tester" block. The page carries the address,
times and the form, with no internal terms.

- **Before.** The launcher's beta profile on `test.arffornia.com:25566`. The slot sleeps 03:00-07:00. Two
  sessions of about 1.5 h each.
- **Session 1: the start.** Fresh account. Tour, then the first stage 2 milestones without a kit. Build the
  heavy press and make one Polymer Plate by the base route, then once with Create rotation and glue. Check:
  - Did you know at every moment what to do next?
  - Did the machine show what it does without opening a guide?
  - Did the alternative feel worth it, and did anything feel forced?
- **Session 2: the middle and the end.** Use `/arffornia slice kit` (admin, gives the stage 2 midpoint
  inventory) and play to the Relay Core delivery. Check:
  - Ars Source and Farmer's Delight compost really feed Arffornia parts;
  - the categories are visible on the website graph;
  - the stage 3 preview makes you want more.
- **Form.** For each of the points above, a score out of 10 and one free sentence. Server timestamps of each
  milestone are read from the website, so Brian does not time anything.
- **Bar.** Below 7/10 on a point means no rollout to staging's main graph. The agents rework that point and
  ask him again only with a changed method.

## Progress

- [x] (2026-12-16 UTC) Plan drafted from the four burst reports, the beta 1 gap list, the handoff of
      2026-12-16, the decisions log, specs 017/026/028 and ADR 0016. Slice counts measured on the docs#168
      proposal
- [ ] M0 owner decisions D1 to D6
- [ ] M1 slice spec
- [ ] M2a docs#155 · M2b slice mode · M2c machines and drives
- [ ] M3 alternatives in data and proof
- [ ] M4 cheap lints and throughput cap
- [ ] M5 Mods machines, routes, ladder test; Assets models
- [ ] M6 slice dump, proofs in CI, persona simulator
- [ ] M7 display
- [ ] M8 deploy and agent playtest
- [ ] M9 Brian's playtest
- [ ] Docs, AGENTS.md and rules updated, or "unchanged: <reason>"
- [ ] PR opened: this plan (draft)

## Decision log

| Date | Decision | Options considered | Why | Decided by |
|---|---|---|---|---|
| 2026-12-16 | A plan, not code: four owner choices change content and the full graph | implement now / plan first | Brief rule: do not pick for Brian when the vision leaves a real choice | agent (reversible) |
| 2026-12-16 | Slice ends at the Relay Core plus a stage 3 preview, not the Matrix Core | to Seed Core / to Relay Core / to Matrix Core | The Matrix Core needs 8 mods by design. Stage 1 alone shows no slice mod beyond the tour | agent (reversible) |
| 2026-12-16 | The slice gets its own snapshot and its own proof run, not a filter of the full graph | own snapshot / filter v6 | Stage thresholds are 80 % of a stage's milestones, and only 10 of the 60 stage 2 milestones are slice graphs (docs#168 proposal) | agent (reversible) |
| 2026-12-16 (pending) | **D1. Magic mod.** | (a) Ars Nouveau: deepest mechanics, own automation, Source as an optional drive, ties to farming via sourcelinks and Ars Delight. (b) Theurgy: most realistic (real proto-chemistry, sal ammoniac fluid), but weak graph, less "magic" for a newcomer, transmutation leak risk | **(a)**, Theurgy as the second magic mod later | maintainer, pending |
| 2026-12-16 (pending) | **D2. Agriculture mod, and the tour carry-ins.** | (a) Farmer's Delight; Mekanism and Mystical Agriculture stay only through the tour. (b) Mystical Agriculture as the agriculture pick. (c) (a) and drop Mekanism from the tour (rewrite of the tour) | **(a)**: real crops and fibres for real parts, Create already automates it; (c) reopens two merged tours | maintainer, pending |
| 2026-12-16 (pending) | **D3. New Arffornia machines in the slice.** | (a) Two: chemistry vessel and heavy press. (b) One: chemistry vessel only, with laminate and ring in the Assembler. (c) Three: (a) plus the Engraving Bench for an AE2-side etched plate. Ars Source as a fourth drive: yes / no | **(a)**, Source drive **no** in the slice (a fourth drive doubles GameTests and screens; add it later). Each new model costs art rounds, and (c) adds one for a stage 3 item | maintainer, pending |
| 2026-12-16 (pending) | **D4. Stage 2 basics.** | (a) Slice-native routes in Arffornia machines become the base, and the Oritech and Industrial Foregoing recipes become alternatives, in the **full** graph too. (b) Slice-only routes; the full graph keeps the current recipes | **(a)**: today's recipes force Oritech and IF, against log 2026-12-09 (2). Cost: the full graph's stage 2 counts are regenerated and re-proven (M6 equivalence) | maintainer, pending |
| 2026-12-16 (pending) | **D5. How the slice reaches the slot.** | (a) A Provisioning branch with only the slice content mods. The slice snapshot is published on staging for the playtest window, then v6 is restored. (b) Full pack plus the slice snapshot: off-slice mods are free, so Brian can bypass gates. (c) Website support for one snapshot per server profile (M work, Website and infra) | **(a)**: the slot reads staging's API (ADR 0016), and staging deploys are agents' (log 2026-12-15). Tradeoff: staging shows the slice graph for a few days | maintainer, pending |
| 2026-12-16 (pending) | **D6. Where a multi-mod requirement may sit.** | (a) Only on alternative recipes. Machines and base recipes run on the firebox, and the base route forces no mod unless the part serves that mod's content. (b) A machine may need two mods when it serves both | **(a)**: it is the only reading compatible with log 2026-12-09 (2) and (3). The cross-mod spec may settle it first; this row then points there | maintainer, pending |

## Verification evidence

```text
$ python3 -I (read-only) over /tmp/arffornia-proposal.json, docs#168 proposal of 16 Dec, 370 milestones
stage 1: 7 milestones, graph tutorial 7
stage 2: 60 milestones; slice graphs: create 3, ae2 1, ars_nouveau 2, farmersdelight 2,
         mysticalagriculture 2 (mekanism 3, not a slice graph after the tour)
stage 3: 43 milestones; create 3, ae2 1, ars_nouveau 1, farmersdelight 1, mysticalagriculture 1
```

- Tests added: none yet. Planned: `SliceModeTest`, `MachineDriveTest`, one alternative fixture per rule,
  `PersonaSimTest`, `SliceLadderGameTest`, the press and vessel GameTests, and a Playwright `/progression`
  slice spec.
- Manual / e2e evidence: none yet.

## Surprises and follow-ups

- The two research reports disagree on the new machines: Steam Digester and Hydraulic Press, against
  Reaction Vat, Engraving Bench and Drop Forge. They describe the same two processes, chemistry and heavy
  forming, so this plan names them by role and leaves the names to the machine catalogue. Evidence:
  `slice-candidates.md` section 4, `machine-inventory.md` 4.1.
- The test slot has no website of its own: it reads staging's API (ADR 0016). So "slice on the slot only,
  staging untouched" is impossible without D5 (c). Evidence: ADR 0016, Decision table.
- The kits and quests catalogue has 21 of 60 quests the mod cannot evaluate (`kits-quests.md`). The slice
  avoids path quests for that reason; a follow-up after G11 can add slice quests that teach the
  alternatives.
- Not verified, settled by M6: whether Create zinc and Mekanism salt for the voltaic pile are reachable
  before stage 2 in the slice; and in-game hopper automation of the Ars apparatus and imbuement chamber and
  of the Farmer's Delight cooking pot.
