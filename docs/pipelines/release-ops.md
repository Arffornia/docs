# Release and ops pipelines

## R1 Mod release

```mermaid
flowchart LR
    main["main"] --> pre["Pre-release jar"] --> replay["Replay both tutorials<br/>NO_SKIP=1"] --> notes["Release notes<br/>EN + FR draft"] --> tag["Tag (owner)"]
```

| | |
|---|---|
| Gates | `build.yml`, `prerelease.yml`, tutorial replay on final main |
| Human decides | tag and release |
| Owner paths | Mods CI; agent-kit `release-notes` |
| Known weaknesses | staging sleeps 03:00-07:00 and blocks night playthroughs |

## R2 Modpack change

```mermaid
flowchart LR
    pick["Mod choice"] --> resolve["Resolve exact file"] --> compat["NeoForge 1.21.1,<br/>side, deps"] --> locks["make indexes locks"] --> pr["Content PR"]
```

| | |
|---|---|
| Gates | compatibility checks in the skill; Provisioning CI |
| Human decides | mod choice |
| Owner paths | agent-kit `modpack-change`; Provisioning `generateIndexes.ts`, `generateModLocks.ts` |
| Known weaknesses | stops at the file: no progression or roster impact (see [M9](missing.md#m9-mod-intake)) |

## R3 Launcher

| | |
|---|---|
| Stages | `make check` (lint, arch guards, preload exposure, tests, build) → `make smoke` (real launch under xvfb) → `beta.yml` / `release.yml` |
| Human decides | release |
| Known weaknesses | rework (#130) out of Beta 1 |

## R4 Playtest slots

```mermaid
flowchart LR
    pr["PR"] --> up["playtest up pr"] --> slot["Slot URL +<br/>10 min checklist"] --> owner["Batched owner test"]
```

| | |
|---|---|
| Human decides | the owner plays, batched (2026-12-09) |
| Owner paths | Arffornia_Playtest `playtest`, `checklists/sessions.json`, `agent/` |
| Known weaknesses | autonomous playtester not wired in |

## R5 Docs and architecture

| | |
|---|---|
| Stages | edit → `make check` (script tests, Noodle lint, `mkdocs build --strict`) → PR |
| Owner paths | docs `Makefile`, skill `noodle-arffornia` |
| Known weaknesses | #29 hook runs outside `nix develop`; no style lint (Vale) |

## R6 Board sync

| | |
|---|---|
| Owner paths | docs `scripts/sync_board.py`, `chantiers.py`, `board-sync.yml` |
| Known weaknesses | board 4 not readable by agents until `gh auth refresh -s project` |

## R7 Ideation (one-off)

| | |
|---|---|
| Stages | research A-J → synthesis → idea issues docs#107-131 |
| Human decides | picks |
| Owner paths | [opportunity landscape](../research/opportunity-landscape-2026-12/SYNTHESIS.md) |
| Known weaknesses | one shot, not a loop (see [M10](missing.md#m10-feature-ideation-and-innovation)) |
