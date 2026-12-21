# Brian plays a proven slice: Create, AE2, Ars Nouveau and Farmer's Delight from the tour to the Relay Core

Status: active, revision 4. D1, D6 and the agriculture part of D2 are decided (owner, 2026-12-16); D2's
tour-mod part and D3, D4, D5, D7, D8 are decided by an agent under the owner's delegation of 2026-12-21,
all reversible (Decision log). The look of the two machines still waits for Brian's pick on images · Owner: agents for Brian (owner) ·
Started: 2026-12-16 · Issue: none yet.
Spec / ADR: [spec 017](../../specs/017-progression-model/spec.md) (model, generator, completability,
personas), [spec 026](../../specs/026-noyau-stage-1.md) (Noyau modules and basics),
[spec 028](../../specs/028-first-arffornia-materials.md) (first materials, Assembler, combos),
[spec 002](../../specs/002-machine-framework.md) (machine recipes), spec 029 ([docs#185](https://github.com/Arffornia/docs/pull/185))
(alternative recipe bands; if its D2 changes, the bands here follow it), [ADR 0016](../../decisions/0016-playtest-slots.md)
(playtest slot), [ADR 0017](../../decisions/0017-milestones-complete-in-the-space-elevator.md) (milestone completion through the Elevator), owner vision of 2026-12-16.

## Goal

Brian joins the test slot and plays a short but complete progression. It starts at stage 2, right after
stage 1, and ends when the slice's stage 2 Noyau module (a fixed number of Relay Cores, D8) is delivered at
the Space Elevator. A short stage 3 preview follows, with a concrete hook (defined below). The graph is
carried by Create, AE2, Ars Nouveau and Farmer's Delight (owner, 2026-12-16), plus the two tour mods as D2 decides.
Arffornia machines gate the big steps. Every slice basic has a base route under the **base-route rule**
below. Optional alternative recipes in Arffornia machines reward combining mods within the bands of spec 029
(gain at most 2.0 per recipe in raw cost per output, chain bounds as 029 sets them), never speed, and every
player sees them from the start (owner, 2026-12-16). Before Brian plays, an agent that did not build
each claim proved it:

- statically: completability, no leak, base routes within the rule, alternatives never the only route and
  within the net cap, the full graph unchanged except the intended basics;
- by simulation: five personas plus the team of four, with timings against targets;
- in game: GameTests, a ladder test of every milestone, an agent run with screenshots, a separate evaluator.

Brian's sessions are play sessions, not reviews of spreadsheets.

**Base-route rule** (replaces "forces no mod", which three of four basics broke in revision 1):

1. A base route runs on the firebox. It needs no Create rotation, FE, or Ars Source drive.
2. Its items come only from vanilla, Arffornia, or a tour mod (Create, AE2, Mekanism, Mystical
   Agriculture) when the stage 1 tour already reached that item, or it is renewable from what the tour
   built. It never needs an Ars Nouveau, Farmer's Delight or off-slice item.
3. Logged owner exception: the Relay Core flagship needs 1 `create:crushed_raw_osmium`, so Create crushing
   wheels and rotation (log 2026-12-09, N2/N7, docs#150).
4. The checker enforces items and drives (`base_route_mod_scope`, M3). The table below lists, for each
   basic, every mod its base route touches.

Out of scope:

- rebalancing stages 4 to 11 of the full graph;
- the quest runtime of spec 027 (item 7) and the `check-content` pipeline: the playtest uses fixed admin
  kits, not path kits;
- the Engraving Bench and any machine past the two of D3;
- production, tags and releases, which stay Brian's. D4(a) produces a full graph v7 that Brian publishes
  to production himself (G30) or not;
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
| Slice | Create, AE2, Ars Nouveau, Farmer's Delight, vanilla, Arffornia, and the tour mods Mekanism and Mystical Agriculture as D2 decides. Every other content mod is absent from the slice pack (D5) |
| Basic | An Arffornia part a milestone delivers (`basics.json`). Stage 2 has Polymer Plate, Energy Lattice, Machine Core Pack and Growth Matrix. The flagship is the Relay Core |
| Base route | The recipe of a part that follows the base-route rule above |
| Alternative | A second recipe for the same part, in an Arffornia machine, that needs another mod's item, fluid or drive and gives a bounded net bonus (at most x2, never speed; spec 028, log 2026-12-08 and 2026-12-09 (3)) |
| Net value | Output count divided by the base-equivalent input cost, the pack-item cost of the recipe graph. Compared with the base recipe, and multiplied along a chain of alternatives up to the basic |
| Drive | What powers an Arffornia machine: firebox (neutral, vanilla fuel), FE port, Create kinetic port. No Ars Source drive in the slice (D3) |
| Dump | `/arffornia dump recipes` output (`recipes.jsonl`, `items.jsonl`, `tags.json`). The 16 Dec dump is `DUMP16` below |
| Team scope | Milestones, deliveries and the Noyau module belong to the FTB team, not to a player (spec 017 item 8, spec 026 "for the whole team", log 2026-12-08 teams) |

`DUMP16` is durable since 2026-12-16. Workspace path
`/home/brian/Documents/arffornia/ops/dumps/2026-12-16/nopack/` (77 MB, not committed), with the docs#168
proposal as `proposal-docs168.json` next to it and a `SHA256SUMS` file. Checksums: `recipes.jsonl`
`a6410034…6cac`, `items.jsonl` `f03eba65…4e55`, `proposal-docs168.json` `5ec27109…0c04`. M2a uploads the
same files as the docs release asset `dump-2026-12-16`, and each verify command checks `sha256sum -c` first.

State on `origin/main`, 2026-12-16. Mods is at a7a8513 and docs at ae9d85a.

| Piece | Today | Gap for the slice |
|---|---|---|
| Arffornia machines with recipes | Smelter (5), Alloy Furnace (1), Assembler (9), all stage 1, firebox/FE/rotation | No heavy forming, no chemistry. Each 028 part serves one mod |
| Assembler model | Concept C3 "walking beam" picked 2026-12-16, then allowed to widen for several parts in flight (log 2026-12-16; spec 028 in docs#191); Blockbench next (Assets#26, G4) | Its stations (brick hearth, cam tilt hammer, lever press, tar and wax pots) are the parts library the new machines reuse |
| Stage 2 basics (Mods#201) | Crafting-table recipes that force Oritech (Energy Lattice, Machine Core Pack) and Industrial Foregoing (Polymer Plate, Growth Matrix). The Growth Matrix also needs 4 `mysticalagriculture:inferium_essence` | The slice cannot close. It also breaks "never force a mod" (log 2026-12-09 (2)) |
| Machine recipe codec | `MachineRecipe` has machine, stage, ingredients, fluids, results, energy, time. No required drive, no alternative marker. Spec 002 D3: player-selected recipes with optional auto-match | "Needs Create rotation and glue" has no data shape, and with auto-match base and alternative overlap |
| Recipe graph | `recipe_graph.py` maps every `arffornia:machine` recipe to `arffornia:machine_casing` ([docs#155](https://github.com/Arffornia/docs/issues/155), open) | Every proof through an Arffornia machine is wrong |
| Generator | `progression_gen.py` has `--exclude` but no "only these mods" option. It excludes the `arffornia` namespace, writes `effort: null` and has 5 of about 45 design lints | No slice snapshot, no machine requirement on milestones, no effort data |
| Alternatives | 3 combos in spec 028. No field in the model, the generator, the checker, or in game | A proof cannot tell a base route from an alternative, and a player cannot discover one |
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

Milestones are from the docs#168 proposal (`DUMP16`, 35,812 recipes), with the adjustments of
`slice-candidates.md` section 4. Counts are proposals; M1b fixes them from the M1.5 pre-proof.

| Stage | Create | AE2 | Ars Nouveau (D1) | Farmer's Delight (D2) | Tour mods (D2) |
|---|---|---|---|---|---|
| 1 (tour, 7) | First power, Water power, First automation | First storage network | | | First electricity, Ore doubling (Mekanism), Green thumb (Mystical Agriculture) |
| 2 | Crush It Polish It, Saw and Spill, Grind Never Stops | AE2 on the Grid, delivering an inscriber-chain intermediate instead of 13 wireless boosters | You're a Wizard Now (imbuement chamber). A Source milestone (agronomic or mycelial sourcelink, jar, relay) replaces Flower Power | Rich soil and compost line. Cutting board and cooking pot open (hand path, log 2026-12-09 (4)). Fall Guys Approved | D2(a): Mystical Agriculture keeps Wake Up Neo and A Seed Refined; Mekanism has none |
| 3 preview | Big Fan of This | Good Vibrations Only | Set in Sourcestone, Enchanting Apparatus (pulled from stage 4) | On Canvas | |

Carry-in locks. `slice.json` states, for each tour mod, what happens to its items locked by dropped
milestones: `kept` (they stay locked, `slice-check` lists them as expected never-craftable and fails if a
slice route needs one) or `removed` (free, and `slice-check` lists them as accepted leaks). Proposal:
Mekanism `kept`, Mystical Agriculture follows its two stage 2 milestones and has no dropped locks below
stage 3.

**Stage threshold and graph share** (D8). With the full-graph threshold of 0.8, stage 2 has 10 milestones,
so a team may skip only 2 and cannot skip Create (3). That breaks "never forced". The slice uses its own
threshold, 0.6: a team may skip 4, so any single graph. The real rule becomes the error
`graph_unskippable`: no graph holds more milestones than `(1 - threshold) x stage count`. `graph_share` stays
a warning in slice mode, with the expected value written in the spec.

**Machines and their unlocks** (D3, D7):

| Machine | State | Role in the slice | Unlock and build |
|---|---|---|---|
| Smelter | shipped, GeckoLib model | wood tar, blister steel, galena | as is (Smelter redo docs#66 is not a blocker) |
| Alloy Furnace | shipped, drawn as its kilns | gunmetal | as is |
| Assembler | shipped, model in progress (C3) | 028 parts; assembles the voltaic pile, the Growth Matrix, waxed wire and the Gramme dynamo | as is. Model from Assets#26 |
| Space Elevator, Noyau | shipped | deliveries, Relay Core | delivery gate G9 must be on |
| **Chemistry vessel** (Steam Digester; name and process sheet from the machine catalogue, D7) | new | Closed pressure digestion of farm and forest byproducts. Outputs, each with named consumers below: animal glue (bones), tannin (oak or spruce bark), and salt from brine boiled down in its open pan mode | Always craftable once stage 2 opens: the controller needs stage 1 Arffornia parts (blister steel plate, gunmetal), so the stage is the gate (log 2026-12-09 (4): never a coal machine just to gate). Casing: Settling Tank casing (spec 022), copper and riveted steel, brick firebox under it. M1 gives the controller recipe, casing count and footprint cost in pack items |
| **Heavy press** (Hydraulic Press; name from the catalogue, D7) | new | Hard parts and hot-pressed laminates: the paper-phenolic Polymer Plate, the forged soft-iron ring of the Gramme dynamo. Brian's "heavy hammer for hard metal parts" | Same unlock rule. Controller needs a tanned leather seal from the vessel (Bramah's 1795 press sealed its ram with a leather cup), so the two machines form one story. M1 gives recipe, casing and cost |

Vessel products and their consumers, tagged by category (no orphan outputs):

| Product | Consumers in the slice | Categories |
|---|---|---|
| Animal glue | Polymer Plate alternative A1; label paper of the AE2 inscriber-chain delivery (M1 checks it fits) | tech, storage |
| Tannin | tanned leather seal: heavy press controller, Machine Core Pack frame gasket | tech, energy |
| Salt | voltaic pile electrolyte (Energy Lattice base); Farmer's Delight cured food is out of scope | energy |

Starch paste and compost tea from revision 1 are cut. Compost tea is aerobic brewing, not pressure
digestion, and starch had no consumer.

**Heavy press design constraints** (owner art rules, for D7 and the concept tournament): low and
horizontal. A horizontal toggle (knuckle-joint) press, or a ram under a low crown fed by a side
accumulator. Visible drive chain at ground level: firebox, then boiler, then steam pump, then accumulator.
Height cap 3 blocks including the crown, nothing busy on top, no glow, no belts. No drop forge or tilt
hammer scaled up: both grow vertically.

### Base routes and alternatives of the stage 2 basics

The current Mods#201 recipes become full-pack alternatives under D4; they are not counted below because
Oritech and Industrial Foregoing are absent from the slice. Each basic has at least one cross-mod
alternative that works in the slice, and at least one with a magic or farming flavour that is a full route.
Net values are proposals the checker bounds (M3).

| Basic | Base route (machines) | Mods the base touches | Real story | Slice alternatives (net value vs base) |
|---|---|---|---|---|
| Growth Matrix | bone meal + crops + charged lens (Assembler) | vanilla, Arffornia; AE2 certus inside the charged lens, reached in the tour | bone-meal fertiliser, 1840s | F: Farmer's Delight rich-soil compost (x1.5, farming full route). Mystical Agriculture fertilized essence: dropped, the essence is infinite |
| Polymer Plate | paper-phenolic laminate: wood tar resin + paper layers, hot-pressed (Smelter, press) | vanilla, Arffornia | Pertinax and Tufnol paper grade, 1910s | A1: Create rotation on the press **and** animal glue (x2, Brian's "rotation plus a fluid"). F: Farmer's Delight canvas layers, canvas-grade Tufnol (x1.5, farming; opens with On Canvas in the stage 3 preview, so it pays back stage 2) |
| Energy Lattice | voltaic pile: copper and iron discs, brine-soaked paper, salt from the vessel (vessel, Assembler) | vanilla, Arffornia | Volta, 1800; copper-iron couples are weaker, so more discs | Z: Create zinc discs, the classic Volta couple (x1.5, fewer discs). M: Mekanism salt by tag skips the vessel step (time and fuel saving, net value under x1.25). S: Ars source gem separators from the imbuement chamber replace paper and brine (x1.5, magic full route) |
| Machine Core Pack | Gramme dynamo: waxed copper wire (honeycomb wax) on a forged soft-iron ring, gunmetal frame (press, Alloy Furnace, Assembler). Steel gear dropped | vanilla, Arffornia; gunmetal inputs reached in the tour (M1.5 proves it) | Gramme, 1871; a soft-iron core, as Gramme used | W: magebloom fiber insulation instead of wax (x1.5 wire, magic full route). Chain cap: W feeding the dynamo stays within x2 end to end |

Machine Core Pack depth after the cut: 3 machines, no new multiblock beyond the press, at most 4 machine
steps from raw material. `persona-targets.json` caps chain depth and hand steps per basic (M1).

Mekanism in the slice: Ore doubling in the tour, then alternative M above and gunmetal inputs. The tour's
end message and the slice guide page say that Mekanism is optional now and returns as a full graph later
(M5 item 9), so a newcomer knows why they learned it.

### How a player discovers alternatives

Quests are out of scope and the website is not read mid-game, so the game itself shows them (M5):

- JEI: an "Arffornia alternative" category, with each alternative marked and linked to its base recipe,
  and the extra mod, fluid or drive named;
- machine screen: one hint line under the recipe selector, for example "Create rotation + animal glue: x2";
- guide page per machine (en, fr) with a section "Better with other mods";
- the slice guide's stage 2 page names one alternative per basic.

### Team play

- Milestones, deliveries and the Noyau module are per team (Team scope above). One player can feed all
  deliveries; that is allowed, not an exploit.
- Machines run while their chunk is loaded. Offline running needs FTB Chunks force-loading of team claims.
  Whether the slot pack enables it is "non vérifié"; M6a checks the config and the spec states the answer.
- Per-team limits exist only for the Elevator (log 2026-12-08), so a team can build a second Assembler or
  press. The simulator checks the bottleneck of one Assembler and one press serving all four basics.
- Admin kits are config-gated to staging and the slot (M5 item 7); a GameTest proves they are refused on
  other profiles.

### Stage 3 preview

After the Relay Core delivery, the team sees stage 3 on the website and in game with 5 milestones open:
Big Fan of This, Good Vibrations Only, Set in Sourcestone, Enchanting Apparatus, On Canvas. What it can
craft: Create encased fans for bulk washing, the Ars enchanting apparatus, and canvas through On Canvas.
The hook is that canvas makes the stage 2 Polymer Plate cheaper (alternative F), and the Matrix Core is
visible with its parts greyed out. Brian's question becomes: "name one stage 3 thing you would build next,
and why".

## Acceptance criteria

- [ ] Slice spec merged, with mods, milestones, machines with process sheets, storyboards, unlocks and
      costs, routes with counts and mod lists, the module size, persona targets and acceptance tests.
      Decisions D1 to D8 are in the decisions log, each with who took it
- [ ] `make slice-check` on the slice dump reports 0 not completable, 0 leaks beyond the accepted list,
      0 unexpected never craftable, 0 `base_route_mod_scope`, 0 `alternative_only_route`,
      0 `alternative_bonus_cap` (net value, end to end), 0 `machine_unreachable` and 0 `graph_unskippable`.
      Every `arffornia:machine` recipe needs its real controller
- [ ] Equivalence: `progression-check` of the fixed slice snapshot gives the same verdicts against the slice
      dump and against the full dump with the slice recipes. Separately, v6 plus `RECIPES=` stays 370/370
      completable, and the diff report touches only the basics' recipes
- [ ] The slice proof runs in docs CI on a committed, trimmed slice graph fixture (under 2 MB gzipped)
- [ ] The persona simulator runs on the slice snapshot for the 5 personas of spec 017 and the team of 4,
      and meets the targets of the spec. A separate evaluator agent reads the report and agrees. Draft
      targets, which the spec fixes (D8 for the Elevator one):
      - newcomer: first milestone delivered 20 min or less after the Elevator is built; Elevator built
        within the owner's 1-2 h cost after stage 1 opens;
      - newcomer opens stage 2 within 3 sessions; slice end (module delivered) within 4 sessions of 2 h for
        a solo newcomer and 2 sessions for the team of 4;
      - no persona waits more than 10 min with nothing to do;
      - team of 4: no member idle more than 15 % of a session, with one Assembler and one press;
      - magic and farming persona: each basic reachable by a route of its flavour, at most 40 % of its
        steps on industrial-only machines;
      - optimiser: no alternative chain above x2 net; no single alternative used by every persona;
      - per basic: chain depth and hand steps at or under the spec cap
- [ ] Mods: both new machines form with each drive, run every base and alternative recipe, and stop without
      power. A world without Create blocks runs every base route except the Relay Core's logged exception.
      `SliceLadderGameTest` delivers every slice milestone in order and checks that its unlocks become
      craftable. JEI shows the alternative category and each machine screen shows its hint line
- [ ] Both new machines and their screens (the screen direction of game screens ([docs#190](https://github.com/Arffornia/docs/pull/190)): direction A with B's glass tank gauge, owner 2026-12-17, logged in docs#190) score 7/10 or more
      from the visual evaluator on screenshots only, with no glow, no belts, the press at 3 blocks or less.
      Brian picked each concept before Blockbench
- [ ] The slice is live on the test slot per D5. An agent run joined as admin and non-admin, in FR and EN,
      played each of Brian's sessions with its kit, timed them, and reached the module delivery, with
      screenshots per step. `curl` of the snapshot, datapack and slot port is green
- [ ] Brian played and filled the feedback form. His verdicts are in the decisions log, and the follow-ups
      have issues

## Plan

Milestones are ordered; M2, M3 and M4 can run in parallel after M1a. Each ends in mergeable PRs. Make
targets named here (`slice-generate`, `slice-check`, `slice-sim`) are created by the milestone that first
needs them. Every command that reads `DUMP16` first runs
`(cd /home/brian/Documents/arffornia/ops/dumps/2026-12-16 && sha256sum -c SHA256SUMS)`.

**M0. Decisions.** Done: Brian decided D1, D6 and D2's mod on 2026-12-16. An agent decided the rest under his
delegation of 2026-12-21, reversible. Brian still picks the look of the two machines of D7 on images.
Verify: `test "$(grep -c '^| 2026-12-16 (open' docs/exec-plans/active/playable-slice.md)" -eq 0` (every row of the Decision log below names its decision date).

**M1a. Slice spec draft** (PR open, not merged). Write `docs/specs/NNN-playable-slice.md`, using the next
free number at merge time, plus the folder `NNN-playable-slice/`:

- `slice.json`: mod namespaces in and out, tour mods and their carry-in lock mode, stages kept, the slice
  stage threshold, the module size, milestone picks, edits and removals;
- `recipes.jsonl`: the new recipes as `RECIPES=` overrides, before the mod ships them, including both
  machine controllers and casings;
- `items.jsonl`: the new items;
- `alternatives.json`, the sidecar, if the cross-mod spec has not merged;
- `persona-targets.json`, with chain depth and hand-step caps per basic, slice length, the team bottleneck
  and the magic and farming persona's quit risk.

For each new machine, the spec carries the process sheet (stations, real-world process, what the player sees
move), the storyboard of a cycle, the drives, ports and footprint with a height cap, the controller recipe,
the casing blocks and count, the unlock (always craftable at stage 2, or the gating milestone), the build
cost in pack items, and the screen diagram per the 2026-12-16 GUI direction.

The draft also settles the open facts that change the base routes, from sources rather than a game run:
hopper and pipe automation of the Ars imbuement chamber and of the Farmer's Delight cooking pot (mod source
and docs; the game check stays in M6a). The spec amends spec 026 (stage 2 basics, Relay Core module of the
slice) and the personas doc in the same PR, per D4.
Verify: `nix develop -c make check` → `mkdocs build --strict` passes;
`jq . docs/specs/NNN-playable-slice/slice.json >/dev/null`.

**M1.5. Pre-proof on overrides** (docs, needs M2a to M2c, M3 and M4). Run the slice proof on `DUMP16` with the M1a
`RECIPES=` and `ITEMS=` overrides, before any Mods work:

- completability of every base route and both machine controllers;
- reachability before stage 2 of `create:zinc_ingot`, Mekanism tin and salt, honeycomb, bone meal and
  certus (static, from the dump);
- module line time: from the throughput register (written by `make progression-generate DUMP=<16 Dec dump>
  RECIPES=…` as `/tmp/progression-throughput.json`, copied to `docs/exec-plans/active/playable-slice/throughput.json`
  so later milestones read a durable file), the minutes to make the proposed module, for a solo and
  for a team of 4. The module size in `slice.json` (D8) is the largest that fits the slice length target.
  Spec 026's generator rule gives about 63 Relay Cores (126 laminates, 126 rings, 126 dynamos), far above
  a playtest; the slice deviates from N5 for the playtest only and says so;
- first `slice-sim` dry run with the M6c simulator if it exists, otherwise a hand table marked estimate.

Verify: `make slice-check DUMP=/home/brian/Documents/arffornia/ops/dumps/2026-12-16/nopack
SLICE=docs/specs/NNN-playable-slice/slice.json RECIPES=docs/specs/NNN-playable-slice/recipes.jsonl
ITEMS=docs/specs/NNN-playable-slice/items.jsonl` → 0 errors; the counts and module line time are written
into the M1a PR.

**M1b. Slice spec merged** with the M1.5 numbers. Reviewed by `/arffornia:challenge against` before Brian
sees it. M6b later re-proves on the real slice dump and amends the spec if a number moves.

**M2. Proof tools for the slice** (docs, three PRs).

- 2a. Land [docs#155](https://github.com/Arffornia/docs/issues/155): map `arffornia:machine` to its
  `machine` field. Upload `DUMP16` as release asset `dump-2026-12-16`. Verify: `make test-scripts`
  includes a test that an Assembler recipe needs `arffornia:assembler_controller`. Then
  `make progression-check DUMP=/home/brian/Documents/arffornia/ops/dumps/2026-12-16/nopack
  MODEL=/home/brian/Documents/arffornia/ops/dumps/2026-12-16/proposal-docs168.json` still reports 370/370
  completable. If not, the report names the stage 1 milestones that moved, and they are fixed before 2b.
- 2b. Slice mode. `progression_gen.py --slice slice.json`, which keeps the slice graphs, applies the spec's
  milestone edits, uses the slice threshold and module size, and sizes loads on the slice's own milestone
  counts. Arffornia machines get `requires_machine` on milestones whose deliveries need them. Make targets
  `slice-generate` and `slice-check` take `DUMP=`, `SLICE=`, `RECIPES=` and `ITEMS=`. Verify:
  `make test-scripts` (new `SliceModeTest` with a fixture of two mods in and one out, and one carry-in mod
  per lock mode); `make slice-generate DUMP=/home/brian/Documents/arffornia/ops/dumps/2026-12-16/nopack
  SLICE=… RECIPES=…` → `/tmp/arffornia-slice.json` (copied to `docs/specs/NNN-playable-slice/slice-snapshot.json`, the durable copy later steps read) with the milestone count of the spec, no milestone of an
  off-slice graph (`jq '[.milestones[].graph]|unique'`), verdict `clean`.
- 2c. Machines and drives in the recipe graph. Multiblock formation is a source of the controller, from the
  controller and casing recipes. A machine recipe's drive slot says firebox (always available), FE (needs a
  generator item reachable at the stage) or rotation (needs a Create source reachable). New finding
  `machine_unreachable`. Verify: unit tests with fixtures where the only drive is rotation and no rotation
  source exists → error, and where a casing is never craftable → error.

**M3. Alternatives in data and proof** (docs). An alternative is marked in the recipe data: the cross-mod
spec's field, or the sidecar until then. It lists the base recipe it improves, the extra mods, fluids and
drives it needs, and its declared net value. Checker rules:

- `base_route_mod_scope`: a base route's items and drive follow the base-route rule; the Relay Core
  exception is listed in `slice.json`;
- `alternative_only_route`: removing every alternative changes no milestone's completability or stage;
- `alternative_bonus_cap`: net value over the base, output per unit of base-equivalent input cost from the
  recipe graph's cost, is at most 2.0. Alternatives that feed each other multiply, and the product up to the
  basic is at most 2.0;
- `alternative_speed`: time per unit of output is not shorter than the base;
- `alternative_unreachable_base`: the base recipe is reachable at the same stage;
- `alternative_infinite_input`: an alternative whose extra input is renewable at no machine cost (Mystical
  Agriculture essence) is a warning that names the item.

The snapshot gets an optional per-milestone `alternatives` list for the viewer, which needs a schema bump.
Verify: `make test-scripts`, with one failing fixture per rule, including one that halves inputs at equal
output (x2, passes at the limit) and one that halves inputs and doubles output (x4, fails); then
`make slice-check` → 0 alternative findings.

**M4. Cheap design lints and throughput cap** (docs). Implement, at warning level, the lints that need no
effort data: `stage_size`, `delivery_lines`, `delivery_monotony`, `no_slack`, `motivation_mix`,
`branch_missing`, `repeat_ask`, `cost_ratio` and, in slice mode, `graph_share` with the spec's expected
value. Two are errors in slice mode: `graph_unskippable` (stage threshold section above) and an approximate
`throughput_infeasible` from the throughput register.
Verify: `make test-scripts`; `make slice-check` → the lint table in `/tmp/arffornia-slice-checks.md` with 0
errors.

**M5. Mods: machines, routes, ladder test** (Mods, Assets; L). Write one issue per item:

1. chemistry vessel: multiblock, fluid outputs, recipes, GameTests per drive, JEI, Ponder, guide page en/fr
   with "Better with other mods";
2. heavy press: the same;
3. recipe codec: optional `drive` constraint and `alternative_of` field on `MachineRecipe`. Selection rule:
   the player-selected recipe wins (spec 002 D3); in auto-match, the alternative wins only when all its
   inputs and its drive are present, otherwise the base runs. JEI shows both, with the alternative
   category. GameTests: `alternativeNeedsDrive`, `autoMatchFallsBackToBase`, `selectedRecipeWins`;
4. basics' base routes and alternatives as data recipes. Under D4(a), the old Oritech and Industrial
   Foregoing crafting-table recipes move into the Assembler as alternatives with time at least the base,
   so they obey M3 in the full graph. One GameTest per alternative proves the base still runs;
5. `SliceLadderGameTest`: for each milestone of a fixture copy of the slice snapshot, in order, give the
   delivery, deliver through the Elevator API, assert the unlocks craft;
6. screens for both machines in the direction of game screens ([docs#190](https://github.com/Arffornia/docs/pull/190)) (direction A
   with B's glass tank gauge, owner 2026-12-17, logged in docs#190) and the alternative hint line;
7. `/arffornia slice kit <name>`: an admin command, config-gated to staging and the slot like the account
   reset (Mods#221). It gives the kit's inventory from `slice.json`, item by item, and completes the
   milestones before it through the same Elevator and website completion path as a player (ADR 0017), so
   website timestamps stay true. Kits: `stage2-start` (stage 1 complete, Elevator built by the agent
   beforehand on the slot), `vessel-parts` (the vessel's casing blocks), `stage2-mid`;
8. Assets: concept tournament (`visual-tournament`) under the press design constraints, Brian's pick (D7),
   Blockbench, evaluator 7/10 or more;
9. tour end message and slice guide: Mekanism is optional for now; one alternative per basic named.

Each machine starts from the M1 process sheet, so no new concept round follows Brian's pick (log 2026-12-16).

Verify, from the Mods worktree:

- `nix develop -c make check`;
- `./gradlew runGameTestServer --no-daemon -Dorg.gradle.jvmargs=-Xmx2g` → `All N required tests passed`,
  including `sliceLadder*`, `sliceKitOnlyOnTestProfiles`, `pressRunsOnFirebox`, `vesselRunsOnFirebox`,
  `noBaseRouteNeedsCreateRotation` (asserts the drive type only; items are `base_route_mod_scope`'s job)
  and the three codec tests;
- `nix develop -c make gui-lint-check`.

**M6. Slice dump, proofs and persona simulation** (docs; needs the single game slot for the dump).

- 6a. Slice pack and dump (D5). Build a Provisioning branch `slice/2026-12` with only the slice content mods
  plus libraries and QoL. Never merge it. Check its FTB Chunks force-load config and write the answer to
  the spec. Take `/arffornia dump recipes` on a local server with the M5 mod build, under the shared lock:
  `systemd-run --user --unit=arf-slice-dump -p MemoryMax=6G timeout 20m …`. Copy the dump to
  `/home/brian/Documents/arffornia/ops/dumps/<date>-slice/` with a `SHA256SUMS` file. Check hopper
  automation of the imbuement chamber and cooking pot in that server run. Stop it after; the unit list must
  be empty. Commit the trimmed slice graph fixture: `tests/fixtures/slice-graph.json.gz` in docs.
- 6b. Proofs: `make slice-check DUMP=<slice dump path> SLICE=…` → the zeros of the acceptance criteria.
  Equivalence: `progression-check` of the slice snapshot against the slice dump and against the full dump
  with `RECIPES=`, same verdicts; then `make progression-generate DUMP=<full dump> RECIPES=<slice recipes>`
  → 370/370, with a diff against v6 that touches only the basics' recipes. That output is the full graph
  v7 of D4(a). CI target `slice-check-fixture` added to `test-scripts`. Amend the spec if a number moved.
- 6c. Persona simulator: `scripts/persona_sim.py`, deterministic and stdlib only, `make slice-sim`.
  - Inputs: snapshot, compact graph, throughput register, `persona-targets.json`, machine counts per team,
    and effort minutes per milestone estimated from recipe depth, hand steps, machine builds and counts
    against throughput. Effort is written into the snapshot, ending `effort: null` for the slice.
  - Output: a per-persona and team timeline (minutes to each milestone, stage and session), idle gaps, first
    delivery time after the Elevator, hand-craft counts, machine queue time, and which alternatives each
    persona takes. JSON and Markdown.
  - Calibration: the tour's CI playthrough times are scripted-bot times, so they are a lower bound for
    humans. Spec 023 telemetry replaces them if any exists. Every other number is marked as an estimate.
  - A separate evaluator agent sees only the report and the spec targets, and gives a verdict per target.
  - Verify: `make test-scripts` (`PersonaSimTest` on a three-milestone fixture with known answers, and a
    two-player fixture that queues on one machine); `make slice-sim` → every target `ok`. Two rounds below
    target on the same point: stop, change the method, and ask Brian with options.

**M7. Display** (Website, docs; S).

- Fix `mod-tags.json`: drop `botania`, `bloodmagic` and `ars_additions`; tag the slice-relevant untagged
  mods; tag `createaddition`; drop `mod_id` on the tutorial graph.
- Map the tags to Brian's words in the viewer legend and on `/mods` (agriculture = farming,
  energy = power).
- Show `requires_machine` and, if present, the `alternatives` on milestone cards, only while the card stays
  readable (log 2026-12-08).
- Add stage names in FR and EN.

Verify: docs `make test-scripts`; Website `make check`, plus a Playwright spec that loads `/progression`
with the slice snapshot fixture and finds a category chip, a machine badge on a card, and FR stage names.
A screenshot evaluator judges card density at 100 % zoom in FR and EN, 7/10 or more.

**M8. Deploy to the test slot and the agent's own playtest** (Website, Playtest; infra read-only).

1. Save v6: `curl -fsS https://staging.arffornia.com/api/progression/model > evidence/v6-model.json` and
   `jq -S 'del(.id,.published_at,.note)' evidence/v6-model.json | sha256sum > evidence/v6.sha256`. The
   exact field names to strip are read from the API first.
2. Per D5, import and publish the slice snapshot on the staging pod (namespace and deployment from the
   infra repo, read-only):
   `kubectl -n <ns> cp docs/specs/NNN-playable-slice/slice-snapshot.json <pod>:/tmp/slice.json` (the snapshot as re-proven in M6b), then
   `kubectl -n <ns> exec <pod> -- php artisan progression:import-draft /tmp/slice.json` → 0 errors, then
   `… progression:publish-draft --note "playable slice playtest"`. Confirm the datapack serves the slice
   locks.
3. `playtest up` with the slice Provisioning ref and the M5 mod tag. Build the Elevator for `stage2-start`.
4. The agent plays each of Brian's sessions below with the same kits, as admin and non-admin, in FR and EN,
   and times each one. A session over its budget is cut or re-kitted before it reaches the status page.
5. The evaluator sees only the screenshots and on-screen text. For each screen it says what the player
   does next and where.
6. Check that the website records a completion time per milestone (the field behind the Elevator
   completion API). Until checked, "Brian does not time anything" is "non vérifié"; the agent's log is the
   fallback.

Verify:

- `curl -fsS https://staging.arffornia.com/api/progression/model | jq '.milestones|length'` → the slice
  count;
- `nc -zv test.arffornia.com 25566`;
- the screenshot folder and session timings linked in the evidence;
- the evaluator verdict 7/10 or more on every screen.

Restore, after Brian's sessions and the D5 window: the same `kubectl cp`, `import-draft` and
`publish-draft --note "restore v6 after slice playtest"` with `evidence/v6-model.json`. This creates a new
snapshot id with v6's content, not v6 itself. Verify: the count is 370 and the stripped sha256 equals
`evidence/v6.sha256`. Progress recorded on staging during the window: milestone ids shared with v6 keep
their progress; slice-only ids are orphaned, so the test accounts are reset with the Mods#221 account reset.

**M9. Brian plays** (owner). Protocol below. His verdicts go to the decisions log, and each follow-up gets
an issue. Then the plan closes, or a second slice round starts with the changes.

### What Brian tests, and how

Everything below goes on the status page as one French "à tester" block. The page carries the address,
times and the form, with no internal terms. Session lengths are budgets; M8 times each one with the agent
run before the block is posted.

- **Before.** The launcher's beta profile on `test.arffornia.com:25566`. The slot sleeps 03:00-07:00. Three
  sessions: 1.5 h, 1.5 h and 45 min. An optional session 0 replays the tour and stage 1 on a fresh account
  if Brian wants to judge them again; it is not needed for the slice.
- **Session 1: the start of stage 2.** Kit `stage2-start` (stage 1 complete, Elevator built) and kit
  `vessel-parts`. First stage 2 delivery, build the heavy press and the vessel, make one Polymer Plate by
  the base route, then once with Create rotation and glue. Check:
  - Did you know at every moment what to do next?
  - Did the machine show what it does without opening a guide?
  - Did you find the alternative in game, did it feel worth it, and did anything feel forced?
- **Session 2: the middle and the end.** Kit `stage2-mid` and play to the module delivery. Check:
  - Ars Source and Farmer's Delight compost really feed Arffornia parts;
  - the categories are visible on the website graph.
- **Session 3: the stage 3 preview.** Open the preview, craft canvas, see the Polymer Plate get cheaper.
  Check: name one stage 3 thing you would build next, and why.
- **Form.** For each of the points above, a score out of 10 and one free sentence.
- **Bar.** Below 7/10 on a point means no rollout to staging's main graph. The agents rework that point and
  ask him again only with a changed method.

## Progress

- [x] (2026-12-16 UTC) Plan drafted from the four burst reports, the beta 1 gap list, the handoff of
      2026-12-16, the decisions log, specs 017/026/028 and ADR 0016. Slice counts measured on the docs#168
      proposal
- [x] (2026-12-16 UTC) Revision 2 after two independent critiques (5.5 and 5/10). `DUMP16` copied to a
      durable workspace path with checksums
- [x] M0 decisions: D1, D6 and D2's mod (owner, 2026-12-16); D2's tour part, D3, D4, D5, D7, D8 (agent,
      delegation of 2026-12-21, reversible). Open for Brian: the look of the vessel and the press, on images
- [ ] M1a slice spec draft · M1.5 pre-proof on overrides · M1b spec merged
- [ ] M2a docs#155 · M2b slice mode · M2c machines and drives
- [ ] M3 alternatives in data and proof
- [ ] M4 cheap lints and throughput cap
- [ ] M5 Mods machines, codec, routes, ladder test, kits, discovery; Assets models
- [ ] M6 slice dump, proofs in CI, persona simulator
- [ ] M7 display
- [ ] M8 deploy, timed agent playtest, v6 restore
- [ ] M9 Brian's playtest
- [ ] Docs, AGENTS.md and rules updated, or "unchanged: <reason>"
- [x] PR opened: this plan (draft), docs#183

## Decision log

| Date | Decision | Options considered | Why | Decided by |
|---|---|---|---|---|
| 2026-12-16 | A plan, not code: several owner choices change content and the full graph | implement now / plan first | Brief rule: do not pick for Brian when the vision leaves a real choice | agent (reversible) |
| 2026-12-16 | Slice ends at the stage 2 module plus a stage 3 preview, not the Matrix Core | to Seed Core / to Relay Core / to Matrix Core | The Matrix Core needs 8 mods by design. Stage 1 alone shows no slice mod beyond the tour | agent (reversible) |
| 2026-12-16 | The slice gets its own snapshot and its own proof run, not a filter of the full graph | own snapshot / filter v6 | Stage thresholds are a share of a stage's milestones, and only 10 of the 60 stage 2 milestones are slice graphs (docs#168 proposal) | agent (reversible) |
| 2026-12-16 | Base-route rule restated: tour-mod items allowed when the tour reached them; no Ars, Farmer's Delight or off-slice item; firebox only; Relay Core osmium is the logged exception | keep "forces no mod" / restate | Revision 1's rule was false for three of four basics (critique 2) | agent (reversible) |
| 2026-12-16 | Growth Matrix base is bone meal; Farmer's Delight compost becomes alternative F | compost base by log 2026-12-08 / bone meal base | Log 2026-12-08 is about power, not items, and the Growth Matrix enters every Relay Core, so a compost base forces Farmer's Delight on every team (critique 2) | agent (reversible; Brian may ask for the exception) |
| 2026-12-16 | **D1. Magic mod: (a) Ars Nouveau.** | (a) Ars Nouveau: deepest mechanics, own automation, ties to farming via sourcelinks and Ars Delight. (b) Theurgy: most realistic (real proto-chemistry, sal ammoniac fluid), but weak graph, less "magic" for a newcomer, transmutation leak risk | **(a)**, Theurgy as the second magic mod later | owner, [decision log](../../decisions/log.md) |
| 2026-12-16, 2026-12-21 | **D2. Agriculture mod: Farmer's Delight. Tour mods after the tour: (a), Mystical Agriculture keeps its two stage 2 milestones and Mekanism stays optional.** | (a) Farmer's Delight; Mystical Agriculture keeps its two stage 2 milestones as a small fifth graph; Mekanism has no stage 2 milestone, its later locks are `kept`, and it appears as alternative M. (b) Mystical Agriculture as the agriculture pick. (c) (a) and drop Mekanism from the tour (rewrite of the tour) | **(a)**: real crops and fibres for real parts, Create already automates it, and the farming persona gets more milestones; (c) reopens two merged tours | owner for the mod (decision log, 2026-12-16); tour-mod part: agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible |
| 2026-12-21 | **D3. New Arffornia machines in the slice: (a), chemistry vessel and heavy press, no Ars Source drive for now.** | (a) Two: chemistry vessel and heavy press. (b) One: chemistry vessel only, with laminate and ring in the Assembler. (c) Three: (a) plus the Engraving Bench for an AE2-side etched plate. Ars Source as a fourth drive: yes / no | **(a)**, Source drive **no** in the slice (a fourth drive doubles GameTests and screens; add it later). Each new model costs art rounds, and (c) adds one for a stage 3 item | agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible |
| 2026-12-21 | **D4. Stage 2 basics: (a), slice-native routes under the base-route rule, in the full graph too.** | (a) Slice-native routes in Arffornia machines become the base, and the Oritech and Industrial Foregoing recipes move into the Assembler as alternatives, in the **full** graph too. (b) Slice-only routes; the full graph keeps the current recipes | **(a)**: today's recipes force Oritech and IF, against log 2026-12-09 (2). Cost: spec 026 and the personas doc are amended (M1a), the full graph's stage 2 is regenerated and re-proven (M6b), which makes a full graph v7. v7 would replace the v6 Brian is to publish to production (G30); that publish stays his | agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible |
| 2026-12-21 | **D5. How the slice reaches the slot: (a), reduced pack on a branch, slice graph published on staging, then v6 restored.** | (a) A Provisioning branch with only the slice content mods. The slice snapshot is published on staging for the playtest window, then v6's content is restored. (b) Full pack plus the slice snapshot: off-slice mods are free, so Brian can bypass gates. (c) Website support for one snapshot per server profile (M work, Website and infra) | **(a)**: the slot reads staging's API (ADR 0016), and staging deploys are agents' (log 2026-12-15). Tradeoff: staging shows the slice graph for a few days, and test accounts are reset after | agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible |
| 2026-12-16 | **D6. Where a multi-mod requirement may sit: (a), only on alternative recipes.** | (a) Only on alternative recipes. Machines and base recipes run on the firebox under the base-route rule. (b) A machine may need two mods when it serves both | **(a)**: it is the only reading compatible with log 2026-12-09 (2) and (3). The cross-mod spec may settle it first; this row then points there | owner: "a machine never requires another mod's energy in its base recipe; it may in an alternative" (decision log, spec 029 D1) |
| 2026-12-21 | **D7. Process sheets of the two machines: vessel (a), steam digester; press (a), horizontal toggle press.** The process only: the look waits for Brian's pick on images | Vessel: (a) closed steam digester with an open-pan mode, brick firebox, copper vessel; (b) open reaction vat. Press: (a) horizontal toggle press; (b) ram under a low crown with a side accumulator. Both at 3 blocks or less | Vessel **(a)**: glue and tannin are pressure-digestion processes. Press **(a)**, the horizontal toggle press: lower, so it keeps the low silhouette, and the toggle linkage reads as a press from outside. Precedent: the Assembler process sheet was an owner pick (log 2026-12-16) | agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible |
| 2026-12-21 | **D8. Slice numbers: threshold 0.6, module sized by simulation, first delivery 20 min after the Elevator.** | Stage threshold: 0.6 / 0.8. Module: the generator rule (about 63 Relay Cores) / sized by M1.5 to fit the slice length target (expected 4 to 8). Newcomer target: first delivery 20 min after the Elevator is built (G3) / 60 min after the tour (I12, docs#107) | **0.6**, sized module, **20 min after the Elevator**: 0.8 makes Create unskippable; 63 Relay Cores is days of play; the Elevator costs 1-2 h by owner decision and is never gifted, so a clock started at the tour end cannot be met | agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible |

## Review notes

Revision 2 applies both critiques. Points rejected or applied differently:

- Critique 1 asked to replace Create zinc with a vanilla metal. Applied as copper and iron in the base, with
  zinc kept as alternative Z: Volta's zinc couple then becomes a reason to use Create, not a requirement.
- Critique 1 asked for a canvas woven in the Assembler. Paper is used instead (critique 2's proposal):
  paper-grade phenolic laminate is historically exact and needs no new item. Canvas stays Farmer's
  Delight's, as alternative F.
- Critique 1 proposed an Ars enchanting apparatus route for the Energy Lattice. The apparatus is in the
  stage 3 preview, so it cannot serve a stage 2 basic. The imbuement chamber (stage 2) carries the magic
  route instead.
- Critique 1 proposed Farmer's Delight beeswax or tallow for the waxed wire. Base wax is vanilla honeycomb
  already, and Farmer's Delight has no wax or tallow item in the 16 Dec dump (`items.jsonl`, 0 matches). The
  farming routes sit on the Growth Matrix and the Polymer Plate.
- Critique 2 asked for Session 1 at 3 h or from a "stage 1 complete" kit. The kit is taken; the session
  stays 1.5 h, and a third short session carries the stage 3 preview, because Brian asked for short play
  sessions.
- Critique 2 asked to keep `graph_share` as a warning. Done, and the "never forced" intent moved to the new
  error `graph_unskippable`, which is the check that actually fails when a graph cannot be skipped.
- Critique 1's "one player feeding everyone's deliveries" is not an exploit: deliveries are per team by
  design.

## Verification evidence

```text
$ python3 -I (read-only) over /tmp/arffornia-proposal.json, docs#168 proposal of 16 Dec, 370 milestones
stage 1: 7 milestones, graph tutorial 7
stage 2: 60 milestones; slice graphs: create 3, ae2 1, ars_nouveau 2, farmersdelight 2,
         mysticalagriculture 2 (mekanism 3, not a slice graph after the tour)
stage 3: 43 milestones; create 3, ae2 1, ars_nouveau 1, farmersdelight 1, mysticalagriculture 1

$ (cd /home/brian/Documents/arffornia/ops/dumps/2026-12-16 && cat SHA256SUMS)
f03eba65fc1773b30d95060f35719d4fa9f0d603392a40c02b9b25b2c4404e55  nopack/items.jsonl
a64100343de8d0d5d44e54344c13e5e586867c2b1288225689285422bd6b6cac  nopack/recipes.jsonl
96a1b61057147628889670b545b02f8c60eec670c31e6996852223f7df37c9cc  nopack/summary.json
17c25b66640e0688ae025eec9c7258ad61d2dfe21f295c8568c38d661ed28abc  nopack/tags.json
5ec2710b35a8dcc58fe26dc72a48abaa0d536241d9a094b5e1dcfe8e9a180c04  proposal-docs168.json
```

- Tests added: none yet. Planned: `SliceModeTest`, `MachineDriveTest`, one alternative fixture per rule,
  `PersonaSimTest`, `SliceLadderGameTest`, the press, vessel and codec GameTests, and a Playwright
  `/progression` slice spec.
- Manual / e2e evidence: none yet.
- Static proof on `DUMP16`, 2026-12-21, `make slice-proof` of docs#194 (not merged), Arffornia recipes overlaid from
  Mods `9c9f511`: **not a clean verdict**. The command prints 21 of 21 slice milestones and 370 of 370 for the full
  pack, but only because the checker lets craftable Mystical Agriculture seeds count as found in the world:

| Measure, seeds with an infusion recipe no longer free | Slice | Full pack |
|---|---|---|
| Same tree, only `fluix_seeds` corrected | 19 of 21 | 350 of 370 |
| Same tree, all 106 seeds corrected | 17 of 21 | 274 of 370 |
| Tree generated again with the corrected list | cut stops: `create/millstone` and `create/encased_fan` are gone | 326 of 352, base recipes only 313 |
| Same, certus quartz crystal also a world item | cut stops: `create/millstone` and `ae2/charger` are gone | 332 of 356, base recipes only 320 |


## Surprises and follow-ups

- The slice has a likely deadlock at the AE2 charger, hidden by the free seeds: `ae2/charger` asks for wireless
  boosters, which need fluix, which needs charged certus, whose only slice recipe runs in the charger that milestone
  unlocks. Five `tutorial/first_storage` unlocks (drive, terminal, glass cable, both cores) wait for the same fluix.
  Loot is not modelled, so a real slice dump must confirm it. Options: open the charger before `first_storage`, or
  change that delivery and those unlocks. Next for M2: correct `WORLD_TAGS`, then settle this content. Evidence:
  review of docs#194, 2026-12-21.
- No shipped alternative runs in the slice yet (0 of 7: each needs a mod outside it), so the slice shows no mod
  interaction before spec 029 item a5.

- The two research reports disagree on the new machines: Steam Digester and Hydraulic Press, against
  Reaction Vat, Engraving Bench and Drop Forge. They describe the same two processes, chemistry and heavy
  forming, so this plan names them by role and leaves the names to the machine catalogue (D7). Evidence:
  `slice-candidates.md` section 4, `machine-inventory.md` 4.1.
- The test slot has no website of its own: it reads staging's API (ADR 0016). So "slice on the slot only,
  staging untouched" is impossible without D5 (c). Evidence: ADR 0016, Decision table.
- The kits and quests catalogue has 21 of 60 quests the mod cannot evaluate (`kits-quests.md`). The slice
  avoids path quests for that reason and teaches alternatives through JEI, screens and guide pages; a
  follow-up after G11 can add slice quests.
- Spec 026's stage 2 module (about 63 Relay Cores) and the personas doc (200) disagree. The slice sets its
  own module in D8 and M1a amends both documents.
- Revision 1 gated canvas at stage 3 while two stage 2 base routes needed it. Revision 2 uses paper, and
  canvas is a stage 3 reward that makes a stage 2 part cheaper.
- Settled in M1.5 (static) and M6a (in game), no longer M6 only: reachability of Create zinc, Mekanism tin
  and salt before stage 2; hopper automation of the Ars imbuement chamber and of the Farmer's Delight
  cooking pot. Non vérifié today.
- `DUMP16` lived in a session scratchpad, cleared on reboot. It is now under `ops/dumps/2026-12-16/` in the
  workspace, uncommitted (77 MB); M2a uploads it as a release asset.
