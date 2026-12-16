# Harness pipelines

Pipelines that run the agents themselves. Owner: Arffornia/agent-kit (plugin `arffornia`). Agents never push to
agent-kit; the owner merges it.

## H1 Code delivery

**Purpose.** Take a GitHub issue to a reviewed, merged PR with evidence.

```mermaid
flowchart LR
    issue["Issue"] --> wt["Worktree<br/>wt-repo-slug"] --> test["Test from<br/>acceptance criteria"]
    test --> impl["Implement"] --> check["make check"] --> review["/arffornia:review<br/>finders + verifiers"]
    review --> stamp["Review stamp"] --> publish["/arffornia:publish"] --> ci["CI"] --> merge["Agent merge"]
```

| | |
|---|---|
| Inputs | issue with acceptance criteria |
| Outputs | merged PR, evidence, review stamp |
| Gates | Stop hook blocks until `make check` is green and the tree is stamped; CI per repo; review keeps only confirmed findings |
| Human decides | tags, releases, production, infra merges; class-C PRs wait for a playtest |
| Owner paths | agent-kit skills `work-ticket`, `debug`, `verify`, `review`, `publish`; agents `review-finder`, `review-verifier`, `reviewer`, `security-reviewer`, `test-writer`, `verifier`; `plugins/arffornia/hooks` |
| Known weaknesses | #29 stop hook runs `make check` outside `nix develop`; #30 review asked on a checkout that only gained a worktree; #26 round cap leaves round-3 fixes unstamped; #23 no base for stacked branches; #24 `risk.py` needs PyYAML; #25 GameTest OOM under 4 GB with no `-Xmx` |

## H2 Harness improvement loop

**Purpose.** Turn owner corrections and repeated friction into skill changes.

```mermaid
flowchart LR
    corr["Owner correction<br/>or friction"] --> issue["harness-feedback issue<br/>evidence + patch"] --> batch["Monthly batch"]
    batch --> pr["agent-kit PR"] --> owner["Owner merges"] --> reinstall["Plugin reinstall"]
```

| | |
|---|---|
| Inputs | owner corrections, hook failures, review noise |
| Outputs | agent-kit PRs, updated plugin |
| Gates | `evals/run.py check` offline; trigger and reviewer evals with `claude -p` (one reviewer case committed) |
| Human decides | the agent-kit merge |
| Owner paths | skills `harness-feedback`, `harness-audit`; `automations/schedule.tsv`, `run-local.sh`; `evals/` |
| Known weaknesses | Issues are collected faster than they are applied (see the open `harness-feedback` issues). Reinstall is manual, hence X1. #19 session start exits silently on a stale install. #22, #28 orchestrator idles on a clock or an owner decision. |

## H3 Visual tournament

**Purpose.** Choose among divergent candidates by pairwise comparison, so the owner sees 2 or 3 finalists.

```mermaid
flowchart LR
    brief["brief.md<br/>refs + 5-8 YES/NO"] --> critique["Critique agent"] --> cands["4-6 candidates"]
    cands --> drop["Cheap drops"] --> pairs["Pairwise judge<br/>each order isolated"] --> bt["Bradley-Terry rank"]
    bt --> owner["Owner picks<br/>among 2-3"] --> calib["Pick logged as<br/>calibration pairs"]
```

| | |
|---|---|
| Inputs | brief with references (one approved asset of the same kind) and criteria |
| Outputs | ranking, finalists, calibration pairs |
| Gates | position bias above 20 % flips is noise; `p_first` below 0.6 sends the top 3 to the owner; judge trusted only above 80 % agreement with owner pairs |
| Human decides | final pick |
| Owner paths | agent-kit `skills/visual-tournament/scripts/tournament.py`; `evals/judge-pairs/owner-verdicts.json` |
| Known weaknesses | 10 calibration pairs (interval 49-94 %); not installed locally (X1); first run on 2026-12-16 used a Smelter anchor for an Assembler; no "both bad" stop |

## H4 Framing, challenge, planning, handoff

**Purpose.** Decide scope before work, stress-test it, keep state across sessions.

```mermaid
flowchart LR
    cadrage["cadrage<br/>interview"] --> spec["Spec or PROJECT.md"] --> challenge["challenge"] --> plan["exec-plan"]
    plan --> work["Work"] --> handoff["handoff"]
```

| | |
|---|---|
| Inputs | owner request |
| Outputs | spec, exec plan, handoff |
| Gates | none automated |
| Human decides | scope and priority |
| Owner paths | agent-kit `cadrage`, `challenge`, `exec-plan`, `prio`, `handoff`, `onboard`, `explain`, `learning-card` |
| Known weaknesses | nothing turns a spec's "player experience" section into tournament criteria; `cadrage` does not produce an acceptance block (see [Spec-first quality](spec-first.md)) |
