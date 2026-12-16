# Game content pipelines

## C1 Progression graph

**Purpose.** Gate the modpack into stages and milestones with a proof that every milestone is craftable.

```mermaid
flowchart LR
    dump["Full-pack dump<br/>/arffornia dump recipes"] --> compact["recipe_graph.py<br/>compact"] --> gen["progression_gen.py<br/>deterministic"]
    gen --> checks["Completability +<br/>design lint"] --> draft["import-draft<br/>staging"] --> publish["Owner publishes"]
    publish --> pack["recipe-pack.zip"] --> mod["Mod loads at boot"]
```

| | |
|---|---|
| Inputs | dump (326 mods, about 35.8k recipes), `mod-tags.json`, `basics.json`, `stage1-tutorial.json`, `milestone-names.json`, `staged-equivalents.json` |
| Outputs | snapshot, report, excluded-mods register, recipe datapack |
| Gates | same input gives the same bytes; completability on all milestones, 0 leaks, 0 never-craftable, 0 unwrapped originals; design lint ([design rules](../specs/017-progression-model/design-rules.md)); `test_*.py` in docs `make check`; `import-draft` 0 errors |
| Human decides | draft content, tags, caps, tutorial list, publishing to production |
| Owner paths | Mods `graph/DumpCommand.java`; docs `scripts/recipe_graph.py`, `progression_gen.py`, `progression_check.py`, `progression.py`, `make progression-*`; Website `/admin/progression`, `PublishProgressionDraft`, `RecipeDatapackService` |
| Known weaknesses | staging and production drift (docs#168); no throughput or energy model ("power is a proxy"); basics only for stages 1-3; shallowest route only; loot, rituals and multiblock formation invisible; delivery counts reach millions at stage 11; **no notion of Arffornia alternative recipes beyond hand-written combos** |

Spec: [017 generator](../specs/017-progression-model/generator.md), [completability](../specs/017-progression-model/completability.md).

## C2 Persona playthroughs

**Purpose.** Estimate hours and friction per player type.

```mermaid
flowchart LR
    tree["Graph"] --> walk["Hand walk<br/>5 personas"] --> doc["Hours table<br/>in a document"]
```

| | |
|---|---|
| Gates | none |
| Owner paths | [personas and playthroughs](../specs/017-progression-model/personas-and-playthroughs.md) |
| Known weaknesses | a document, not a tool; not re-run when the graph changes; point estimates, no distribution; alt-recipe uptake not modelled |

## C3 Tutorials and first hour

**Purpose.** Prove the first hour plays end to end.

```mermaid
flowchart LR
    data["Tutorial data"] --> lint["TutorialLintTest<br/>vs model snapshot"] --> play["make playthrough<br/>headless client"]
    play --> ux["mc-ux-gate +<br/>ux-evaluator"] --> replay["Owner replay<br/>before release"]
```

| | |
|---|---|
| Gates | `TutorialLintTest`; CI `playthrough.yml` on every PR and nightly; ux-evaluator |
| Human decides | release replay; two-account playtest (G22, missing) |
| Owner paths | Mods `tutorials`, `tutorials.md`, `tutorial-client.md`, `make playthrough TUT=...`; Website `TutorialFunnel` |
| Known weaknesses | harness knows only two tutorials; no slice scenario |

## C4 Mod machines (code)

**Purpose.** Turn a machine design into working mod code.

```mermaid
flowchart LR
    spec["Spec recipe table"] --> code["MachineType +<br/>model + lang"] --> data["Datagen recipes"] --> gt["GameTests"] --> ci["CI"]
```

| | |
|---|---|
| Gates | all GameTests in CI green (counts reported by the run), `make check` |
| Human decides | function and look |
| Owner paths | Mods skills `mc-machine`, `mc-gametest`; `ComponentRecipeProvider`, `make data` |
| Known weaknesses | spec 028 recipe table to datagen to dump link is manual, proven once |

## C5 Achievements, crates, rewards

| | |
|---|---|
| Stages | catalogue seed → rarity compute → in-game toast and site wall; crate loot tables → odds tests |
| Gates | unit tests (`CrateOddsTest`, `StreakCalendarTest`, `RewardPlannerTest`) |
| Human decides | 43 achievement names (G23), crates on the test slot (G21) |
| Owner paths | Website `SeedAchievementCatalogue`, `AchievementLint`; Mods `achievement`, `data/arffornia/loot_table/crate/` |
| Known weaknesses | no content lint for loot tables; `legendary` still holds an elytra |

## C6 Guide and wiki

| | |
|---|---|
| Stages | guide source in Mods → generated resources → `wiki-sync.sh` → website |
| Gates | `GuideSourceTest` |
| Known weaknesses | no "one chapter per new mechanic" step |

## C7 Translations

| | |
|---|---|
| Stages | EN source → FR draft marked for review → key parity checks |
| Gates | `i18n-sync`, Website `make lint-i18n`, Mods `LangFilesTest`, gui-lint in FR |
| Known weaknesses | no French reviewer or queue; no style lint for names and lore |

## C8 Paths, kits and quests

**Purpose.** Path levels, kits and side quests per spec 027.

```mermaid
flowchart LR
    json["Hand-written JSON<br/>Website resources"] --> seed["paths:seed-quests"] --> api["API"]
    api -.-> mod["Mod quest consumer<br/>(missing)"]
```

| | |
|---|---|
| Inputs | 4 paths x 5 levels, 22 kit files, 60 quests |
| Gates | shape only (Laravel validator, `RewardCatalog::validate`); `check-content` of spec 027 does not exist |
| Human decides | names and rewards |
| Known weaknesses | 21 of 60 quests use a criteria shape the mod cannot evaluate; 3 of 4 paths cannot reach level 5; 5 kit and 4 quest ids not in the item index; no mod consumer; `cosmetic` and `currency` rewards skipped |

Proposed redesign: [M5 kits](missing.md#m5-kits-authoring) and [M6 quests](missing.md#m6-quests-authoring).
