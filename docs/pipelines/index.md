# Pipelines

A pipeline is a repeatable path from an idea to something a player, the owner or an agent uses: a machine model, a
recipe pack, a release, a quest. This section lists every Arffornia pipeline, how it runs, where it is weak, how to
improve it, and which pipelines are still missing.

**Sources.** The [pipelines inventory](../research/pipelines-2026-12/pipelines-inventory.md), the
[pipelines state-of-the-art report](../research/pipelines-2026-12/pipelines-sota.md) and the
[innovation report](../research/pipelines-2026-12/innovation.md) of the 2026-12-16 research burst, read against
`origin/main` of each repo, the [decisions log](../decisions/log.md) and the open `harness-feedback` issues of
agent-kit (#19 to #33, checked 2026-12-16). **Not verified:** apart from the docs `make check` noted in the
catalogue, no stage or gate below was run for this page. A gate listed here exists in a Makefile, skill or CI file.

## What matters to players first

Work in this order. Only the first block reaches a player; everything else serves it.

| Order | Pipelines | What the player feels |
|---|---|---|
| 1 | [M1 roster](missing.md#m1-machine-and-component-roster) | few shared machines whose function fits what they make |
| 2 | [M2 alt recipes and balance](missing.md#m2-alternative-recipes-and-balance) | optional multi-mod routes that pay off and are never required |
| 3 | [M4 vertical slice](missing.md#m4-vertical-slice-integration), with M3, C1, C4, V2, V6, V7 | a playable Create + AE2 + magic + farming slice |
| 4 | [M5 kits](missing.md#m5-kits-authoring), [M6 quests](missing.md#m6-quests-authoring) | guidance after the tutorial |

- **Slice-critical** (column below): M1, M2, M3, M4, M13, C1, C4, V2, V6, V7. Ranked changes are in
  [Improvement plan, ranked priorities](improvement-plan.md#ranked-priorities).
- **Parked until the slice is playtested:** M7, M8, M10, M11, M12. Do not start them; the cap of 5 items in
  progress and "Bêta 1 first" apply.
- **X1 to X6 are harness hygiene.** They cut owner review rounds but give no player value, so they never take an
  in-progress slot from the slice.

Player protections the slice must prove (details in [M2](missing.md#m2-alternative-recipes-and-balance) and the
[alt-recipe proofs](improvement-plan.md#alternative-recipe-proofs)):

| Protection | Gate |
|---|---|
| Never forced | every milestone completable with alt recipes, alt-only machines and their fluids removed, on the neutral drive |
| Every play style | each milestone reachable by a tech, a magic and a farming route; gating machines accept a non-tech drive. This answers the tech-first example "Create rotation plus a fluid": that machine is an alt, never the base route |
| No exploit loop | no cycle with net yield above 1 across the slice mods, energy priced through `cost_units.json` |
| Rewarded, not overpowered | cost band, renewability priced, no dominant route (blocking), each alt best for at least one persona |
| Readable | the recipe viewer labels alts "Alternative, optional, needs X + Y" |
| Groups | per-team progression, 2-hour session goals with a checkpoint reward, a server budget per multiblock |

## The one rule: spec first

Every review round the owner does costs more than any amount of agent time spent before it. The Assembler went
through six rejected concept directions and the machine screens through several rounds, because no process sheet
came first. The fix is upstream, not in the judge. Read [Spec-first quality](spec-first.md) before any other page
here.

## How the pipelines chain

```mermaid
flowchart LR
    idea["Ideation and<br/>player feedback"] --> design["Game design:<br/>roster, components,<br/>alt recipes"]
    intake["Mod intake"] --> design
    design --> balance["Balance and<br/>cost proofs"]
    balance --> graph["Progression graph<br/>generator + checks"]
    design --> items["Arffornia items"]
    design --> visual["Visual pipelines:<br/>concept, model, GUI, icon"]
    items --> code["Mod code:<br/>machines, recipes, GameTests"]
    graph --> code
    visual --> code
    code --> content["Kits, quests,<br/>events, shop"]
    content --> slice["Vertical slice<br/>playthrough"]
    slice --> release["Release and<br/>playtest slots"]
    release --> feedback["Telemetry and<br/>player feedback"]
    feedback --> idea
    classDef missing stroke-dasharray: 5 5
    class idea,intake,design,balance,items,content,slice,feedback missing
```

Dashed boxes do not exist yet as repeatable pipelines (E), or exist only as a document or a spec (C, D). They are
designed in [Missing pipelines](missing.md).

## Catalogue

Maturity: **A** runs with automated gates; **B** runs, gates are partly manual; **C** a document or one-off, not a
repeatable tool; **D** specified, not built; **E** missing. A row is graded A only once its gates were run and
recorded under "Last verified"; an unverified A is capped at B and marked "(A claimed)".

| ID | Pipeline | Repo and owner path | Maturity | Last verified | Slice | Page |
|---|---|---|---|---|---|---|
| H1 | Code delivery: ticket to merged PR | agent-kit skills `work-ticket`, `review`, `publish`, hooks | B (A claimed) | not run | | [Harness](harness.md#h1-code-delivery) |
| H2 | Harness improvement loop | agent-kit `harness-feedback`, `harness-audit`, `automations/` | B | not run | | [Harness](harness.md#h2-harness-improvement-loop) |
| H3 | Visual tournament | agent-kit `skills/visual-tournament` | B | not run | | [Harness](harness.md#h3-visual-tournament) |
| H4 | Framing, challenge, planning, handoff | agent-kit `cadrage`, `challenge`, `exec-plan`, `prio`, `handoff` | B | not run | | [Harness](harness.md#h4-framing-challenge-planning-handoff) |
| V1 | Concept images (image lab) | Assets `tools/pix/round.sh`, `tools/concepts/`, image-generation-lab | B | not run | | [Visual](visual.md#v1-concept-images) |
| V2 | Machine model P0 to P6 | Assets skill `machine-model`, `tools/pix/phase.mjs`, `tools/lint` | B until X1, X3, X6 are fixed | not run | yes | [Visual](visual.md#v2-machine-model-p0-to-p6) |
| V3 | Cosmetics and pets | Assets skill `cosmetic-pet`, `tools/wardrobe/` | B (A claimed) | not run | | [Visual](visual.md#v3-cosmetics-and-pets) |
| V4 | Item and UI icons | Assets `tools/pix/items/icon.mjs`, `tools/icons/iso`; Website `scripts/icons` | C | not run | | [Visual](visual.md#v4-item-and-ui-icons) |
| V5 | Renders and website hero | Assets `render/build.mjs`, `tools/scenes/website-hero` | B | not run | | [Visual](visual.md#v5-renders-and-website-hero) |
| V6 | GUI mockups | Assets `ingame-ui-mockup/` (uncommitted) | C | not run | yes | [Visual](visual.md#v6-gui-mockups) |
| V7 | In-game GUI QA | Mods `make screens`, `gui-lint`; skills `mc-ui-check`, `mc-ux-gate` | B (A claimed) | not run | yes | [Visual](visual.md#v7-in-game-gui-qa) |
| V8 | Zones | Mods `tools/build`; skill `mc-zone-build` | B | not run | | [Visual](visual.md#v8-zones) |
| V9 | Machine scenes | Mods `make scene` | B | not run | | [Visual](visual.md#v9-machine-scenes) |
| C1 | Progression graph: dump to recipe pack | Mods `/arffornia dump recipes`; docs `scripts/`; Website editor | B (A claimed) | docs `test_*.py` only, see R5 | yes | [Content](content.md#c1-progression-graph) |
| C2 | Persona playthroughs | docs `specs/017-progression-model/personas-and-playthroughs.md` | C | not run | via M4 | [Content](content.md#c2-persona-playthroughs) |
| C3 | Tutorials and first hour | Mods `tutorials`, `make playthrough`, CI `playthrough.yml` | B (A claimed) | not run | | [Content](content.md#c3-tutorials-and-first-hour) |
| C4 | Mod machines (code) | Mods skill `mc-machine`, `mc-gametest`, datagen | B (recipe-to-datagen link is manual) | not run | yes | [Content](content.md#c4-mod-machines-code) |
| C5 | Achievements, crates, rewards | Website seeders; Mods tests | B | not run | | [Content](content.md#c5-achievements-crates-rewards) |
| C6 | Guide and wiki | Mods guide source; Website `scripts/wiki-sync.sh` | B | not run | | [Content](content.md#c6-guide-and-wiki) |
| C7 | Translations | agent-kit `i18n-sync`; Website `make lint-i18n`; Mods `LangFilesTest` | B | not run | | [Content](content.md#c7-translations) |
| C8 | Paths, kits and quests | Website `resources/paths`, `resources/kits`; spec 027 | D | not run | | [Content](content.md#c8-paths-kits-and-quests) |
| R1 | Mod release | Mods `prerelease.yml`; agent-kit `release-notes` | B | not run | | [Release and ops](release-ops.md#r1-mod-release) |
| R2 | Modpack change | agent-kit `modpack-change`; Provisioning `make indexes locks` | B | not run | | [Release and ops](release-ops.md#r2-modpack-change) |
| R3 | Launcher build and release | Launcher `make check`, `make smoke`, `beta.yml`, `release.yml` | B (A claimed) | not run | | [Release and ops](release-ops.md#r3-launcher) |
| R4 | Playtest slots | Arffornia_Playtest `playtest up <pr>`, `checklists/` | B | not run | | [Release and ops](release-ops.md#r4-playtest-slots) |
| R5 | Docs and architecture | docs `make check`, skill `noodle-arffornia` | A | 2026-12-16: `make check` tests and Noodle lint green; `mkdocs build --strict` green via a nix shell (the devShell lacks mkdocs, agent-kit#29) | | [Release and ops](release-ops.md#r5-docs-and-architecture) |
| R6 | Board sync | docs `scripts/sync_board.py`, `chantiers.py` | B | not run | | [Release and ops](release-ops.md#r6-board-sync) |
| R7 | Ideation (one-off) | docs `research/opportunity-landscape-2026-12/` | C | n/a | | [Release and ops](release-ops.md#r7-ideation-one-off) |
| M1 | Machine and component roster | none | E | n/a | yes | [Missing](missing.md#m1-machine-and-component-roster) |
| M2 | Alternative recipes and balance | none | E | n/a | yes | [Missing](missing.md#m2-alternative-recipes-and-balance) |
| M3 | Arffornia items (mod items) | none | E | n/a | yes | [Missing](missing.md#m3-arffornia-items) |
| M4 | Vertical slice integration | none | E | n/a | yes | [Missing](missing.md#m4-vertical-slice-integration) |
| M5 | Kits authoring | spec 027, `check-content` not built | D | n/a | | [Missing](missing.md#m5-kits-authoring) |
| M6 | Quests authoring | spec 027, no generator, no mod consumer | D | n/a | | [Missing](missing.md#m6-quests-authoring) |
| M7 | Events and live loop | none | E | n/a | parked | [Missing](missing.md#m7-events-and-live-loop) |
| M8 | Shop and cosmetic catalogue | none | E | n/a | parked | [Missing](missing.md#m8-shop-and-cosmetic-catalogue) |
| M9 | Mod intake | spec 011 draft, decisions open, no tool | E | n/a | | [Missing](missing.md#m9-mod-intake) |
| M10 | Feature ideation and innovation loop | none | E | n/a | parked | [Missing](missing.md#m10-feature-ideation-and-innovation) |
| M11 | Player feedback loop | none | E | n/a | parked | [Missing](missing.md#m11-player-feedback-loop) |
| M12 | Sound and particles | none | E | n/a | parked | [Missing](missing.md#m12-sound-and-particles) |
| M13 | Mod categories shown to players | Website `/mods` tag chips and filter (`resources/js/mods.ts`); graph viewer tag filter bar and rows grouped by tag (`packages/progression-graph/src/tags.ts`); both from `mod-tags.json` | B (filter exists; node chips, alt tooltips and category names missing) | 2026-12-17: code read on Website `origin/main` | yes | [Missing](missing.md#m13-mod-categories-shown-to-players) |

Counts (milestones, GameTests) are not written here on purpose: each `make check` reports them.

## Cross-cutting problems (fix before the next art round)

X1 to X6 are harness hygiene: no player value, no slice slot. X7 is the gap the slice depends on.

| # | Problem | Fix |
|---|---|---|
| X1 | The installed agent-kit plugin dates from 2026-12-09 and has no `visual-tournament` skill, yet the Assets skills require it at P0. | Reinstall the plugin from agent-kit main at session start when its commit is behind (agent-kit#19). |
| X2 | Stale local checkouts. Dead worktrees still register `machine-model` and `cosmetic-pet` six times. | Prune worktrees after merge, pull local mains at session start. |
| X3 | The no-glow rule of 2026-12-16 is missing from `machine-model`, `cosmetic-pet` and the website hero README. | Patch the skills and add the code lint of [V2](visual.md#v2-machine-model-p0-to-p6), once the exemptions question below is answered. |
| X4 | Owner verdicts are not tied to a dated source (agent-kit#33). | Owner-verdict ledger, see [Improvement plan](improvement-plan.md#cross-cutting). |
| X5 | The judge is calibrated on 10 owner pairs. The research asks for 30 to 50 and 80 % agreement. | Log every rejected round as pairs. |
| X6 | P1 to P5 still gate on an absolute 7/10 score. Absolute VLM scores bunch at 6 to 7. | Pairwise against the previous phase plus YES/NO checklists. |
| X7 | No pipeline starts from game design. Every visual pipeline starts at "a machine to draw". | [M1](missing.md#m1-machine-and-component-roster) and [M2](missing.md#m2-alternative-recipes-and-balance). |

## Owner decisions needed

D6 is decided (owner, 2026-12-16, [decision log](../decisions/log.md)). The others are open for Brian; each has a recommendation.

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | **Open, for Brian.** Machine count. 2026-12-08 says "many big machines at many points of the graph"; the 2026-12-16 vision says "few shared machines". | (a) few distinct kinds (cap 6 to 8 for Bêta 1), each placed at many points; (b) a new row superseding 2026-12-08 | (a): both rows hold; log the cap |
| D2 | **Open, for Brian.** No-glow rule (2026-12-16) against live rows: Space Elevator lit rings, Smelter flames, tutorial particle trail. | (a) all superseded; (b) vanilla fire and functional lights exempt via a lint allowlist; (c) per row | (b): flames are fire, not glow; ask about the rings separately |
| D3 | **Open, for Brian.** Energy exchange rates for `cost_units.json`. | (a) derived from the pack's own generators (1 coal = X FE = Y SU·s = Z source); (b) hand-set | (a), with the owner checking the table once |
| D4 | **Open, for Brian.** Alt cost band and reward ceiling. Spec 029 proposes the bands (its D2): gain 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0, measured in raw cost per output | (a) 029's bands; (b) set after the first persona sim | (a), the checker of spec 029 already lints them |
| D5 | **Open, for Brian.** Product-class enum (see [M1](missing.md#m1-machine-and-component-roster)). | (a) the seven proposed classes; (b) fewer, merged | (a) |
| D6 | **Decided 2026-12-16: (a).** Slice mods. | (a) Create + AE2 + Ars Nouveau + Farmer's Delight; (b) Botania as the magic mod; (c) other | The first playable slice uses Create, AE2, Ars Nouveau and Farmer's Delight |
| D7 | **Open, for Brian.** Progression scope for groups and Discovery Bench credit. | (a) per team; (b) server-wide | (a), matching team-owned machines (2026-12-09) |

## Pages

- [Spec-first quality](spec-first.md): the spec ladder, acceptance blocks, the checklist compiler.
- [Harness pipelines](harness.md), [Visual pipelines](visual.md), [Game content pipelines](content.md),
  [Release and ops pipelines](release-ops.md): one section per pipeline.
- [Improvement plan](improvement-plan.md): state-of-the-art changes per pipeline, ranked.
- [Missing pipelines](missing.md): proposed designs.

## Review notes

Two independent critiques (scores 4/10 and 5/10) were applied on 2026-12-16. Rejected or changed points:

- **No new decisions-log row for "few machines".** The 2026-12-08 row ("many big machines at many points") and the
  2026-12-16 vision ("few shared machines") can both hold: few kinds, placed many times. Writing a superseding owner
  row without the owner would invent a decision, so it is D1 above.
- **Glow contradictions are not resolved here.** Only the owner can supersede the 2026-12-08 and 2026-12-09 rows; the
  lint carries an open note and the question is D2.
- **Group persona.** The 3-player team the critique asks for is covered by the existing Team player persona
  (4 members) of spec 017, rather than a new persona. A magic-and-farming persona is added as a proposal.
- **"X1 to X6 have no player value"** is kept as a scheduling rule, but they still matter: they cut the owner's
  review rounds, which is the one rule of this page.
- **Removing alts one by one** is dropped as redundant once the base-mods-only run passes, as the second critique
  argues.
- **mkdocs build.** `nix develop -c make check` passes its tests and Noodle lint but stops at mkdocs, missing from the
  devShell (agent-kit#29). `mkdocs build --strict` was run in a nix shell with mkdocs-material: 0 warnings.
