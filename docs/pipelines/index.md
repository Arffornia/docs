# Pipelines

A pipeline is a repeatable path from an idea to something a player, the owner or an agent uses: a machine model, a
recipe pack, a release, a quest. This section lists every Arffornia pipeline, how it runs, where it is weak, how to
improve it, and which pipelines are still missing.

**Sources.** The pipelines inventory, the pipelines state-of-the-art report and the innovation report of the
2026-12-16 research burst, read against `origin/main` of each repo, the decisions log and the open
`harness-feedback` issues of agent-kit (#19 to #33). **Not verified:** no stage or gate below was run for this page.
Where a page says a gate exists, it exists in a Makefile, skill or CI file. It was not executed here.

## The one rule: spec first

Every review round the owner does costs more than any amount of agent time spent before it. The Assembler went
through six rejected concept directions and the machine screens through three, because no process sheet came first.
The fix is upstream, not in the judge. Read [Spec-first quality](spec-first.md) before any other page here.

## How the pipelines chain

```mermaid
flowchart LR
    idea["Ideation and<br/>player feedback"] --> design["Game design:<br/>roster, components,<br/>alt recipes"]
    design --> balance["Balance and<br/>cost proofs"]
    balance --> graph["Progression graph<br/>generator + checks"]
    design --> visual["Visual pipelines:<br/>concept, model, GUI, icon"]
    graph --> code["Mod code:<br/>machines, recipes, GameTests"]
    visual --> code
    code --> content["Kits, quests,<br/>events, shop"]
    content --> slice["Vertical slice<br/>playthrough"]
    slice --> release["Release and<br/>playtest slots"]
    release --> feedback["Telemetry and<br/>player feedback"]
    feedback --> idea
    classDef missing stroke-dasharray: 5 5
    class design,balance,slice,feedback missing
```

Dashed boxes do not exist yet as pipelines. They are the core of the owner's vision of 2026-12-16 and are designed in
[Missing pipelines](missing.md).

## Catalogue

Maturity: **A** runs with automated gates; **B** runs, gates are partly manual; **C** a document or one-off, not a
repeatable tool; **D** specified, not built; **E** missing.

| ID | Pipeline | Repo and owner path | Maturity | Page |
|---|---|---|---|---|
| H1 | Code delivery: ticket to merged PR | agent-kit skills `work-ticket`, `review`, `publish`, hooks | A | [Harness](harness.md#h1-code-delivery) |
| H2 | Harness improvement loop | agent-kit `harness-feedback`, `harness-audit`, `automations/` | B | [Harness](harness.md#h2-harness-improvement-loop) |
| H3 | Visual tournament | agent-kit `skills/visual-tournament` | B | [Harness](harness.md#h3-visual-tournament) |
| H4 | Framing, challenge, planning, handoff | agent-kit `cadrage`, `challenge`, `exec-plan`, `prio`, `handoff` | B | [Harness](harness.md#h4-framing-challenge-planning-handoff) |
| V1 | Concept images (image lab) | Assets `tools/pix/round.sh`, `tools/concepts/`, image-generation-lab | B | [Visual](visual.md#v1-concept-images) |
| V2 | Machine model P0 to P6 | Assets skill `machine-model`, `tools/pix/phase.mjs`, `tools/lint` | A | [Visual](visual.md#v2-machine-model-p0-to-p6) |
| V3 | Cosmetics and pets | Assets skill `cosmetic-pet`, `tools/wardrobe/` | A | [Visual](visual.md#v3-cosmetics-and-pets) |
| V4 | Item and UI icons | Assets `tools/pix/items/icon.mjs`, `tools/icons/iso`; Website `scripts/icons` | C | [Visual](visual.md#v4-item-and-ui-icons) |
| V5 | Renders and website hero | Assets `render/build.mjs`, `tools/scenes/website-hero` | B | [Visual](visual.md#v5-renders-and-website-hero) |
| V6 | GUI mockups | Assets `ingame-ui-mockup/` (uncommitted) | C | [Visual](visual.md#v6-gui-mockups) |
| V7 | In-game GUI QA | Mods `make screens`, `gui-lint`; skills `mc-ui-check`, `mc-ux-gate` | A | [Visual](visual.md#v7-in-game-gui-qa) |
| V8 | Zones | Mods `tools/build`; skill `mc-zone-build` | B | [Visual](visual.md#v8-zones) |
| V9 | Machine scenes | Mods `make scene` | B | [Visual](visual.md#v9-machine-scenes) |
| C1 | Progression graph: dump to recipe pack | Mods `/arffornia dump recipes`; docs `scripts/`; Website editor | A | [Content](content.md#c1-progression-graph) |
| C2 | Persona playthroughs | docs `specs/017-progression-model/personas-and-playthroughs.md` | C | [Content](content.md#c2-persona-playthroughs) |
| C3 | Tutorials and first hour | Mods `tutorials`, `make playthrough`, CI `playthrough.yml` | A | [Content](content.md#c3-tutorials-and-first-hour) |
| C4 | Mod machines (code) | Mods skill `mc-machine`, `mc-gametest`, datagen | A | [Content](content.md#c4-mod-machines-code) |
| C5 | Achievements, crates, rewards | Website seeders; Mods tests | B | [Content](content.md#c5-achievements-crates-rewards) |
| C6 | Guide and wiki | Mods guide source; Website `scripts/wiki-sync.sh` | B | [Content](content.md#c6-guide-and-wiki) |
| C7 | Translations | agent-kit `i18n-sync`; Website `make lint-i18n`; Mods `LangFilesTest` | B | [Content](content.md#c7-translations) |
| C8 | Paths, kits and quests | Website `resources/paths`, `resources/kits`; spec 027 | D | [Content](content.md#c8-paths-kits-and-quests) |
| R1 | Mod release | Mods `prerelease.yml`; agent-kit `release-notes` | B | [Release and ops](release-ops.md#r1-mod-release) |
| R2 | Modpack change | agent-kit `modpack-change`; Provisioning `make indexes locks` | B | [Release and ops](release-ops.md#r2-modpack-change) |
| R3 | Launcher build and release | Launcher `make check`, `make smoke`, `beta.yml`, `release.yml` | A | [Release and ops](release-ops.md#r3-launcher) |
| R4 | Playtest slots | Arffornia_Playtest `playtest up <pr>`, `checklists/` | B | [Release and ops](release-ops.md#r4-playtest-slots) |
| R5 | Docs and architecture | docs `make check`, skill `noodle-arffornia` | A | [Release and ops](release-ops.md#r5-docs-and-architecture) |
| R6 | Board sync | docs `scripts/sync_board.py`, `chantiers.py` | B | [Release and ops](release-ops.md#r6-board-sync) |
| R7 | Ideation (one-off) | docs `research/opportunity-landscape-2026-12/` | C | [Release and ops](release-ops.md#r7-ideation-one-off) |
| M1 | Machine and component roster | none | E | [Missing](missing.md#m1-machine-and-component-roster) |
| M2 | Alternative recipes and balance | none | E | [Missing](missing.md#m2-alternative-recipes-and-balance) |
| M3 | Arffornia items (mod items) | none | E | [Missing](missing.md#m3-arffornia-items) |
| M4 | Vertical slice integration | none | E | [Missing](missing.md#m4-vertical-slice-integration) |
| M5 | Kits authoring | spec 027, `check-content` not built | D | [Missing](missing.md#m5-kits-authoring) |
| M6 | Quests authoring | spec 027, no generator, no mod consumer | D | [Missing](missing.md#m6-quests-authoring) |
| M7 | Events and live loop | none | E | [Missing](missing.md#m7-events-and-live-loop) |
| M8 | Shop and cosmetic catalogue | none | E | [Missing](missing.md#m8-shop-and-cosmetic-catalogue) |
| M9 | Mod intake | spec 011 superseded, no tool | E | [Missing](missing.md#m9-mod-intake) |
| M10 | Feature ideation and innovation loop | none | E | [Missing](missing.md#m10-feature-ideation-and-innovation) |
| M11 | Player feedback loop | none | E | [Missing](missing.md#m11-player-feedback-loop) |
| M12 | Sound and particles | none | E | [Missing](missing.md#m12-sound-and-particles) |

## Cross-cutting problems (fix before the next art round)

| # | Problem | Fix |
|---|---|---|
| X1 | The installed agent-kit plugin dates from 2026-12-09 and has no `visual-tournament` skill, yet the Assets skills require it at P0. | Reinstall the plugin from agent-kit main at session start when its commit is behind (agent-kit#19). |
| X2 | Stale local checkouts. Dead worktrees still register `machine-model` and `cosmetic-pet` six times. | Prune worktrees after merge, pull local mains at session start. |
| X3 | The no-glow rule of 2026-12-16 is missing from `machine-model`, `cosmetic-pet` and the website hero README. | Patch the skills and add the code lint of [V2](visual.md#v2-machine-model-p0-to-p6). |
| X4 | Owner verdicts are not tied to a dated source (agent-kit#33). | Owner-verdict ledger, see [Improvement plan](improvement-plan.md#cross-cutting). |
| X5 | The judge is calibrated on 10 owner pairs. The research asks for 30 to 50 and 80 % agreement. | Log every rejected round as pairs. |
| X6 | P1 to P5 still gate on an absolute 7/10 score. Absolute VLM scores bunch at 6 to 7. | Pairwise against the previous phase plus YES/NO checklists. |
| X7 | No pipeline starts from game design. Every visual pipeline starts at "a machine to draw". | [M1](missing.md#m1-machine-and-component-roster) and [M2](missing.md#m2-alternative-recipes-and-balance). |

## Pages

- [Spec-first quality](spec-first.md): the spec ladder, acceptance blocks, the checklist compiler.
- [Harness pipelines](harness.md), [Visual pipelines](visual.md), [Game content pipelines](content.md),
  [Release and ops pipelines](release-ops.md): one section per pipeline.
- [Improvement plan](improvement-plan.md): state-of-the-art changes per pipeline, ranked.
- [Missing pipelines](missing.md): proposed designs.
