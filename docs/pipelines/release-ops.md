---
type: reference
status: current
audience: [admin, contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
sources: [docs/runbooks/rewards-progression-prod-rollout.md]
---

# Release and ops pipelines

Tags, releases and production changes are Brian's unless he grants them for one session. Infra PRs are
never merged by agents ([decision log](../decisions/log.md) 2026-12-08; infra#197). Only R5 was run for this page.

## R1 Mod release

**Purpose.** Ship a new mod jar to the launcher and the servers.

```mermaid
flowchart LR
    main["main"] --> pre["Pre-release jar<br/>prerelease.yml"] --> replay["Replay both tutorials<br/>NO_SKIP=1"] --> notes["Release notes<br/>EN + FR draft"] --> tag["Tag (Brian)"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | Mods `build.yml`, `prerelease.yml`; agent-kit `release-notes` |
| Gates | CI on main; tutorial replay on final main (`make playthrough TUT=<new_player or first_steps> NO_SKIP=1`) |
| Who decides | Tag and release: **Brian**. The GitHub `latest` release reaches the launcher at next start and the server at next pod start |
| Missing | no slice replay; staging sleeps 03:00 to 07:00 |
| Top improvement | Add the slice playthrough to the release replay once M4 has one |

## R2 Modpack change

**Purpose.** Add, upgrade or remove a mod in the pack safely.

```mermaid
flowchart LR
    pick["Mod choice"] --> resolve["Resolve the<br/>exact file"] --> compat["NeoForge 1.21.1,<br/>side, deps"] --> locks["make indexes locks"] --> pr["Provisioning PR"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | agent-kit `modpack-change`; Provisioning `make indexes`, `make locks` |
| Gates | compatibility checks in the skill; Provisioning CI |
| Who decides | Which mod: **Brian** |
| Missing | stops at the file: the mod enters the pack, not the progression |
| Top improvement | Chain into [M9 mod intake](missing.md#m9-mod-intake) |

## R3 Launcher release

**Purpose.** Build and ship the Electron launcher.

```mermaid
flowchart LR
    check["make check<br/>lint, arch guards,<br/>tests, build"] --> smoke["make smoke<br/>real launch, xvfb"] --> beta["beta.yml"] --> release["release.yml"]
```

| | |
|---|---|
| Maturity | Automated with checks |
| Where it lives | Arffornia_Launcher_V.5.2 `Makefile`, `.github/workflows/beta.yml`, `release.yml` |
| Gates | `make check`; CI launch smoke of the packaged app (`ci.yml` macOS, `beta.yml` Linux AppImage and Windows NSIS); `make smoke` (launch to the game's title screen) runs locally only |
| Who decides | Release: **Brian** |
| Missing | the launcher rework is out of Bêta 1 |
| Top improvement | Run the game launch (`make smoke`) in CI on a release candidate; CI today only starts the launcher |

## R4 Playtest slots

**Purpose.** A capped test server and website per PR, so Brian tests in batches.

```mermaid
flowchart LR
    pr["PR"] --> up["playtest up pr"] --> slot["Slot URL +<br/>checklist"] --> owner["Brian tests,<br/>batched"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | Arffornia_Playtest `kit/` (`playtest up <pr>`), `checklists/`, `agent/` |
| Gates | none on the checklist |
| Who decides | The verdict: **Brian** (batched, 2026-12-09) |
| Missing | checklists are hand-written; the autonomous playtester is not wired in |
| Top improvement | A checklist card generated from the PR or the slice |

## R5 Docs and architecture

**Purpose.** The docs site and the Noodle architecture diagrams.

```mermaid
flowchart LR
    edit["Edit pages<br/>or Noodle YAML"] --> check["make check:<br/>script tests,<br/>Noodle lint,<br/>mkdocs --strict"] --> pr["PR"] --> merge["Agent merges"]
```

| | |
|---|---|
| Maturity | Automated with checks. **Run 2026-12-17** for this PR: `nix develop -c make check` green |
| Where it lives | docs `Makefile`; skill `noodle-arffornia` |
| Gates | `make check` (CI). Front matter per the [docs blueprint](../contributing/docs-blueprint.md) is a convention; its check (`doccheck.py`) is planned, not built |
| Who decides | Merge: the agent, after green CI and review stamp |
| Missing | no style lint; no link checker beyond mkdocs; the Stop hook runs outside the devShell (agent-kit#29) |
| Top improvement | Vale in CI as warnings, then errors once clean |

## R6 Board sync

**Purpose.** Keep GitHub project 4 and `chantiers.md` in step.

```mermaid
flowchart LR
    issues["Initiative issues"] --> sync["sync_board.py<br/>board-sync.yml"] --> board["Project 4"] --> page["chantiers.md"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | docs `scripts/sync_board.py`, `scripts/chantiers.py`, `board-sync.yml` |
| Gates | `test_sync_board.py`, `test_chantiers.py` |
| Who decides | Priorities: **Brian** |
| Missing | agents need a `gh` token with the `project` scope to read the board |
| Top improvement | The weekly brief reads the board and flags items stuck In Progress |

## R7 Ideation (one-off)

**Purpose.** Find new feature ideas.

```mermaid
flowchart LR
    research["Research A-J"] --> synth["Synthesis"] --> issues["Idea issues<br/>docs#107-131"] --> owner["Brian picks"]
```

| | |
|---|---|
| Maturity | Manual, run once |
| Where it lives | [opportunity landscape](../research/opportunity-landscape-2026-12/SYNTHESIS.md) |
| Gates | none |
| Who decides | Picks: **Brian** |
| Missing | a loop |
| Top improvement | Becomes [M10](missing.md#m10-feature-ideation-and-innovation) |

## R8 Website release to production

**Purpose.** Ship a website version to production. Run as learned on v0.4.5 and v0.4.6 (2026-12-17).

```mermaid
flowchart LR
    merge["PRs merged<br/>on main"] --> tag["Tag vX.Y.Z<br/>(Brian)"] --> images["build-and-push-images<br/>CI"]
    images --> bump["infra PR: bump<br/>image tag"] --> infra["Brian merges"] --> argo["Argo CD syncs"]
    argo --> dump["pg_dump"] --> migrate["php artisan<br/>migrate --force"] --> seed["Seeds, e.g.<br/>achievements:seed-catalogue"] --> verify["Verify the site"]
```

| | |
|---|---|
| Maturity | Manual, by [runbook](../runbooks/rewards-progression-prod-rollout.md). Production does not migrate on start (`migrateAndSeedDB.enabled: false` in infra `k8s/config/arffornia/website/values.yaml`) |
| Where it lives | Website `build-and-push-images.yml`; infra bump PRs (infra#195 v0.4.5, infra#201 v0.4.6) |
| Gates | Website CI before the tag; image build. Nothing checks that migrations and seeds ran |
| Who decides | Tag and infra merge: **Brian**. Dump, migrate and seed: run by Brian, or by an agent when he grants it for the session (v0.4.6: 7 migrations, balances reset to 500 per the 2026-12-17 log row) |
| Missing | a pre-release list of pending migrations and destructive steps; a check after deploy |
| Top improvement | Migrate on deploy. Two options to compare: bump production's chart (pinned `arffornia-website-chart` 0.1.1) to one with `migrations.enabled`, which runs `migrate --force` at pod start; or an Argo CD PreSync Job that takes the dump first (resource hooks, common practice). Seeds made idempotent |

## R9 Performance (budgets, benchmark)

**Purpose.** Keep big, animated machines from lagging the server, the network or the client, and catch a regression
on the PR that makes it. Rules and budgets: [spec 032](../specs/032-performance-budgets.md).

```mermaid
flowchart LR
    pr["Mod PR"] --> models["make perf-models:<br/>cubes and bones per<br/>world, LOD, cutaway model"]
    pr --> server["make perf: 59-machine<br/>factory, one player,<br/>MSPT, us/tick, bytes/s"]
    server --> gate["check.py vs<br/>budgets.json<br/>(ratchet waivers)"]
    models --> gate
    gate --> ci["perf.yml: every PR,<br/>main, nightly"]
    pr --> client["make perf-client:<br/>frame times on the<br/>local GPU (by hand)"]
    client --> gate
```

| | |
|---|---|
| Maturity | Partly automated, in PR ([Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249)). Server and model gates run in CI; client frame times only on the owner's workstation |
| Verified | 2026-12-17, branch of [Mods#249](https://github.com/Arffornia/Arffornia_Mods/pull/249): `make perf` PASS 22/22, `make perf-models` PASS 4/4, `make perf-client` on an RTX 5080 |
| Gates | MSPT added by the factory, MSPT p95, µs/tick per machine type, machines working, clientbound bytes/s per packet kind, a budget for every ticking type; cube and bone budgets per model kind; a GUI cutaway never named by a world renderer |
| Where it lives | Mods `make perf`, `make perf-models`, `make perf-client`, `tools/perf/budgets.json`, `.github/workflows/perf.yml` |
| Who decides | Raising a budget: the PR author says why, the reviewer checks. Chunk rule (spec 032 D1) and client reference hardware (D2): **Brian** |
| Missing | a mid-range client profile (D2); spark profiles on the preview server under real players |
| Top improvement | Distance tiers and LOD models ([Mods#246](https://github.com/Arffornia/Arffornia_Mods/issues/246)), then remove its waiver so the client gate is strict |
