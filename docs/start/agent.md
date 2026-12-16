---
type: tutorial
status: draft
audience: [agent]
owner: docs-agent
reviewed: 2026-12-16
---

# Agent path

For an agent that has a ticket and a worktree.

1. Read the repo `AGENTS.md` first. It wins over this page for repo commands.
2. Where the truth lives: the plan is [project 4](https://github.com/orgs/Arffornia/projects/4),
   owner decisions are in the [decision log](../decisions/log.md), work in flight is in the newest
   `ops/handoff-*.md` of the workspace. Never put decisions or plans in private memory.
3. Rules you must not break: the [decision log](../decisions/log.md) and accepted
   [ADRs](../decisions/index.md).
4. Workflow: worktree `wt-<repo>-<slug>` from `origin/main`, `make check`, the
   `/arffornia:review` stamp, then publish. See [working with AI agents](../contributing/ai-agents.md)
   and the agent-kit `docs/WORKFLOW.md`.
5. Proof before anything reaches Brian: run it yourself, use an independent evaluator, and write
   "non vérifié" for anything you could not run.
6. Machine budget: one game client and one local server at most, started with `systemd-run`
   and a `MemoryMax`.

Done when: given only this page and a ticket, you can name the checks you must pass and where
you record a decision.
