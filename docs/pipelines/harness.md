---
type: reference
status: current
audience: [contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
---

# Harness pipelines

Pipelines that run the agents themselves. They live in Arffornia/agent-kit (plugin `arffornia`). Agents never push
to agent-kit; Brian merges it. Gates below exist in the repo; none was run for this page.

## H1 Code delivery

**Purpose.** Take a GitHub issue to a reviewed, merged PR with evidence.

```mermaid
flowchart LR
    issue["Issue"] --> wt["Worktree<br/>wt-repo-slug"] --> test["Test from<br/>acceptance criteria"]
    test --> impl["Implement"] --> check["make check"] --> review["/arffornia:review<br/>finders + verifiers"]
    review --> stamp["Review stamp"] --> publish["/arffornia:publish"] --> ci["CI"] --> merge["Agent merges"]
```

| | |
|---|---|
| Maturity | Automated with checks: the Stop hook blocks until `make check` is green and the tree is stamped |
| Where it lives | skills `work-ticket`, `debug`, `verify`, `review`, `publish`; agents `review-finder`, `review-verifier`, `reviewer`, `test-writer`, `verifier`; `plugins/arffornia/hooks` |
| Gates | `make check` per repo; review keeps only verified findings; CI per repo |
| Who decides | Merge after green CI and stamp: the **agent** (decision log 2026-12-08). Tags, releases, production and infra merges: **Brian** |
| Missing | the hook runs `make check` outside `nix develop` (agent-kit#29); stacked branches have no base (#23) |
| Top improvement | Run every hook inside the repo's devShell, so local and CI gates agree |

## H2 Harness improvement loop

**Purpose.** Turn Brian's corrections and repeated friction into skill changes.

```mermaid
flowchart LR
    corr["Correction<br/>or friction"] --> issue["harness-feedback issue<br/>evidence + patch"] --> batch["Batch"]
    batch --> pr["agent-kit PR"] --> owner["Brian merges"] --> reinstall["Plugin reinstall"]
```

| | |
|---|---|
| Maturity | Partly automated: issues and due upkeep are scripted; applying patches is by hand |
| Where it lives | skills `harness-feedback`, `harness-audit`; `automations/run-local.sh`, `schedule.tsv`; `evals/run.py` |
| Gates | `evals/run.py check` offline; trigger and judge evals |
| Who decides | The agent-kit merge: **Brian** |
| Missing | issues pile up faster than they are applied (agent-kit#19 to #35); reinstall is manual (X1) |
| Top improvement | A capped backlog: an "apply" session when more than N issues are open; reinstall is part of the merge checklist |

## H3 Visual tournament

**Purpose.** Choose among divergent candidates by pairwise comparison, so Brian sees only 2 or 3 finalists.

```mermaid
flowchart LR
    brief["Brief: refs +<br/>YES/NO criteria"] --> cands["Candidates from<br/>different paradigms"] --> drop["Cheap drops"]
    drop --> pairs["Pairwise judge,<br/>both orders"] --> bt["Bradley-Terry rank"] --> owner["Brian picks"] --> calib["Pick logged as<br/>calibration pairs"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | agent-kit `plugins/arffornia/skills/visual-tournament/scripts/tournament.py`; `evals/judge-pairs/owner-verdicts.json` |
| Gates | position bias above 20 % flips is noise; low confidence sends the top 3 to Brian; the judge is trusted only above 80 % agreement with Brian's pairs |
| Who decides | Final pick: **Brian** |
| Missing | 10 calibration pairs only (X5); no "both bad" verdict; candidates were variants of one layout (agent-kit#34) |
| Top improvement | A "both bad, re-brief" stop and normalised renders; candidates must come from different paradigms ([plan](improvement-plan.md#harness)) |

## H4 Framing, challenge, planning, handoff

**Purpose.** Decide scope before work, stress-test it, and keep state across sessions.

```mermaid
flowchart LR
    cadrage["cadrage<br/>interview"] --> spec["Spec or PROJECT.md"] --> challenge["challenge"] --> plan["exec-plan"]
    plan --> work["Work"] --> handoff["handoff"]
```

| | |
|---|---|
| Maturity | Manual: skills guide the steps, nothing fails when one is skipped |
| Where it lives | skills `cadrage`, `challenge`, `exec-plan`, `prio`, `handoff`, `onboard` |
| Gates | none |
| Who decides | Scope and priority: **Brian** |
| Missing | `cadrage` does not emit an acceptance block, so nothing feeds the judges ([spec-first](spec-first.md)) |
| Top improvement | A mandatory acceptance block in every spec, compiled into YES/NO checks ([checklist compiler](spec-first.md#checklist-compiler)) |
