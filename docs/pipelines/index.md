---
type: reference
status: current
audience: [admin, contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
sources: [docs/decisions/log.md, docs/specs/030-daily-orders-and-live-events.md]
---

# Pipelines

A pipeline is a repeatable path from an idea to something a player, the owner or an agent uses: a machine in game,
a recipe pack, a release, a quest, an event. This section lists **every** Arffornia pipeline in one format, rates
how automated it is, names who decides at each human step, and says what to improve first.

Every entry has the same fields: purpose, steps (diagram), **who decides** at each human step, gates, maturity,
where it lives, what is missing, and the top state-of-the-art improvement.

## How to read the maturity

| Maturity | Meaning |
|---|---|
| **Automated with checks** | runs from one command or CI, and gates fail the run when a rule breaks |
| **Partly automated** | some steps are scripts or CI; others are done by hand or judged by eye |
| **Manual** | a document, a habit or a one-off; nothing fails when it is skipped |
| **Spec only** | designed in an accepted or proposed spec, not built |
| **Missing** | no spec, no tool |
| **In progress** | an agent is designing it now; the entry is a placeholder |

**Verified.** Gates named here exist in a Makefile, skill or CI file on `origin/main` (checked 2026-12-17), unless marked "in PR". Only R5
(docs `make check`) and the slice proof of M4 were run for this page; every other gate is "not run here".

## Your example: a machine from idea to its screen in game

The machine pipeline is five catalogue entries chained. Colour = maturity of each step today.

```mermaid
flowchart LR
    idea["Idea"] --> place["Place in the graph:<br/>milestone, categories served"]
    place --> sheet["Spec + process sheet"]
    sheet --> cost["Recipes, crafts,<br/>cost and alternatives"]
    cost --> gpu["Concept images<br/>on the GPU (V1)"]
    gpu --> pick["Tournament,<br/>then Brian picks (H3)"]
    pick --> model["Blockbench model<br/>P1-P5 (V2)"]
    model --> physics["Physics lint:<br/>gears, stability, ports"]
    physics --> code["Mod code, datagen,<br/>GameTests (C4)"]
    code --> ingame["In game: scene,<br/>Brian's verdict (V9)"]
    code --> gui["Screen: open machine<br/>(V6)"]
    gui --> guiqa["Screen QA:<br/>FR/EN, 4 scales (V7)"]
    ingame --> sound["Sounds (M12)"]
    classDef auto stroke:#2e9e63,stroke-width:3px
    classDef part stroke:#d39e1e,stroke-width:3px
    classDef manual stroke:#8a8f97,stroke-width:3px
    classDef spec stroke:#d9534f,stroke-width:3px,stroke-dasharray:2 2
    classDef missing stroke:#d9534f,stroke-width:3px,stroke-dasharray:6 4
    class guiqa auto
    class gpu,pick,model,physics,code,ingame part
    class idea,sheet,gui manual
    class place,cost spec
    class sound missing
```

Green: automated with checks. Amber: partly automated. Grey: manual. Red dotted: spec only, tools in PR. Red dashed: missing.

| Step | Who decides | Where | State |
|---|---|---|---|
| Idea | Brian or an agent proposal | chat, docs issues | manual |
| Place in the graph | nobody yet | spec only: [M1 roster](missing.md#m1-machine-and-component-roster) | `machines.json` in [docs#184](https://github.com/Arffornia/docs/pull/184) and [docs#187](https://github.com/Arffornia/docs/pull/187), not merged |
| Spec and process sheet | an agent validates the sheet (owner rule) | `machine-model` skill P0, [spec-first](spec-first.md) | manual |
| Recipes, cost, alternatives | Brian: gain band (Q4) and energy exchange rates (Q3) | spec 029 checker [docs#187](https://github.com/Arffornia/docs/pull/187), slice proof [docs#194](https://github.com/Arffornia/docs/pull/194) | spec only; checker and proof in PR |
| Concept images | Brian picks among 2 or 3 finalists | [V1](visual.md#v1-concept-images), [H3](harness.md#h3-visual-tournament) | partly automated |
| 3D model and physics lint | lint and a fresh reviewer per phase; Brian at P6 | [V2](visual.md#v2-machine-model-p0-to-p6) | partly automated |
| Code and GameTests | CI | [C4](content.md#c4-mod-machines-code) | partly automated |
| Screen | Brian picks the direction | [V6](visual.md#v6-machine-screens-design), spike [Mods#244](https://github.com/Arffornia/Arffornia_Mods/pull/244) | manual |
| Screen QA | gui-lint, then `ux-evaluator` | [V7](visual.md#v7-in-game-gui-qa) | automated with checks |
| Sounds | nobody yet | [M12](missing.md#m12-sound-and-particles) | missing |

**Weakest links:** nothing places a machine in the graph before art starts, and nothing makes its sounds.

## Catalogue

Slice: needed for the first playable slice (Create, AE2, Ars Nouveau, Farmer's Delight; owner, 2026-12-16).

| ID | Pipeline | Maturity | Slice | Where it lives |
|---|---|---|---|---|
| [H1](harness.md#h1-code-delivery) | Code delivery: ticket to merged PR | Automated with checks | | agent-kit `work-ticket`, `review`, `publish`, hooks |
| [H2](harness.md#h2-harness-improvement-loop) | Harness improvement loop | Partly automated | | agent-kit `harness-feedback`, `automations/` |
| [H3](harness.md#h3-visual-tournament) | Visual tournament | Partly automated | | agent-kit `visual-tournament` |
| [H4](harness.md#h4-framing-challenge-planning-handoff) | Framing, challenge, planning, handoff | Manual | | agent-kit `cadrage`, `challenge`, `exec-plan`, `handoff` |
| [V1](visual.md#v1-concept-images) | Concept images on the GPU | Partly automated | yes | Assets `tools/pix/round.sh`, image-generation-lab |
| [V2](visual.md#v2-machine-model-p0-to-p6) | Machine model P0 to P6 | Partly automated | yes | Assets skill `machine-model`, `tools/lint` |
| [V3](visual.md#v3-cosmetics-and-pets) | Cosmetics and pets | Partly automated | | Assets skill `cosmetic-pet`, `tools/wardrobe` |
| [V4](visual.md#v4-item-and-ui-icons) | Item and UI icons | Manual | yes | Assets `tools/pix/items/icon.mjs` |
| [V5](visual.md#v5-renders-and-website-hero) | Renders and website hero | Partly automated | | Assets `render/build.mjs` |
| [V6](visual.md#v6-machine-screens-design) | Machine screens design (open machine) | Manual | yes | Assets `ingame-ui-mockup/` (uncommitted); spike Mods#244 |
| [V7](visual.md#v7-in-game-gui-qa) | In-game GUI QA | Automated with checks | yes | Mods `make screens`, `make gui-lint` |
| [V8](visual.md#v8-zones) | Zones | Partly automated | | Mods `tools/build`; agent-kit skill `mc-zone-build` |
| [V9](visual.md#v9-machine-scenes) | Machine scenes in a world | Partly automated | | Mods `make scene` |
| [C1](content.md#c1-progression-graph) | Progression graph: dump to recipe pack | Partly automated | yes | docs `scripts/`, Website `/admin/progression` |
| [C2](content.md#c2-persona-playthroughs) | Persona playthroughs | Manual | yes | docs spec 017 personas page |
| [C3](content.md#c3-tutorials-and-first-hour) | Tutorials and first hour | Automated with checks | | Mods `make playthrough`, CI `playthrough.yml` |
| [C4](content.md#c4-mod-machines-code) | Mod machines (code) | Partly automated | yes | agent-kit skills `mc-machine`, `mc-gametest`; Mods `make data` |
| [C5](content.md#c5-achievements-crates-rewards) | Achievements, crates, rewards | Partly automated | | Website seeders and lints |
| [C6](content.md#c6-guide-and-wiki) | Guide and wiki | Partly automated | | Mods guide; Website `scripts/wiki-sync.sh` |
| [C7](content.md#c7-translations) | Translations | Partly automated | yes | agent-kit `i18n-sync`; lang tests |
| [C8](content.md#c8-paths-kits-and-quests-today) | Paths, kits and quests (today) | Manual; checks in a draft PR | | Website `resources/paths`, `resources/kits`; Website#279 |
| [C9](content.md#c9-mod-categories-shown-to-players) | Mod categories shown to players | Partly automated | yes | Website `/mods` filter, graph tag filter |
| [R1](release-ops.md#r1-mod-release) | Mod release | Partly automated | | Mods `prerelease.yml`; agent-kit `release-notes` |
| [R2](release-ops.md#r2-modpack-change) | Modpack change | Partly automated | | agent-kit `modpack-change`; Provisioning |
| [R3](release-ops.md#r3-launcher-release) | Launcher release | Automated with checks | | Launcher `make check`, `make smoke` |
| [R4](release-ops.md#r4-playtest-slots) | Playtest slots | Partly automated | yes | Arffornia_Playtest `playtest up` |
| [R5](release-ops.md#r5-docs-and-architecture) | Docs and architecture | Automated with checks (run 2026-12-17) | | docs `make check` |
| [R6](release-ops.md#r6-board-sync) | Board sync | Partly automated | | docs `scripts/sync_board.py` |
| [R7](release-ops.md#r7-ideation-one-off) | Ideation (one-off) | Manual | | docs `research/opportunity-landscape-2026-12/` |
| [R8](release-ops.md#r8-website-release-to-production) | Website release to production | Manual (runbook) | | Website tag, infra bump, runbook |
| [R9](release-ops.md#r9-performance-budgets-benchmark) | Performance (budgets, benchmark) | Partly automated, in PR | yes | Mods `make perf`, `perf.yml`; [spec 032](../specs/032-performance-budgets.md) |
| [M1](missing.md#m1-machine-and-component-roster) | Machine and component roster | Spec only (data in docs#184, docs#187) | yes | docs `machines.json` (in PR) |
| [M2](missing.md#m2-alternative-recipes-and-balance) | Alternative recipes and balance | Spec only (spec 029 and checker in PR) | yes | docs#185, docs#187 |
| [M3](missing.md#m3-arffornia-items) | Arffornia items | Missing | yes | proposed: Mods datagen from catalogue rows |
| [M4](missing.md#m4-vertical-slice-integration) | Vertical slice integration | Partly automated (proof in PR) | yes | Mods#243 merged; docs#194 |
| [M5](missing.md#m5-kits-authoring) | Kits authoring | Spec only (check in draft PR) | | spec 027; Website#279 |
| [M6](missing.md#m6-quests-authoring) | Quests authoring | Spec only (check and drafts in PR) | | spec 027; Website#279 |
| [M7](missing.md#m7-events-and-daily-orders) | Events and daily orders | Spec only (spec 030 accepted) | | spec 030 |
| [M8](missing.md#m8-shop-and-cosmetic-catalogue) | Shop and cosmetic catalogue | Missing | | proposed: one Website catalogue file |
| [M9](missing.md#m9-mod-intake) | Mod intake | Spec only (spec 011 draft) | | spec 011 |
| [M10](missing.md#m10-feature-ideation-and-innovation) | Feature ideation and innovation | Missing | | proposed: agent-kit automation |
| [M11](missing.md#m11-player-feedback-loop) | Player feedback loop | Missing | | Website `TutorialFunnel`, beta metrics |
| [M12](missing.md#m12-sound-and-particles) | Sound and particles | Missing | | proposed: Assets sources, Mods `sounds.json` |

Totals: 30 running pipelines (5 automated with checks, 18 partly automated, 7 manual), 1 partly automated in PR (R9), 12
proposed: 5 missing, 6 spec only, 1 partly automated in PR (M4). No running pipeline starts from game design: that is M1.

## Missing pipelines, by priority

| Priority | Pipeline | Why now | Next step |
|---|---|---|---|
| **1, slice** | [M1 Machine and component roster](missing.md#m1-machine-and-component-roster) | art starts before anyone decides what a machine makes | Brian answers Q1 and Q5; merge the two `machines.json` (docs#184, docs#187) and add a product-class lint |
| **1, slice** | [M2 Alternative recipes and balance](missing.md#m2-alternative-recipes-and-balance) | the multi-mod vision needs proofs, not prose | Brian answers spec 029 D2 (gain band, Q4 below); merge docs#185 and docs#187 |
| **1, slice** | [M4 Vertical slice integration](missing.md#m4-vertical-slice-integration) | first thing a player can play | merge docs#194 (`make slice-proof`), then a scripted slice playthrough |
| **1, slice** | [M3 Arffornia items](missing.md#m3-arffornia-items) | Mods#243 added slice items by hand | one catalogue row per item, generated recipe and GameTest |
| 2, Bêta 1 | [R9 Performance](release-ops.md#r9-performance-budgets-benchmark) | Brian asked; framework machines vanish past 64 blocks, kilns send 14.5 KB/s | Brian answers spec 032 D1 (chunk rule); merge [Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249); fix Mods#245 to #247 |
| 2, Bêta 1 | [M6 Quests](missing.md#m6-quests-authoring), [M5 Kits](missing.md#m5-kits-authoring) | guidance after the tutorial | merge Website#279 (`content:check`); spec 030 item 20 (one late Grower quest, D2); mod quest consumer |
| 2, Bêta 1 | [M7 Events and daily orders](missing.md#m7-events-and-daily-orders) | daily orders close the level 5 gap (spec 030 D2) | spec 030 work items 8 to 16 |
| 2, after the Bêta 1 items, when a mod is proposed | [M9 Mod intake](missing.md#m9-mod-intake) | a new mod enters the pack, not the progression | when the next mod is proposed |
| 3, parked | [M8 Shop](missing.md#m8-shop-and-cosmetic-catalogue), [M10 Ideation](missing.md#m10-feature-ideation-and-innovation), [M11 Player feedback](missing.md#m11-player-feedback-loop), [M12 Sound](missing.md#m12-sound-and-particles) | no player value before the slice is playtested; M11 needs players | do not start; cap of 5 in progress, Bêta 1 first |

## What changed on 2026-12-16 and 2026-12-17

| Change | Effect on the catalogue |
|---|---|
| Spec 030 daily orders and live events accepted, D1 to D6 decided ([decision log](../decisions/log.md)) | M7 moves from missing to spec only; M6 pacing follows 030 D2 |
| Website#279 `content:check`, content facts and quest drafts (draft PR, CI green) | C8, M5 and M6 gain an automated check once merged |
| Mods#243 merged: slice-only base routes for the stage 2-3 basics | M4 has its first content in the game |
| docs#194 `make slice-proof` (open, stacked on docs#187) | M4 and C1 gain a CI proof that the slice completes with and without alternatives |
| agent-kit#34: divergent paradigms before restyling | V1, V6 and H3 gain a mandatory divergent step |
| "Open machine" screen direction, spike Mods#244 | V6 has a direction; FPS cost measured |
| Category filter already on the website | M13 is not missing; it is now [C9](content.md#c9-mod-categories-shown-to-players) |
| Website v0.4.6 shipped: tag and infra bump by Brian, manual migrate and seed | new entry [R8](release-ops.md#r8-website-release-to-production) |
| Performance spec and benchmark | [R9](release-ops.md#r9-performance-budgets-benchmark), [spec 032](../specs/032-performance-budgets.md) |

## Owner decisions open

Q6 (slice mods) is decided. Q8 (screens) has a direction. The others wait for Brian; each has a recommendation.

| # | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | How many machine kinds? The 2026-12-08 log row says "many big machines at many points of the graph". Brian's 2026-12-16 request asked for few shared Arffornia machines whose function fits the product (draft [docs#184](https://github.com/Arffornia/docs/pull/184); not a log row yet) | (a) few kinds, cap 6 to 8 for Bêta 1, each placed at many points; (b) many kinds | (a): both wishes hold; log the cap |
| Q2 | The no-glow rule (2026-12-16) against older rows: Space Elevator lit rings, Smelter flames, tutorial particle trail | (a) all superseded; (b) fire and functional lights exempt through a lint allowlist; (c) row by row | (b); ask about the rings separately |
| Q3 | Energy exchange rates for pricing alternatives | (a) derived from the pack's generators; (b) hand-set | (a), Brian checks the table once |
| Q4 | Gain band of alternatives. Gain = base raw cost / alternative raw cost (spec 029 D2, [docs#185](https://github.com/Arffornia/docs/pull/185)) | (a) 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0; (b) flat 1.1 to 2.0 | (a); Mods#243's alternatives sit at 1.31 to 1.92; its single-mod PneumaticCraft alternative (1.72) is above (a)'s single-mod band |
| Q5 | Product classes a machine may make (closed list, see [M1](missing.md#m1-machine-and-component-roster)) | (a) the seven proposed; (b) fewer | (a) |
| Q6 | **Decided 2026-12-16.** Slice mods | | Create, AE2, Ars Nouveau, Farmer's Delight |
| Q7 | Progression scope for groups | (a) per team; (b) server-wide | (a), matching team-owned machines (2026-12-09) |
| Q8 | **Direction set 2026-12-17.** Machine screens | | "Open machine" (the real model in cutaway inside the screen), with opening animations ([decision log](../decisions/log.md), art direction). Open: how it combines with the A + B pick logged the same day |

## Cross-cutting problems

X1 to X6 are harness hygiene: they cut owner review rounds but give no player value, so they never take an
in-progress slot from the slice.

| # | Problem | Fix |
|---|---|---|
| X1 | A stale installed agent-kit plugin lacks skills the Assets skills require (agent-kit#19) | reinstall from agent-kit main when behind, at session start |
| X2 | Dead worktrees register skills several times | prune worktrees after merge |
| X3 | The no-glow rule is missing from `machine-model`, `cosmetic-pet` and the hero README | patch the skills; add the lint once Q2 is answered |
| X4 | Owner verdicts lack a dated source (agent-kit#33) | owner-verdict ledger ([plan](improvement-plan.md#cross-cutting)) |
| X5 | The judge is calibrated on 10 owner pairs; research asks for 30 to 50 | log every rejected round as pairs |
| X6 | Absolute 7/10 gates bunch at 6 to 7 | pairwise plus YES/NO checklists |
| X7 | Visual agents restyle the existing layout instead of trying new paradigms (agent-kit#34) | 10 to 12 structurally different ideas before any mockup |

## Pages

- [Spec-first quality](spec-first.md): the rule that cuts owner review rounds. Read it first.
- [Harness](harness.md), [Visual](visual.md), [Game content](content.md), [Release and ops](release-ops.md),
  [Missing](missing.md): one entry per pipeline.
- [Improvement plan](improvement-plan.md): ranked state-of-the-art changes and their evidence.
- Sources: the [pipelines inventory](../research/pipelines-2026-12/pipelines-inventory.md),
  [state-of-the-art report](../research/pipelines-2026-12/pipelines-sota.md) and
  [innovation report](../research/pipelines-2026-12/innovation.md) of 2026-12-16, read against `origin/main` of
  each repo on 2026-12-17.
