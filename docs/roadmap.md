# Roadmap

The live view is GitHub project 4, [Arffornia Planning](https://github.com/orgs/Arffornia/projects/4). This page gives the direction.
The current large workstreams are listed in [Chantiers](chantiers.md).

Today: the project aims at friends who play every week, and a tech lab, with no revenue expected. The private beta
runs on staging; production is off.

## M1 · Foundation & security

Bring every repo to a state where people and agents can work safely.

- [ ] Every repo: README, AGENTS.md, `make check`, CI on pull requests, Dependabot
- [ ] Fix the audit's P0/P1 issues: launcher hardening, token handling, server-side packet checks,
      reward command execution, website debug mode, mods silently removed on sync failures
- [ ] Rotate exposed credentials
- [x] Docs site with architecture diagrams and ADRs
- [ ] Shared labels, milestones and the org board

## M2 · Tests & CI

- [ ] Unit tests in every repo, offline in CI
- [x] Mod GameTests in CI
- [ ] Launcher E2E with Playwright; website E2E on critical journeys
- [ ] Signed launcher releases; reproducible images and pinned dependencies
- [ ] Pack boot test: the full modpack starts in CI
- [ ] Off-site backups with a tested restore

## M3 · Gameplay foundations

Designed in the [specs](specs/index.md); each waits for the maintainer's decisions.

- [x] Recipes as a generated datapack with a real recipe type ([ADR-0006](decisions/0006-recipes-as-datapack.md), [spec 001](specs/001-recipes-datapack.md))
- [x] Machine framework, then the first new machines ([spec 002](specs/002-machine-framework.md), [spec 003](specs/003-machine-tier-plan.md))
- [x] Immersive-Engineering-style multiblocks with a futuristic, Satisfactory-like look
- [ ] Per-PR preview servers and in-game automated playtests ([ADR-0007](decisions/0007-preview-environments.md))
- [x] Bilingual (EN/FR) website, launcher and mod
- [ ] In-game GUI design system for polished interfaces

## Later

Integrate the candidate mods into the progression, rankings and seasons, voice and AI
experiments ("Minecraft x AI"), and a richer launcher. Ideas start as `proposal` issues.
