# Workflow

```mermaid
flowchart LR
  I[Issue] -->|triage: labels, milestone| R{agent-ready?}
  R -->|yes| B[Branch + PR]
  R -->|needs-decision| M[Maintainer answers in the issue] --> R
  B --> C[CI: make check]
  C --> V[In-session review, stamp]
  V -->|changes| B
  V -->|clean| G[Agent merges]
  G --> P[Maintainer releases / deploys]
```

## Issues

| Label | Meaning |
|---|---|
| `type:*` | bug, security, feature, deps, test, docs, ci, refactor |
| `area:*` | website, launcher, mod, proxy, provisioning, libs, infra, ai |
| `priority:P0…P3` | P0 now (security, data loss) · P1 next · P2 planned · P3 nice to have |
| `effort:S/M/L` | under half a day · 1–3 days · more |
| `agent-ready` | acceptance criteria written, no open design question |
| `needs-decision` | blocked on the maintainer |
| `proposal` | an idea; the maintainer decides whether it becomes work |

Milestones: **M1 · Foundation & security**, **M2 · Tests & CI**, **M3 · Gameplay foundations**.

The plan is GitHub project 4, [Arffornia Planning](https://github.com/orgs/Arffornia/projects/4).
How chantiers are reviewed and merged: [operating model](operating-model.md).

## Branches and commits

- Branch from `main`: `fix/…`, `feat/…`, `security/…`, `test/…`, `ci/…`, `docs/…`, `chore/…`.
- [Conventional Commits](https://www.conventionalcommits.org/): `fix(launcher): await auth before download`.
- One concern per PR. Link the issue with `Closes #n`.

## Pull requests

The template asks for **What**, **Why**, **How it was tested** and **Risk & revert**.
CI must be green. An agent may merge its own PR after green CI and an `/arffornia:review` stamp
([decision log](../decisions/log.md), 2026-12-08). Tags, releases, production changes and every infra
merge stay with the maintainer. Large groups of PRs can still go through a [chantier](operating-model.md).

## Releases

| Component | How it ships |
|---|---|
| Launcher | tag `v*` → GitHub Release → electron-updater |
| Mod | merge to `main` → rolling `edge`, used by the private beta. Tag `v*` → GitHub Release → full pack |
| Proxy plugin | tag `v*` → GitHub Release → proxy mod list |
| Website | image on GHCR → Argo CD in `infra` |
| Provisioning | `main` is live: servers resync at start, launchers at launch. Today: the private beta |
| Nexus libraries | npm publish (tag-triggered workflow) |
