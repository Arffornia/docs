---
type: reference
status: current
audience: [contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
---

# Visual pipelines

Arffornia_Assets unless stated. Standing owner rules for every visual ([decision log](../decisions/log.md)):
realistic mechanics, no glow or lighting effects (2026-12-16), no conveyor belts in tier-1 machines, nothing tall
and busy on top, alternatives visible. Lesson of 2026-12-17 (agent-kit#34): **restyling an existing layout is not a
new direction**. Any new visual topic starts with 10 to 12 structurally different ideas before a mockup.

Gates below exist in the repos; none was run for this page.

## V1 Concept images

**Purpose.** Cheap, divergent ideas at P0, the one stage where Brian's opinion is cheap.

```mermaid
flowchart LR
    sheet["Process sheet<br/>or fit sheet"] --> diverge["10-12 paradigms<br/>(agent-kit#34)"] --> tsv["Prompt TSV"]
    tsv --> gpu["Render on the GPU<br/>qwen21-q4"] --> contact["Contact sheet"] --> drop["Drop broken<br/>and duplicates"]
    drop --> tourney["Tournament (H3)"] --> pick["Brian picks<br/>picks.json + log row"]
```

| | |
|---|---|
| Maturity | Partly automated: rendering, sheets and tournament are scripts; brief and pick are by hand |
| Where it lives | `tools/pix/lab.sh`, `tools/pix/round.sh` (`THEME=magic` or `wardrobe`), `tools/pix/picker/pack.mjs`, older `tools/concepts/`; image-generation-lab (ComfyUI in Docker, stop after use) |
| Gates | `tools/concepts/generate.py check` (lineage, older tooling); picker prediction score |
| Who decides | Process sheet: an agent (owner rule). Concept pick: **Brian**, among 2 or 3 finalists |
| Missing | rounds were run without a process sheet (Assembler x6); the divergent step is not in the skills yet (agent-kit#34); two generations of tooling |
| Top improvement | Refuse a round without an accepted process sheet and without a paradigm gallery; put the mechanism in every prompt ([plan](improvement-plan.md#visual)) |

## V2 Machine model P0 to P6

**Purpose.** A multiblock as a Blockbench and GeckoLib model with hand-designed pixel textures and real mechanics.

```mermaid
flowchart LR
    p0["P0 process sheet<br/>+ concept"] --> p1["P1 part plan,<br/>clay blockout"] --> p2["P2 shape"] --> p3["P3 faces"]
    p3 --> p4["P4 rig and<br/>animation"] --> p5["P5 GeckoLib export,<br/>true size + in game"] --> p6["P6 Brian"]
```

| | |
|---|---|
| Maturity | Partly automated: deterministic lint and phase runner; a judge score gates each phase |
| Where it lives | skill `.claude/skills/machine-model`; `docs/MACHINE-PIPELINE.md`, `MODEL-PHASES.md`, `MODEL-RULES.md`; `tools/pix/phase.mjs`; `tools/lint/`; viewer `tools/pix/viewer/pack.mjs` |
| Gates | physics and build lint (overlap, floating, stability, footprint, ports, cantilever, z-fight, texel density, gears, belts, drives, joints); `visibility.mjs` at 420 px; fresh reviewer at least 7/10, 3 loops then escalation; `npm test` |
| Who decides | P0 pick and P6 keep, maybe or no: **Brian**. Process sheet: an agent alone (owner rule). P1 to P5: lint plus a fresh reviewer |
| Missing | an absolute 7/10 gate does not catch what Brian rejects (Space Elevator P2 looped 4, 5, 6 on the same blocker; the Smelter, shipped before the phase gates, scored 4/10 in game); no-glow rule not in the skill (X3); lint does not prove material flow or fluid levels |
| Top improvement | Pairwise against the previous phase plus a YES/NO checklist compiled from the spec, instead of 7/10 ([spec-first](spec-first.md#checklist-compiler)) |

## V3 Cosmetics and pets

**Purpose.** Wearables and pets as code-written GeckoLib models that fit the player and stay in the lag budget.

```mermaid
flowchart LR
    brief["Brief + concept round"] --> fit["Fit sheet"] --> code["Model as code"] --> build["Lint, GeckoLib,<br/>render"]
    build --> gallery["Wardrobe gallery"] --> owner["Brian: keep,<br/>maybe, no"]
```

| | |
|---|---|
| Maturity | Partly automated: the wardrobe lint is strict; there is no in-game proof |
| Where it lives | skill `.claude/skills/cosmetic-pet`; `docs/COSMETICS-PIPELINE.md`; `tools/wardrobe/` |
| Gates | wardrobe lint: fit over 24 poses and both arm widths, helmet, face cover, dangles, gait, slot budget, ability caps; `lint.test.mjs` |
| Who decides | Concept and keep per item: **Brian** (puff sparrow and robot fox approved 2026-12-16) |
| Missing | in-game preview; glow ramps in palettes against the no-glow rule (X3); no pets spec for abilities |
| Top improvement | `make cosmetic-preview`: the item worn in game, judged on screenshots by `ux-evaluator` |

## V4 Item and UI icons

**Purpose.** 16x16 item textures and isometric UI icons.

```mermaid
flowchart LR
    item["Item + provenance"] --> paint["icon.mjs<br/>painted by code"] --> png["16x16 texture"] --> owner["Brian picks the set"]
```

| | |
|---|---|
| Maturity | Manual: code paints the icons, nothing checks them |
| Where it lives | `tools/pix/items/icon.mjs`, `components.mjs`; `tools/icons/iso`; Website `scripts/icons` |
| Gates | none beyond the build |
| Who decides | Icon set: **Brian** (set I1, 2026-12-16) |
| Missing | readability at 16x16 is never checked |
| Top improvement | A 16x16 lint: palette count, contrast against the slot background, top-left light, silhouette fill |

## V5 Renders and website hero

**Purpose.** Site and marketing media from the models.

```mermaid
flowchart LR
    model["Model"] --> build["render/build.mjs"] --> media["Icon, card,<br/>turntable, sprites"] --> hero["Hero validate.mjs"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | `render/build.mjs`, `tools/scenes/website-hero` |
| Gates | hero `validate.mjs` |
| Who decides | Hero look: **Brian** |
| Missing | nothing re-renders when a model changes (site videos show the old Smelter); how media reaches the site: not verified |
| Top improvement | Rebuild media when a model's hash changes; add no-glow and no-belt rules to the hero validator |

## V6 Machine screens design

**Purpose.** Design a machine's screen before code. Direction since 2026-12-17: the **open machine**, the real
GeckoLib model in cutaway inside the screen, vanilla slots on the left, with an opening animation
([decision log](../decisions/log.md), art direction).

```mermaid
flowchart LR
    sheet["Process sheet"] --> diverge["10-12 paradigms,<br/>wow and usability<br/>scored apart"] --> proto["Playable prototype<br/>(three.js, real model)"]
    proto --> owner["Brian picks"] --> spike["Cost spike in game<br/>(Mods#244)"] --> code["Screen code (C4)"] --> qa["V7 QA"]
```

| | |
|---|---|
| Maturity | Manual: mockups and prototypes are one-offs, not committed |
| Where it lives | Assets `ingame-ui-mockup/` (on one disk, not committed); spike [Mods#244](https://github.com/Arffornia/Arffornia_Mods/pull/244) (do not merge); earlier direction A + B in [Mods#240](https://github.com/Arffornia/Arffornia_Mods/pull/240) (open) and [game screens](../design/game-screens.md) |
| Gates | none on mockups. The spike measured the cutaway viewport at about 0.06 ms CPU per frame on 1 and 11 Smelters, inside run-to-run noise (Mods#244 body; not re-run here) |
| Who decides | Direction and opening timing: **Brian** (GIFs at 0.35, 0.6 and 0.9 s are being prepared). Paradigm shortlist: three judge agents |
| Missing | mockups not in a repo; the process diagram is not generated from the process sheet; how the open machine combines with the A + B pick of the same day is open (Q8) |
| Top improvement | The divergent step as a skill rule (agent-kit#34), then a committed prototype per machine built from the process sheet's steps and anchor points |

## V7 In-game GUI QA

**Purpose.** Prove in-game screens fit, read and translate at every scale.

```mermaid
flowchart LR
    change["Screen change"] --> screens["make screens<br/>baselines"] --> lint["make gui-lint<br/>GUI rules"] --> eval["ux-evaluator<br/>screenshots only"]
```

| | |
|---|---|
| Maturity | Automated with checks |
| Where it lives | Mods `make screens`, `make gui-lint`, `make screens-approve`, `tools/gui-lint/gui_lint.py`; skills `mc-ui-check`, `mc-ux-gate`; CI `ui-tests.yml`, `ingame-gates.yml` |
| Gates | gui-lint fails on overflow, overlap, contrast, scales 1 to 4, EN and FR; baseline compare; `ux-evaluator` verdict |
| Who decides | Baselines: the agent through `screens-approve`. Look and feel: **Brian** |
| Missing | silent on "does the screen explain the process"; no rule for a 3D viewport inside a screen |
| Top improvement | A think-aloud panel on screenshots: "what does this machine do, what do I put where" ([plan](improvement-plan.md#visual)) |

## V8 Zones

**Purpose.** Spawn, arenas and stations built by code.

```mermaid
flowchart LR
    dsl["Python plan"] --> build["build.py"] --> check["check.py"] --> preview["Preview from<br/>fixed cameras"] --> owner["Brian"]
```

| | |
|---|---|
| Maturity | Partly automated |
| Where it lives | Mods `tools/build` (`BUILD_RULES.md`, `build.py`, `check.py`); agent-kit skill `mc-zone-build`; `tools/elevator` |
| Gates | `check.py`: palette shares, accent share, no spawnable dark surfaces |
| Who decides | Placement: **Brian**; nothing reaches production without his validation |
| Missing | the agent that builds also reads its screenshots |
| Top improvement | A separate evaluator that sees only the screenshots (workspace rule) |

## V9 Machine scenes

**Purpose.** A machine running in a world, as evidence for P5 and for Brian's in-game verdict.

```mermaid
flowchart LR
    scene["make scene SCENE=..."] --> shots["Screenshots"] --> owner["Brian's verdict"]
```

| | |
|---|---|
| Maturity | Partly automated: the scene is scripted, nothing judges it |
| Where it lives | Mods `make scene`, `tools/scene/` |
| Gates | none |
| Who decides | **Brian** |
| Missing | no judge; uses the single game slot |
| Top improvement | Attach `ux-evaluator` to every scene run |
