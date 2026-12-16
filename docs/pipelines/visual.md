# Visual pipelines

Arffornia_Assets unless stated. Standing owner rules for every visual: realistic mechanics, no glow or lighting
effects (2026-12-16), no conveyor belts in tier-1 machines, nothing tall and busy on top. Not a standing rule:
the machine GUI art direction is open: direction C (vanilla grey frame, animated process diagram) was superseded on 2026-12-16 when the machine and elevator screens were rejected, and a new direction from a state-of-the-art review is in [docs#190](https://github.com/Arffornia/docs/pull/190) (D8).

## V1 Concept images

**Purpose.** Cheap divergent ideas at P0, the one stage where the owner's opinion is cheap.

```mermaid
flowchart LR
    sheet["Process sheet<br/>or fit sheet"] --> brief["Brief"] --> tsv["Prompt TSV"] --> gpu["GPU render<br/>qwen21-q4"]
    gpu --> contact["Contact sheet"] --> drop["Drop broken<br/>and duplicates"] --> tourney["Tournament (H3)"]
    tourney --> picker["Concept Picker"] --> pick["Owner pick<br/>picks.json + log"]
```

| | |
|---|---|
| Inputs | process sheet (machines) or fit sheet (wearables), brief |
| Outputs | contact sheets, `picks.json`, decisions log row |
| Gates | `generate.py check` (lineage consistency); picker prediction score |
| Human decides | concept pick |
| Owner paths | `tools/pix/lab.sh`, `tools/pix/round.sh` (`THEME=magic|wardrobe`), `tools/concepts/` (older), `tools/pix/picker/pack.mjs`; image-generation-lab (ComfyUI in Docker) |
| Known weaknesses | rounds without a process sheet fail (Assembler x6, screens x3; agent-kit#32, #21); AI images draw crates unless the mechanism is in the prompt; two generations of tooling coexist; the Docker stack must be stopped after use |

## V2 Machine model P0 to P6

**Purpose.** A multiblock as a Blockbench and GeckoLib model with hand-designed pixel textures and real mechanics.

```mermaid
flowchart LR
    p0["P0 process sheet<br/>+ concept"] --> p1["P1 part plan<br/>clay blockout"] --> p2["P2 shape"] --> p3["P3 faces"]
    p3 --> p4["P4 rig and<br/>animation"] --> p5["P5 GeckoLib export<br/>true-size + ingame"] --> p6["P6 owner"]
```

| | |
|---|---|
| Inputs | P0 pick, process sheet `<id>.process.md` |
| Outputs | `.bbmodel`, GeckoLib files, renders, ledger `tools/pix/machines/<id>.phases.json` |
| Gates | deterministic lint (overlap, floating, stability, footprint, ports, cantilever, z-fight, texel density, bare share ≤ 0.55, gears, belts, drives, joints, loops, deploy); `visibility.mjs` at 420 px; fresh reviewer ≥ 7/10, 3 loops then escalation; `npm test` |
| Human decides | P0 pick, P6 keep/maybe/no. Process sheets are validated by an agent alone (owner rule). |
| Owner paths | skill `.claude/skills/machine-model`; `docs/MACHINE-PIPELINE.md`, `MODEL-PHASES.md`, `MODEL-RULES.md`; `tools/pix/phase.mjs`, `build.mjs`, `parts.mjs`, `palettes.mjs`; `tools/lint/`; `tools/pix/viewer/pack.mjs` |
| Known weaknesses | absolute 7/10 gate (X6): Smelter passed P5 then 4/10 in game, Elevator P2 looped 4-5-6; no-glow rule missing from the skill (X3); "nothing tall on top" and "function decides the machine" only in handoffs; static sheets shown instead of the viewer (#27); verdicts without a source (#33); lint does not prove material flow, fluid levels, bevel drives, cam contact |

## V3 Cosmetics and pets

**Purpose.** Wearables and pets as code-written GeckoLib models that fit the player and stay in the lag budget.

```mermaid
flowchart LR
    brief["Brief + wardrobe<br/>concept round"] --> fit["Fit sheet"] --> code["Model as code"] --> build["Build: lint,<br/>GeckoLib, render"]
    build --> gallery["Wardrobe gallery"] --> owner["Owner keep/maybe/no"]
```

| | |
|---|---|
| Inputs | brief, concept pick, fit sheet |
| Outputs | GeckoLib model, gallery, `<round>.picks.json` |
| Gates | wardrobe lint: fit over 24 poses and both arm widths, helmet, face cover, back band, dangles, gait, house ramps, slot budget, ability caps, detail floors; `lint.test.mjs` |
| Human decides | concept pick, keep per item, ability design |
| Owner paths | skill `.claude/skills/cosmetic-pet`; `docs/COSMETICS-PIPELINE.md`; `tools/wardrobe/` |
| Known weaknesses | forged owner keep on the sparrow (#33); no in-game proof (`make cosmetic-preview` planned); no mod render layer yet; `lamp`/`hot` glow ramps against the no-glow rule (X3); no pets spec for abilities |

## V4 Item and UI icons

**Purpose.** 16x16 item textures and isometric UI icons.

```mermaid
flowchart LR
    item["Item + provenance"] --> paint["icon.mjs<br/>painted by code"] --> png["16x16 texture"]
    png --> owner["Owner set pick"]
```

| | |
|---|---|
| Inputs | item id, provenance (mods it eats) |
| Outputs | textures; website icon export |
| Gates | none beyond the build |
| Human decides | icon set (I1 chosen 2026-12-16) |
| Owner paths | `tools/pix/items/icon.mjs`, `components.mjs`; `tools/icons/iso` (`npm run icons:ui`); Website `scripts/icons`, `make icons-export` |
| Known weaknesses | no palette, contrast or silhouette lint at 16x16; no tournament use |

## V5 Renders and website hero

**Purpose.** Marketing and site media from the models.

```mermaid
flowchart LR
    model["Model"] --> build["render/build.mjs<br/>pipeline.json"] --> media["Icon, card,<br/>turntable, sprites"]
```

| | |
|---|---|
| Gates | hero `validate.mjs` with violation lists |
| Human decides | hero look |
| Owner paths | `render/build.mjs`, `tools/scenes/website-hero`. No publish script in the repo: how media reaches the site is non vérifié |
| Known weaknesses | site videos show the old Smelter crown; hero uses conveyors and glows (X3); nothing re-renders when a model changes |

## V6 GUI mockups

**Purpose.** Design machine screens before code.

```mermaid
flowchart LR
    brief["Brief"] --> html["HTML mockup"] --> shot["Screenshot 1080"] --> board["Before/after board"]
    board --> tourney["Tournament"] --> owner["Owner"]
```

| | |
|---|---|
| Gates | none automated; gui-lint only runs on in-game shots |
| Human decides | layout (Mods#238) |
| Owner paths | `Arffornia_Assets/ingame-ui-mockup/` (uncommitted), `machines-v2/` renderers; token generators in Mods `tools/tokens`, Website `make tokens` |
| Known weaknesses | not committed, exists only on one disk; item counts overflow slots in v2; the process diagram is not generated from the process sheet |

## V7 In-game GUI QA

**Purpose.** Prove in-game screens fit, read and translate at every scale.

```mermaid
flowchart LR
    change["Screen change"] --> screens["make screens<br/>baselines"] --> lint["gui-lint<br/>GUI-01..28"] --> eval["ux-evaluator<br/>screenshots only"]
```

| | |
|---|---|
| Gates | gui-lint fails on any P0 violation (overflow, overlap, contrast 4.5:1, scale 1-4, EN and FR); baseline compare; ux-evaluator verdict |
| Human decides | look and feel; baselines through `screens-approve` |
| Owner paths | Mods `make screens`, `gui-lint`, `tools/gui-lint/gui_lint.py`; skills `mc-ui-check`, `mc-ux-gate`; CI `ui-tests.yml`, `ingame-gates.yml` |
| Known weaknesses | silent on "does the screen explain the process"; no rule for the vanilla-frame process diagram |

## V8 Zones

**Purpose.** Spawn, arenas, station built by code.

```mermaid
flowchart LR
    dsl["Python DSL plan"] --> build["build.py"] --> check["check.py"] --> preview["zone-preview<br/>fixed seed cameras"] --> owner["Owner"]
```

| | |
|---|---|
| Gates | `check.py`: palette shares, accent ≤ 10 %, zero spawnable dark surfaces |
| Human decides | placement; nothing on production without validation |
| Owner paths | Mods `tools/build`, `BUILD_RULES.md` B1-B13; skill `mc-zone-build`; `tools/elevator` |
| Known weaknesses | spawn judged too weak (2026-12-08); screenshot reading by the same agent that built it |

## V9 Machine scenes

**Purpose.** Dev screenshots of machines in a world, evidence for P5 `--ingame`.

| | |
|---|---|
| Owner paths | Mods `make scene SCENE=...`, `tools/scene/recipe-pack` |
| Known weaknesses | no judge attached; uses the single game slot |
