---
type: reference
status: current
audience: [contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
---

# Game content pipelines

Gates below exist in the repos. The slice proof (C1, M4) was run for this page on 2026-12-17; the others were not.

## C1 Progression graph

**Purpose.** Gate the modpack into stages and milestones, with a proof that every milestone is craftable.

```mermaid
flowchart LR
    dump["Full-pack dump<br/>/arffornia dump recipes"] --> compact["recipe_graph.py<br/>compact"] --> gen["progression_gen.py<br/>deterministic"]
    gen --> checks["Completability,<br/>slice proof,<br/>design lint"] --> draft["Draft on staging"] --> publish["Brian publishes"]
    publish --> pack["Recipe pack"] --> mod["Mod loads it<br/>at boot"]
```

| | |
|---|---|
| Maturity | Partly automated: script tests run in `make check`; the full-pack proof (`progression-proof`) and the slice proof are part of `make check` since [docs#216](https://github.com/Arffornia/docs/pull/216) |
| Where it lives | Mods `/arffornia dump recipes`; docs `scripts/recipe_graph.py`, `progression_gen.py`, `progression_check.py`, `make progression-check`; Website `/admin/progression` |
| Gates | same input gives the same bytes; completability of every milestone; design lint ([design rules](../specs/017-progression-model/design-rules.md)). Spec 029 alternative checks and `make slice-proof` (docs#216); a mod change in Provisioning names the goals, quests, kits and crates it breaks ([rule](../specs/017-progression-model/completability.md#rules)) |
| Who decides | Tags, caps, tutorial list: **Brian**. Publishing to production: **Brian** |
| Missing | staging and production drift; no energy or throughput model; alternatives only in PR |
| Top improvement | Alternative-recipe proofs in CI: never forced, no exploit loop, gain band ([plan](improvement-plan.md#alternative-recipe-proofs)) |

**Verified 2026-12-22** with docs#216 (`nix develop -c make slice-proof`): full pack 369/369 milestones,
with and without alternatives; slice 18/18, on a demo pack that ships no alternative yet.

## C2 Persona playthroughs

**Purpose.** Estimate hours and friction per player type.

```mermaid
flowchart LR
    tree["Graph"] --> walk["Hand walk,<br/>5 personas"] --> doc["Hours table<br/>in a document"]
```

| | |
|---|---|
| Maturity | Manual |
| Where it lives | [personas and playthroughs](../specs/017-progression-model/personas-and-playthroughs.md) |
| Gates | none |
| Who decides | Target hours per stage: **Brian** (not set yet) |
| Missing | not a tool; never re-run when the graph changes; point estimates only |
| Top improvement | A Monte Carlo persona simulation in CI with P10/P50/P90 hours per stage ([plan](improvement-plan.md#game-content)) |

## C3 Tutorials and first hour

**Purpose.** Prove the first hour plays end to end.

```mermaid
flowchart LR
    data["Tutorial data"] --> lint["TutorialLintTest"] --> play["make playthrough<br/>headless client"]
    play --> ux["mc-ux-gate +<br/>ux-evaluator"] --> replay["Replay on final main<br/>before a release"]
```

| | |
|---|---|
| Maturity | Automated with checks: CI `playthrough.yml` replays the tutorials on every PR (Mods#237) |
| Where it lives | Mods `tutorials`, `make playthrough TUT=<new_player or first_steps>`; Website `TutorialFunnel` |
| Gates | `TutorialLintTest`; playthrough CI; `ux-evaluator` |
| Who decides | Release replay result: the agent, before Brian tags |
| Missing | only two tutorials; no slice scenario |
| Top improvement | Add the slice as a playthrough scenario (feeds [M4](missing.md#m4-vertical-slice-integration)) |

## C4 Mod machines (code)

**Purpose.** Turn a machine design into working mod code.

```mermaid
flowchart LR
    spec["Spec recipe table"] --> code["MachineType,<br/>model, lang"] --> data["make data<br/>datagen recipes"] --> gt["GameTests"] --> ci["CI"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | agent-kit skills `mc-machine`, `mc-gametest`; Mods `make data` |
| Gates | GameTests in CI; `make check` |
| Who decides | Function and look: **Brian**, upstream in V2 and M1 |
| Missing | spec table to datagen to dump is copied by hand (Mods#243 did it for seven components) |
| Top improvement | Generate datagen recipe providers from roster data, so spec, dump and code share one source |

## C5 Achievements, crates, rewards

**Purpose.** Badges, crates and streak rewards, from catalogue to the player.

```mermaid
flowchart LR
    cat["Catalogue data"] --> lint["AchievementLint"] --> seed["achievements:seed-catalogue"] --> game["Toast in game,<br/>wall on the site"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | Website `SeedAchievementCatalogue`, `AchievementLint`; Mods `data/arffornia/loot_table/crate/` |
| Gates | `AchievementLint`; unit tests on odds and streaks |
| Who decides | Names and seasonal sets: **Brian** (Winter Lights 2026 shipped in v0.4.6) |
| Missing | no content lint for loot tables; event winners lose crate keys (spec 030 D3), not applied yet |
| Top improvement | Extend `content:check` to loot tables: odds sum to 1, earnable without paying |

## C6 Guide and wiki

**Purpose.** In-game guide and website wiki from one source.

```mermaid
flowchart LR
    src["Guide source<br/>in Mods"] --> gen["Generated resources"] --> sync["wiki-sync.sh"] --> site["Website wiki"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | Mods guide source, `GuideSourceTest`; Website `scripts/wiki-sync.sh` |
| Gates | `GuideSourceTest` |
| Who decides | the agent writing the feature |
| Missing | nothing requires a chapter when a mechanic ships |
| Top improvement | A PR check: a new machine or mechanic without a guide chapter fails |

## C7 Translations

**Purpose.** Every player text in English and French.

```mermaid
flowchart LR
    en["English source"] --> fr["French draft"] --> parity["Key parity checks"] --> lint["gui-lint in FR"]
```

| | |
|---|---|
| Maturity | Partly automated: keys are checked, French quality is not |
| Where it lives | agent-kit `i18n-sync`; Website `make lint-i18n`; Mods `LangFilesTest` |
| Gates | key parity; gui-lint in French |
| Who decides | Nobody reviews the French today |
| Missing | a French reviewer; a style guide for names and lore |
| Top improvement | Vale rules for player text in CI, and a named French review queue |

## C8 Paths, kits and quests (today)

**Purpose.** Path levels, kits and side quests of spec 027, as they run now. The target designs are
[M5](missing.md#m5-kits-authoring) and [M6](missing.md#m6-quests-authoring).

```mermaid
flowchart LR
    json["Hand-written JSON<br/>Website resources"] --> check["content:check<br/>(Website#279, draft)"] --> seed["paths:seed-quests"] --> api["API"]
    api -.-> mod["Mod evaluates quests<br/>(partly)"]
```

| | |
|---|---|
| Maturity | Manual on `main`; [Website#279](https://github.com/Arffornia/Arffornia_Website/pull/279) adds `content:check` (draft, CI green) |
| Where it lives | Website `resources/paths`, `resources/kits`; spec 027 |
| Gates | on `main`: shape only. With #279: schemas, the mod's quest grammar, pack items, milestone gates, 36 slots, EN and FR, pacing |
| Who decides | Names and rewards: **Brian** |
| Missing | an audit (G11, 2026-12-16) found 21 of 60 quests the mod cannot evaluate; #279 fixes most and moves 2 to draft. Workshop, Grower and Frontier fall 50 to 350 XP short of level 5 with published quests plus the tour (spec 030 D2 fills it with daily orders) |
| Top improvement | Merge #279 so the check runs in `make test`; then generate quests from the graph (M6) |

## C9 Mod categories shown to players

**Purpose.** Players see which kind of mod (tech, magic, farming...) a mod, a milestone and an alternative belongs
to, so they can follow their play style.

```mermaid
flowchart LR
    tags["mod-tags.json"] -- "mods:refresh<br/>(by hand)" --> site["Website /mods:<br/>chips and filter"]
    tags -- "generator<br/>snapshot tags" --> viewer["Graph viewer:<br/>tag filter bar"]
    tags -.-> nodes["Chips on graph nodes,<br/>categories on alts"]
```

| | |
|---|---|
| Maturity | Partly automated: both views derive from docs `mod-tags.json`, the website through a manual refresh |
| Where it lives | `/mods`: `php artisan mods:refresh <modList.json> <mod-tags.json>` writes `resources/mods.json`, shown by `resources/js/mods.ts`. Graph viewer: `packages/progression-graph/src/tags.ts` reads graph tags from the snapshot |
| Gates | none on tag coverage |
| Who decides | Category names and colours: **Brian**, once |
| Missing | colours on graph nodes, categories on alternatives in game, a tag on every pack mod; the machine workshop view is proposed in [Website#285](https://github.com/Arffornia/Arffornia_Website/issues/285) |
| Top improvement | Refresh `/mods` from `mod-tags.json` in CI instead of by hand; a lint fails on an untagged pack mod |
