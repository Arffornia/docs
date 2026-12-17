---
type: explanation
status: current
audience: [contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
---

# Spec-first quality

**Rule:** the better the spec before generation, the fewer visual review rounds. An owner review round is the most
expensive step of every pipeline. Agent time spent on the spec is cheap by comparison.

## Why

| Evidence | Source |
|---|---|
| Assembler: six concept directions rejected, then accepted at round 2 once a process sheet (stations, real-world logic, visible transfer) came first. | decisions log 2026-12-16 |
| Machine screens: v1 was "too simple", direction C "vanilla grey frame with animated process diagram" came after several mockup rounds, and then the screens were rejected as too cheap and direction C was superseded. Restyled layouts kept failing until a divergent search of 12 paradigms produced the open machine, which Brian called a very good base on 2026-12-17. | decisions log 2026-12-16 and 2026-12-17; agent-kit#34 |
| Smelter scored 4/10 in game: "cannot tell where items go". The process was never specified as something to read. Space Elevator P2 looped 4, 5, 6 on the same blocker. | agent-kit#21 |
| Specs help when they carry executable acceptance criteria and references, not when they are long. | Spec Kit, Kiro, Anthropic "Demystifying evals" (see [Improvement plan](improvement-plan.md)) |
| Checklists of YES/NO questions agree with humans better than holistic scores. | TICK (arXiv 2410.03608), CheckEval (arXiv 2403.18771) |

## The spec ladder

Size the spec to the change. Every rung ends with an **acceptance block**: checks that a script or an isolated judge
can run.

| Change | Spec size | Must contain before any generation |
|---|---|---|
| One alternative recipe | 5 lines in the roster data | base recipe, alt inputs, machine, mod categories (2 or more), expected gain (base raw cost / alternative raw cost) |
| One Arffornia item or component | a row in the component catalogue | real-world process, consuming categories, stage, producing machine, icon provenance |
| One machine | full template (below) | process sheet, function-fits-product claim, footprint, drives, screen anchor points, art rules |
| A slice or stage | a spec page | mod list, milestones, persona targets in hours, proof gates |

## Machine spec template (minimum before P0)

1. **Function.** What the machine makes and why its process fits: heavy hammer for hard metal parts, laser or
   engraving for microelectronics. Product classes it may make.
2. **Process sheet.** Ordered stations: step, real-world basis, part, animation. The same steps feed the model (V2),
   the screen (V6, V7) and the Ponder scene.
3. **Categories served.** Which `mod-tags.json` categories consume its outputs (target 3 or more).
4. **Drives.** Neutral drive plus alternatives (firebox, FE, Create rotation, magic flux), per the power and locks
   principle of 2026-12-09 as amended on 2026-12-16: a machine never requires another mod's energy in its base
   recipe; it may in an alternative recipe ([decision log](../decisions/log.md)).
5. **Footprint and silhouette.** Size, low profile, nothing tall and busy on top.
6. **Art rules** as YES/NO items: no glow or emissive, no conveyor belts in tier 1, realistic mechanics.
   The screen follows the open-machine direction (Q8): the real model in cutaway, built from the process sheet.
7. **References.** 3 to 6 images, one approved asset of the same kind.
8. **Acceptance block.** Lints (see below), judge questions, GameTests.

## Checklist compiler

One agent step turns a spec's acceptance block plus the standing owner rules into one checklist. The same file is:

- the brief criteria of the visual tournament (H3);
- the judge rubric: one isolated call per item, answer YES, NO or UNKNOWN with the evidence region;
- the PR template checklist;
- the evaluator brief for `ux-evaluator`.

```mermaid
flowchart LR
    spec["Spec acceptance block"] --> compile["Checklist compiler"]
    rules["Owner standing rules<br/>(decisions log)"] --> compile
    compile --> code["Code graders<br/>(lints)"]
    compile --> judge["YES/NO/UNKNOWN<br/>judge items"]
    compile --> pr["PR checklist"]
    compile --> evalr["Evaluator brief"]
```

## Rules that are code, not judgement

Run these first. They are free, deterministic and never drift.

| Owner rule | Code check |
|---|---|
| No glow or lighting effects | no `emissive` texture, no light level on blocks, no `lamp`/`hot` glow ramps in palettes. Open: live rows (Space Elevator lit rings 2026-12-08, Smelter flames 2026-12-09, tutorial particle trail 2026-12-08) need an owner answer, superseded or exempt via an allowlist |
| Nothing tall and busy on top | (proposed) ratio of element volume above the footprint top to total, height profile cap |
| No conveyor belts in tier-1 machines | (proposed) no part tagged `belt` in the part plan of a tier-1 machine |
| Screen shows the machine (open machine, Q8) | the screen's viewport renders the machine's own model; frame-time budget per [R9](release-ops.md#r9-performance-budgets-benchmark) once set |
| Item counts fit their slots | (proposed) gui-lint rule on slot count overflow |
| Function fits product | (proposed) machine declares allowed product classes, each item carries one class from the closed enum of [M1](missing.md#m1-machine-and-component-roster) |

## Definition of ready (before an agent starts art)

- [ ] Spec rung matches the change size.
- [ ] Acceptance block present and compiled into a checklist.
- [ ] A second agent critiqued the brief; blocking items fixed.
- [ ] Every owner rule in the decisions log that applies is in the checklist.
- [ ] For machines: roster entry exists ([M1](missing.md#m1-machine-and-component-roster)).
