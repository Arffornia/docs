---
type: reference
status: current
audience: [contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
---

# Improvement plan

State-of-the-art changes per pipeline, from the 2026-12-16 research burst. Evidence labels: **Strong** (peer-reviewed
or replicated), **Moderate** (one good study or consistent practice), **Weak** (preprint seen in part, vendor claim or
inference). Gains are estimates unless a source gives a number. Builds on
[Visual quality pipeline 2026-12](../research/visual-quality-pipeline-2026-12.md), which is not repeated here.

## Ranked priorities

| # | Change | Pipelines | Effort | Gain |
|---|---|---|---|---|
| 1 | Alternative-recipe proofs: most exist in docs#187 (`alt_only_route`, `alt_loop`, `alt_gain_band`, `machine_forces_mod`, `machine_process_mismatch`). Remaining: every play style, no dominant route, product-class fit, generate then repair | C1, M2 | small | the core of the owner's vision becomes testable |
| 2 | Spec to YES/NO checklist, code graders first | H3, V2, V3, V6, V7 | small | fewer visual rounds |
| 3 | Owner rejection set and judge calibration gate | H3, V2, V3 | small | judges that can run overnight |
| 4 | Monte Carlo persona sim with PathOS weights and alt economics | C2, M2 | medium | P90 stuck times and alt uptake before building |
| 5 | Persona think-aloud panel on screenshots and text | C3, V7, M6 | small | "what do I do next" gaps found before the owner |
| 6 | Vale and pages generated from `mod-tags.json` | R5, C7 | small | style and category display without hand sync |
| 7 | Blockout bake-off on one machine | V2 | one day + GPU check | unknown; strict stop rule |

Not recommended now: in-game LLM bots on the modded client (fragile, competes for the single game slot) and
spec-as-source workflows.

## Cross-cutting

| Change | How | Evidence |
|---|---|---|
| Owner-verdict ledger | One dated row per verdict (source, date, artefact hash). The phase runner refuses a `keep` without a ledger row newer than the artefact. Every verdict is auto-appended as judge pairs. Closes agent-kit#33 and X5. | Anthropic evals guidance: calibrate on human verdicts (Moderate) |
| Rejection regression set | 20 to 50 cases from past owner "no" (Assembler x6, screens x3, Smelter in game, sparrow face). A judge is used only if it rejects them. | Anthropic evals (Moderate) |
| pass^k for overnight runs | Measure that all k runs pass, not one. 75 % per trial gives about 42 % for pass^3. | Anthropic evals (Moderate) |
| Plugin freshness | Session start compares installed plugin commit with agent-kit main and reinstalls. Fixes X1. | inventory finding |

## Harness

| Pipeline | Change | Evidence |
|---|---|---|
| H1 Code delivery | Run hooks inside `nix develop` (#29); give stacked branches a base (#23); raise GameTest `-Xmx` (#25). | open issues |
| H2 Improvement loop | Close the loop: a monthly "apply" session with a cap of open issues; the plugin reinstall is part of the merge checklist. | inventory |
| H3 Tournament | Add a "both bad" verdict: if every pair is both bad, stop and re-brief. Normalise renders (same camera, light, background, no captions) because style bias dominates. Use a mid-tier judge with swapped order and 2-3 votes per pair rather than one frontier call. Reuse the tournament for non-visual content (two alt recipes, two tutorial texts). | GenAI-Arena, GenArena (Moderate); style bias study arXiv 2604.23178 (Weak to Moderate) |
| H4 Framing | `cadrage` must emit an acceptance block; `challenge` runs a persona panel on the player experience section. | Spec Kit, Böckeler (Moderate) |

## Visual

| Pipeline | Change | Evidence |
|---|---|---|
| V1 Concepts | Refuse a round without an accepted process sheet or fit sheet. Put the mechanism in every prompt. Retire `tools/concepts` in favour of `tools/pix/round.sh`. | Assembler rounds 2026-12-16 |
| V2 Machine model | Replace absolute 7/10 at P1-P5 with pairwise against the previous phase plus a YES/NO checklist per phase. Add code lints: no emissive, height profile above the footprint, no belt part in tier 1, element budget, grid alignment, palette size. Use Blockbench MCP for precise edits, not JSON rewrites. Run one blockout bake-off (concept, then Hunyuan3D-Omni or TRELLIS.2, then cuboid abstraction, then 1/16 grid) against the hand blockout, blind. Hunyuan licence excludes the EU per reports: non vérifié, check first. | TICK, CheckEval (Moderate); PrimitiveAnything (Moderate); Hunyuan3D Studio (Moderate) |
| V3 Cosmetics | Same ledger and checklist; drop glow ramps; build `make cosmetic-preview` for in-game proof. | X3, X4 |
| V4 Icons | 16x16 lint: palette count, contrast against slot background, top-left light, silhouette fill. Pairwise round per new item family. | inventory |
| V5 Renders | Rebuild media when a model's hash changes; hero validator gains the no-glow and no-belt rules. | inventory |
| V6 Screens design | Divergent step first: 10 to 12 structurally different paradigms, wow and usability scored apart, at least one high-wow concept shortlisted. Commit the prototypes. Build the open-machine screen from the process sheet's steps and the model's anchor points. | agent-kit#34; the open-machine concept came out of this method (2026-12-17) |
| V7 GUI QA | New rules: slot count overflow, the machine viewport present and animated, a frame-time budget for the viewport (Mods#244 measured about 0.06 ms CPU). A think-aloud panel answers "what does this machine do, what do I put where". | CSUA (Moderate, one study) |
| V8 Zones | Evaluator separate from the builder sees only screenshots. | root CLAUDE.md rule |

## Game content

| Pipeline | Change | Evidence |
|---|---|---|
| C1 Graph | Alt-recipe proofs (below). Classic tree lints: dead-end items, recipes available before their ingredients' stage, redundant prerequisites. A `SLICE=` filter by mod list. | PDDL reachability arXiv 2404.07751 (Moderate); Factorio planners LP (practice) |
| C2 Personas | Map the five personas to PathOS trait weights (achievement, caution, completion, curiosity, efficiency...). Monte Carlo over choices, session length, team size and alt uptake; report P10/P50/P90 per stage. Re-run in CI on every graph change. | MIMIC (Moderate); Machinations (Weak); Rupp et al. 2025 (Moderate) |
| C3 Tutorials | Slice scenario in the playthrough harness. | inventory |
| C4 Machines | Generate datagen recipe providers from the roster data so spec, dump and code share one source. | inventory |
| C5 Rewards | `check-content` extension for loot tables: odds sum, no paid keys, earnable free to play. | ADR 0018 |
| C7 Translations | Vale rules for player text (no em-dash, glossary terms, no jargon); a named FR review queue. | Vale at Datadog, GitLab (Moderate) |

### Alternative-recipe proofs

| Proof | Method |
|---|---|
| Never forced | Run completability for every milestone with all alt recipes **and** the alt-only machines and fluids removed, and with only the neutral drive (firebox) available, per power and locks (2) as amended on 2026-12-16 (a machine never requires another mod's energy in its base recipe). One run with base mods only covers the per-alt removals, so they are not run one by one. |
| Every play style | For each milestone and each style (tech, magic, farming), completability finds a route whose drives and energy are allowed for that style. A gating Arffornia machine accepts the neutral drive plus rotation, FE or a magic flux. A route that is completable only by forcing Create on a magic player fails. |
| No arbitrage | Search the merged recipe graph of the slice mods (Create crushing and washing, AE2, the magic mod's conversions, every alt) for a cycle with net yield above 1 after energy is priced. A positive-yield loop fails CI. |
| Rewarded, bounded | Raw cost per output of base and alternative by linear programming over the graph: raw items, time and energy converted through one exchange rate per unit (FE, SU·s, mana), derived from the pack's own generators (Q3). Renewable inputs carry a time and space cost so farms do not undercut ore routes forever. **Gain** = base raw cost / alternative raw cost, in the band of spec 029 D2 (proposed, open for Brian as Q4): 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0. |
| No dominant route | Blocking, not a flag: no single mod's route may be the cheapest for every persona at every stage, within a stated tolerance (proposal: 10 %). Each multi-mod alt must be the best choice for at least one persona at its stage, or it is cut. |
| Multi-mod | Inputs or machine needs from 2 or more `mod-tags.json` tags. |
| Shared machines | Each Arffornia machine's outputs are consumed by 3 or more tags. No mod tier is reachable **only** through an alt recipe. Base gating by one shared Arffornia machine is allowed and expected (Assembler, spec 028). |
| Function fits product | Each item carries one product class from the closed enum of [M1](missing.md#m1-machine-and-component-roster); each machine declares the classes it may make. A judge question only as fallback. |
| Generate then repair | An LLM proposes alts; the solver rejects with reasons; 3 bounded retries; pairwise round among survivors. |

## Release and ops

| Pipeline | Change |
|---|---|
| R1 Release | Slice playthrough joins the release replay once M4 exists. |
| R8 Website release | Migrate on deploy: compare a chart bump with `migrations.enabled` against an Argo CD PreSync Job that dumps first; seeds idempotent; a check after deploy. |
| R2 Modpack change | Chain into [M9 mod intake](missing.md#m9-mod-intake). |
| R4 Playtest | Generated checklist card per slice or PR; wire the autonomous playtester for smoke only. |
| R5 Docs | Vale in CI as warnings, promoted to errors when clean; link checker; generated category pages. |
| R7 Ideation | Becomes [M10](missing.md#m10-feature-ideation-and-innovation). |
