# AI-assisted content pipelines and quality gates: state of the art, 2025-2026

> **Superseded on two points (2026-12-17).** Alternative recipes are priced as one unit, the **gain** = base raw
> cost / alternative raw cost, in the band of spec 029 D2 (catalogue question Q4). Alternatives are visible to
> every player from the start (decision log 2026-12-16), so hidden discoveries are dropped. The two rows on alternative pricing were reworded to the gain; the rest is as written on 2026-12-16.

Burst research, 2026-12-16. Scope: spec-first agent workflows, LLM-as-judge calibration, pairwise tournaments,
game asset generation, procedural content generation with constraint checking, persona playtesting, balance
simulation, docs-as-code. Each section ends with what Arffornia could adopt and the expected gain.

This report builds on `docs/docs/research/visual-quality-pipeline-2026-12.md`, which already covers VLM judges,
best-of-N concepts and the owner-review point for visuals. That ground is only summarised here. The new weight is
on the progression graph, alternative recipes, asset blockout, persona simulation and docs.

Evidence labels: **Strong** means peer-reviewed or replicated. **Moderate** means one good study or consistent
practitioner reports. **Weak** means vendor claim, preprint seen only in part, or my inference. Gains marked
"estimate" are my judgement, not published numbers.

---

## Résumé pour Brian

- Le meilleur levier n'est pas l'IA générative mais les **preuves automatiques** sur le graphe : pour chaque
  recette alternative, prouver qu'elle n'est jamais obligatoire, qu'elle coûte moins cher dans une fourchette
  fixée (pas trop), et qu'elle demande au moins deux catégories de mods. C'est calculable aujourd'hui avec le
  générateur de la spec 017.
- Les juges IA sont fiables quand ils **comparent deux options**, répondent par **oui/non à une liste de
  critères** tirée de la spec, et ont le droit de dire "je ne sais pas". Tes règles d'art (pas de lueur, pas de
  tapis, rien de haut sur le dessus) deviennent des cases à cocher, et plusieurs sont mesurables sans IA.
- Pour les modèles de machines, la génération image vers 3D puis découpage en cubes existe, mais sert au mieux
  à une **ébauche de proportions**. À tester sur un essai, pas à adopter.
- Les "joueurs simulés" par IA trouvent une bonne part des remarques humaines (environ 90 % au plafond dans une
  étude) mais ne remplacent pas ton test. Utile pour dégrossir avant de te montrer quelque chose.
- Les bots qui jouent vraiment à Minecraft existent (Mindcraft, MIMIC) mais sur du Minecraft vanilla. Sur notre
  modpack NeoForge c'est non vérifié et probablement coûteux.

---

## 1. Spec-first and agentic workflows

### What the field says

- **GitHub Spec Kit** (Sept 2025) formalised spec-driven development as phases: specify, plan, tasks,
  implement, with the spec as the anchor that agents read. It works with Claude Code and other agents.
  https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/ ,
  https://github.github.com/spec-kit/ . **Moderate** (practice, no controlled study).
- **Kiro** (AWS) offers "vibe" and "spec" modes; spec mode produces requirements, design and tasks files.
- **Böckeler (Thoughtworks), Oct 2025** distinguishes three levels: spec-first, spec-anchored (spec kept and
  maintained), spec-as-source (humans only edit the spec). Her observations: heavy workflows are overkill for
  small changes, many generated markdown files are harder to review than code, agents still ignore or
  over-apply spec instructions, and spec-as-source risks repeating model-driven development's rigidity.
  https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html . **Moderate**.
- **Anthropic, "Demystifying evals for AI agents"** (Jan 2026): start with 20-50 tasks drawn from real
  failures; tasks must be unambiguous enough that two experts give the same verdict; split capability evals
  (low pass rate, a hill to climb) from regression evals (near 100 %); grade outcomes, not paths; read
  transcripts; balance sets so you test where a behaviour should and should not occur.
  https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents . **Moderate** (practitioner, broad).

### Takeaway

Specs pay off when they carry **executable acceptance criteria** and **reference material**, not when they are
long. The evidence that prose length helps is thin; the evidence that verifiable criteria help is consistent
across Spec Kit, Kiro and Anthropic's eval guidance.

### Adopt

| Technique | How in Arffornia | Expected gain |
|---|---|---|
| Spec-anchored, not spec-as-source | Specs 017/026/027/028 stay the reference, but every spec section that drives content ends with an "acceptance" block of checks a script or a judge can run. Size the spec to the change: an alt recipe needs 5 lines, a new machine needs the full template. | Fewer review rounds on content that "matches the words but not the intent". Estimate: one review round saved per machine. |
| Spec to checklist compiler | An agent turns each spec's acceptance block and Brian's art rules into a YES/NO checklist (see section 2). The same checklist is the judge rubric, the PR template and the evaluator brief. | One source of truth for "done". Removes drift between brief, judge and review. |
| Eval set from Brian's rejections | Collect every past "no" from Brian (art feedback memory, decision log, review threads) as 20-50 regression cases: input, rejected output, reason. Run new judges against it before trusting them. | Judges that fail on known rejections are caught before Brian sees their output. |
| pass^k, not pass@k, for pipelines | When a generator is meant to run unattended at night, measure whether all k runs pass, not whether one does. Anthropic's example: 75 % per trial gives about 42 % for pass^3. | Honest reliability numbers for overnight runs. |

---

## 2. LLM-as-judge calibration

### What the field says

- **Position and label bias**: pairwise verdicts flip when the order or the labels swap. Swapping order and
  keeping only consistent verdicts is the baseline fix (Zheng et al. 2024, cited widely).
  CalibraEval proposes label-free calibration of the output distribution: https://arxiv.org/pdf/2410.15393 .
  **Strong** for the existence of the bias, **Moderate** for specific fixes.
- **Style bias dominates**: a 2026 factorial study finds style bias (0.76-0.92 across models) far larger than
  position bias, and that a mid-tier model with combined debiasing reached 71 % human agreement
  (kappa 0.549) at about 1/15 the cost of the best frontier judge at 69.5 %.
  https://arxiv.org/abs/2604.23178 . **Weak to Moderate** (single preprint, read abstract and summary).
- **Checklists beat holistic scores**: TICK has an LLM write instruction-specific YES/NO checklists; exact
  agreement with human preferences rose from 46.4 % to 52.2 % versus direct scoring
  (https://arxiv.org/abs/2410.03608). CheckEval decomposes criteria into boolean questions and reports lower
  variance across 12 evaluator models (https://arxiv.org/abs/2403.18771). A 2025 study asks which checklist
  items actually align with humans (https://arxiv.org/pdf/2508.15218v1). **Moderate**.
- **Judge hygiene** (Anthropic evals post): give the judge an "Unknown" option, grade each dimension with its
  own isolated judge, calibrate against human verdicts, freeze the judge prompt once calibrated.
  A Microsoft Foundry note recommends regression on judge scores to quantify verbosity bias and paired tests
  to prove a calibration helped:
  https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/evaluating-ai-agents-techniques-to-reduce-variance-and-boost/ba-p/4498571 .

### Adopt

| Technique | How in Arffornia | Expected gain |
|---|---|---|
| Art rules as binary items | "No emissive or glow texture", "no conveyor belt", "nothing tall and busy on top", "vanilla grey GUI frame", "process diagram animates", "machine function fits product". One judge call per item, answer YES/NO/UNKNOWN with the evidence region. | Brian's rules stop being re-discovered in review. Estimate: most rule violations caught before Brian, since they are binary and visible. |
| Code graders first | Several rules are measurable without a model: emissive maps or `emissive`/light-level flags in the `.bbmodel` and block JSON; max height of elements above the footprint top (a "tall on top" ratio); GUI texture border pixels equal to the vanilla grey palette; texture palette size. | Deterministic, free, never drifts. These become `make check` lints in Arffornia_Assets. |
| Normalised presentation | Because style bias dominates, every candidate is rendered with the same camera, light, background and resolution before judging. No captions, no filenames. | Removes the strongest known bias at near zero cost. |
| Calibration gate | A judge is used only after it agrees with Brian on the rejection set (section 1). The visual pipeline doc proposes 80 % on unambiguous pairs; keep that as the starting bar. | Prevents an uncalibrated judge from approving work Brian would reject. |
| Cheaper judge, more votes | Prefer a mid-tier model with swap and checklist over a single frontier call; spend the savings on 2-3 votes per pair. | Same or better agreement at lower cost, per 2604.23178. |

---

## 3. Pairwise tournaments

- **GenArena** (Feb 2026) argues pointwise scoring of images "collapses" (scores cluster) while pairwise
  judgments are consistent; pairwise outcomes are aggregated with Elo into a reproducible ranking.
  https://arxiv.org/abs/2602.06013 . **Moderate**.
- **GenAI-Arena** (2024) collects human votes "left better / right better / tie / both bad" and fits
  Bradley-Terry ratings; its GenAI-Bench measures how well multimodal judges agree with human votes.
  https://arxiv.org/html/2406.04485v4 . **Strong** as a method.

### Adopt

The visual pipeline doc already proposes 4-6 concepts, a pairwise knockout, and Brian choosing among 2-3
finalists. Two additions:

- Keep a **"both bad" verdict**. If every pair in a round gets "both bad", stop and re-brief instead of
  promoting the least bad. This also triggers the root CLAUDE.md rule "two rounds below 7/10: change method".
- Use the same tournament for **non-visual** content: two candidate alternative recipes for the same component,
  two milestone orderings, two tutorial texts. Judge against the persona checklist (section 6).
  Expected gain: fewer "acceptable but bland" designs reaching Brian (estimate).

---

## 4. Game asset generation (image-to-3D, voxel, Blockbench)

### What exists

- **Hunyuan3D Studio** (Tencent, Sept 2025): end-to-end game asset pipeline; concept stylisation (including
  low-poly and voxel looks), shape generation, and **PolyGen**, an autoregressive low-poly mesh generator that
  replaces retopology. https://arxiv.org/html/2509.12815v1 . **Moderate**.
- **Hunyuan3D-Omni**: built on 2.1, adds conditioning on point clouds, voxels, **bounding boxes** and
  skeletons; about 10 GB VRAM for shape generation; Tencent community licence with territorial exclusions
  that reportedly include the EU and UK. https://huggingface.co/tencent/Hunyuan3D-Omni/tree/main ,
  licence of the 2.x line: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE . The licence must be
  checked before any use from France.
- **TRELLIS.2** (Microsoft): 4B parameters, MIT licence, PBR output on a sparse "O-Voxel" structure, model card
  says 24 GB GPU minimum. https://huggingface.co/microsoft/trellis.2-4b , https://microsoft.github.io/TRELLIS.2 .
  Output is high-poly; it needs decimation for Minecraft.
- **Primitive abstraction**: PrimitiveAnything (SIGGRAPH 2025) generates human-like assemblies of cuboids and
  other primitives from a shape, trained on human-made abstractions (https://arxiv.org/abs/2505.04622).
  Kobsik et al. learn cuboid abstractions with a user-set target number of cuboids
  (https://www.arxiv.org/pdf/2502.01855). **Moderate**. This is the missing step between a mesh and a
  Blockbench model, which is a set of axis-aligned cuboids.
- **Voxel and Blockbench tools**: BlockImagine claims text or image to `.bbmodel`
  (https://alternativeto.net/software/blockimagine/about/); TEXT2VOX chains text-to-image, image-to-3D and
  GLB-to-VOX (https://gh.r-mj.com/gfodor/text2vox); Roblox Cube 3D is open text-to-mesh
  (https://about.roblox.com/newsroom/2025/03/introducing-roblox-cube). **Weak** (vendor claims).
- **Blockbench MCP**: plugins that let Claude drive a running Blockbench (create cubes, textures, animations,
  export). https://github.com/jasonjgardner/blockbench-mcp-plugin ,
  https://github.com/enfp-dev-studio/blockbench-mcp . The enfp README warns the plugin can execute code inside
  Blockbench.

### Assessment for Arffornia

Brian's bar (Oritech/Create quality, realistic mechanics, hand-designed pixel textures) is above what any of
these produce. Generated meshes do not respect the 1/16 grid, produce too many elements, and their textures are
PBR, not pixel art. Their realistic use is a **proportion blockout**: concept image to coarse cuboid layout,
which the machine-model skill then rebuilds by hand at grid resolution.

### Adopt

| Technique | How | Expected gain |
|---|---|---|
| Blockout experiment, one machine | Concept image, then Hunyuan3D-Omni with a bounding-box condition equal to the multiblock footprint (or TRELLIS.2 if the licence blocks Hunyuan), then cuboid abstraction with a target of 20-40 cuboids, then snap to the 1/16 grid, then import via Blockbench MCP. Compare against the hand blockout in a blind pairwise round. Run inside the image lab, stopped after use. Needs a GPU check: non vérifié on this workstation. | If it wins, faster first blockout and better silhouettes. If it loses, one day spent and a clear "no". |
| Blockbench MCP for edits only | Let the modelling agent apply precise edits (move, resize, retexture) through MCP instead of rewriting JSON, then render. | Fewer broken `.bbmodel` files; the agent sees the result after each step. |
| Structural lints on every model | Element count budget, grid alignment, no emissive, height profile above the footprint, UV bounds, texture palette size. | Cheap code graders that catch the commonest owner rejections. |

---

## 5. Procedural content generation with constraint checking

### What the field says

- **Generate, then verify with a solver**: LLM+ASP with a self-correction loop that feeds solver errors back to
  the LLM, evaluated on six benchmarks including constraint satisfaction (https://arxiv.org/abs/2604.27960,
  **Weak**, preprint). Earlier, Sturgeon turns level-design constraints into SAT/SMT/ASP
  (AIIDE 2022, https://ojs.aaai.org/index.php/AIIDE/article/download/21944/21713/25996, **Strong**).
- **Reachability as validation**: an LLM-to-PDDL pipeline adds consistency checks and goal reachability with a
  classical planner (Fast Downward), noting that syntactically valid domains may still be unreachable
  (https://arxiv.org/abs/2404.07751). **Moderate**. A tech tree maps naturally to this: items are facts,
  recipes are actions, milestones are goals.
- **LLM-driven level generation with constraint optimisation**: database-driven 3D level generation
  (https://arxiv.org/html/2508.18533v1) and a dual-agent generator/critic for Unity levels reporting better
  constraint satisfaction than one agent (https://arxiv.org/pdf/2512.10501). **Weak to Moderate**.
- **Recipe-graph cost analysis in practice**: Factorio planners solve production chains as linear programs
  (Kirk McDonald's write-up https://kirkmcdonald.github.io/posts/calculation.html, Factory Solver
  https://mods.factorio.com/mod/factory_solver). Minecraft tools are thinner: RecipeGraph exports JEI recipes
  as JSON (https://modrinth.com/mod/recipegraph); Complexity Analyzer claims a "true cost" per item from the
  recipe graph, world-gen rarity and drops (https://www.curseforge.com/minecraft/mc-mods/complexity-analyzer,
  **Weak**). A Factorio modder listed the lints he wished existed: redundant dependencies, recipes unlocked
  before their ingredients, dead ends (https://mods.factorio.com/mod/TechTreeDiagram). No Minecraft tool proves
  modpack completability; spec 017 is already ahead of public practice there.

### Adopt: proofs for alternative recipes

Brian's rule is "rewarded, not overpowered, never forced". Each part is checkable.

| Proof | Method | Expected gain |
|---|---|---|
| **Never forced** | For every alternative recipe R: remove R from the graph and rerun the completability check of `completability.md`. It must still pass for every persona's mod set. Also run with only the base mods (Create + AE2 + chosen magic + agriculture): every milestone must be reachable without any alternative. | Formal guarantee of "never forced". Catches the classic bug where the alt recipe silently becomes the only route after a later edit. |
| **Rewarded, bounded** | Compute raw-material cost of base and alt per output by solving the recipe graph as a linear program (Kirk McDonald method), including fluids and energy converted to a common unit. Require the gain (base cost / alt cost) in a band (the band is Brian's call, see spec 029 D2). | Removes "overpowered" and "pointless" alts before playtest. Gives a number Brian can tune once, globally. |
| **Multi-mod** | Each alt needs inputs or a machine requirement from at least 2 categories in `mod-tags.json`, for example Create rotation plus a magic fluid. | Enforces the design intent mechanically. |
| **Shared machines, wide reach** | For each Arffornia machine: count categories whose milestones consume its outputs. Lint if under a threshold (for example 3), and lint if a mod's whole tier is gated by one machine only. | Keeps "few shared machines" true as content grows. |
| **Function fits product** | A checklist judge question per recipe: "Does the machine's physical process plausibly make this item?" (hammer for hard metal parts, laser engraving for microelectronics). Code fallback: each machine declares allowed product classes, each item has a class tag. | Catches "laser makes a gear" errors early. Code tags make it deterministic. |
| **Generate then repair** | An LLM proposes candidate alts from a short brief; the solver rejects with reasons ("forced on path X", "gain 2.5 above the cap"); bounded retry (3 rounds), then a pairwise round among survivors. | More candidate designs at no review cost; only valid ones reach Brian. |
| **Classic tree lints** | Dead-end items (made but never consumed and not a reward), recipes available before their ingredients' stage, redundant prerequisites. | Cheap; matches what experienced pack makers check by hand. |

Implementation note: the generator already has the graph. A Datalog-style fixpoint (or a small Python
reachability pass) is enough for "never forced"; `scipy.optimize.linprog` or a hand LP is enough for cost. An
ASP solver (clingo, in nixpkgs) becomes useful only when we want the solver to *find* assignments, for example
"place 12 alt recipes so every category gets at least one".

---

## 6. Automated playtesting with personas and agents

### What the field says

- **MIMIC** (ASE 2025): game-testing agents with seven PathOS traits (achievement, adrenaline, aggression,
  caution, completion, curiosity, efficiency); planner, outcome-predicting summariser, skill executor and
  retrieval memory. In Minecraft via Mineflayer it completed all eight tasks and produced significantly more
  diverse solutions than ODYSSEY on complex tasks; persona changed timing a lot (aggressive persona took about
  102 min on "obtain diamond" by fighting). https://arxiv.org/html/2510.01635v1 . **Moderate**.
- **Mindcraft / MineCollab** (NeurIPS 2025): multi-agent Minecraft platform with 47 tools; agents degrade when
  they must communicate detailed plans, up to 15 % drop, and more with 4-5 agents.
  https://arxiv.org/html/2504.17950v1 , https://nips.cc/virtual/2025/137194 . **Moderate**.
- **Plancraft** (COLM 2025): crafting-GUI planning benchmark, including unsolvable cases.
  https://arxiv.org/html/2412.21033v2 .
- **TITAN** (MMORPG QA agents, deployed in eight QA pipelines, 95 % task completion):
  https://arxiv.org/html/2509.22170v1 . **Moderate**.
- **Simulated user studies (CSUA)**: 240 persona agents screened from 2,900, playing a text prototype with
  think-aloud and interviews. Coverage of human findings plateaued near 90 %; about 12.8 agents equal one local
  participant, 3.2 equal one crowdsourced participant. Positioned as a complement, not a replacement.
  https://arxiv.org/html/2505.22981v2 . **Moderate** (one study).
- **MeepleLM**: virtual board-game playtester with five data-driven personas and explicit
  Mechanics-Dynamics-Aesthetics reasoning. https://arxiv.org/html/2601.07251v3 . **Moderate**.
- **EA SEED**: imitation learning agents that switch between personas (MultiGAIL) for testing.
  https://www.ea.com/seed/news/seed-ml-research-aaa-game-testing .

### Assessment

In-game LLM agents work on vanilla Minecraft through Mineflayer. Arffornia runs NeoForge 1.21.1 with many mods
and custom registries; Mineflayer against that is non vérifié and likely fragile. The game slot is also scarce
(one client or server at a time). The persona *text simulation* is cheap and proven enough to filter work before
Brian; the in-game part should stay GameTest plus scripted playthroughs (`make playthrough`).

### Adopt

| Technique | How | Expected gain |
|---|---|---|
| PathOS traits on existing personas | Map the five personas of `personas-and-playthroughs.md` to PathOS trait weights. Make the simulation choose among routes by those weights, which makes alt-recipe uptake measurable per persona. | Answers "do players actually use the multi-mod alts?" per persona before building them. |
| Persona think-aloud panel | 10-20 persona agents read a milestone page, recipe card or tutorial screen (screenshots plus on-screen text only), think aloud, and answer: what do I do next, where, why would I bother with the alt. Use MDA framing. Pool findings, dedupe, rank by frequency. | Catches confusion and "why would I" gaps before Brian. CSUA suggests about 90 % coverage of human-found issues at plateau. |
| Separate in-game proof | Keep GameTests for mechanics (machine processes recipe, alt recipe needs both mods present) and the tutorial playthrough for flow. Do not invest in a modded Mineflayer bot now. | Avoids a costly integration with unclear payoff. |

---

## 7. Game balance simulation

- **Machinations**: resource-flow diagrams with Monte Carlo runs; a 2025 case study modelled 100 players over
  120 steps to get outcome distributions instead of an average.
  https://machinations.io/articles/balancing-f2p-economies-simulating-player-personas-and-progression-curves-with-machinations
  (**Weak**, vendor). Original framework: Dormans, AAAI/AIIDE (https://cdn.aaai.org/ojs/12477/12477-52-16005-1-2-20201228.pdf).
- **Simulation-based balancing with heuristic agents**: Rupp et al. 2025 balance levels for asymmetric player
  archetypes with RL and simulations, and a human study found the simulated balance improved perceived balance
  in most cases. https://arxiv.org/html/2503.24099v1 , dissertation
  https://madoc.bib.uni-mannheim.de/71471/1/Dissertation%20Florian%20Rupp%20final.pdf . **Moderate**.
- **Supercell (mo.co)** uses bots for balancing and notes reward balancing is the time sink
  (https://indico.global/event/16670/contributions/144526/attachments/66588/128876/Markus%20Ojala%20-%20PGC%202025.pdf).
- **"It might be balanced, but is it actually good?"** warns that balance metrics do not prove fun
  (https://arxiv.org/html/2407.11396v1).

### Adopt

| Technique | How | Expected gain |
|---|---|---|
| Distribution, not point estimate | The current playthrough tables give one "hours to next stage" per persona. Replace with a Monte Carlo over persona choices, play time per session, team size and alt uptake; report P10/P50/P90 per stage. | Shows the tail (players stuck for 10 hours) that averages hide. |
| Alt-recipe economics in the sim | Feed the LP costs of section 5 into the sim; report how many hours an alt saves per persona and whether its setup cost is ever repaid within the stage. | Direct test of "rewarded, not overpowered": an alt that never pays back is pointless, one that halves a stage is overpowered. |
| Balance is not fun | Keep the persona panel and Brian's playtest as the fun gate. Sim output only blocks obvious failures. | Avoids optimising numbers that nobody feels. |

---

## 8. Docs-as-code

- **Vale in CI** is the common pattern at Datadog, Elastic and GitLab: style guide encoded as rules, run on
  every PR; only error-level rules fail CI, and a rule is promoted to error only once it has no false
  positives on existing docs.
  https://www.datadoghq.com/blog/engineering/how-we-use-vale-to-improve-our-documentation-editing-process ,
  https://github.com/elastic/vale-rules , https://docs.gitlab.com/ee/development/documentation/testing.html ,
  https://buildwithfern.com/post/automate-style-checks-vale . **Moderate**.

### Adopt

| Technique | How | Expected gain |
|---|---|---|
| Vale with house rules | Rules for Brian's style: no em-dash, no parenthetical asides in player text, glossary terms (Noyau, stage names), banned jargon in player-facing pages. Start as warnings, promote to error when clean. Vale is in nixpkgs. | Style corrections stop reaching Brian. |
| Generated pages from data | Generate the mod-categories page, the per-machine "used by categories" table and the alt-recipe table from `mod-tags.json` and the generator output, in the mkdocs build. The website can read the same JSON. | Categories shown on docs and website without hand sync, which is part of Brian's vision. |
| Strict build plus link check | `mkdocs build --strict` and a link checker in CI. | Broken references fail fast. |

---

## 9. Priorities

Ordered by gain over effort for the playable slice (Create + AE2 + one magic + one agriculture mod).

1. **Alt-recipe proofs in the generator** (section 5): never forced, cost band, multi-mod, function fit by tags.
   Effort: small to medium, pure code on existing data. Gain: the core of Brian's vision becomes testable.
2. **Spec to YES/NO checklist, with code graders first** (sections 1-2): art rules as lints on `.bbmodel` and GUI
   textures, the rest as isolated judge questions with "Unknown". Effort: small. Gain: fewer visual rounds.
3. **Rejection regression set and judge calibration gate** (sections 1-2). Effort: small, needs collecting
   Brian's past verdicts. Gain: judges you can trust overnight.
4. **Monte Carlo persona sim with PathOS weights and alt economics** (sections 6-7). Effort: medium.
   Gain: P90 stuck times and alt uptake per persona before building.
5. **Persona think-aloud panel on screenshots and text** (section 6). Effort: small. Gain: "what do I do next"
   gaps found before Brian.
6. **Vale and generated category pages** (section 8). Effort: small. Gain: style and category display for free.
7. **Blockout experiment on one machine** (section 4). Effort: one day plus a GPU check. Gain: unknown; run it as
   a bake-off with a clear stop rule.

Not recommended now: in-game LLM bots on the modded client (fragile, competes for the single game slot), and
spec-as-source workflows (Böckeler's critique applies; our specs are already long).

## 10. Limits of this research

- Several 2026 items are preprints seen through abstracts or summaries; flagged Weak where so.
- No source studies alternative-recipe design in modpacks; section 5's proofs are my transfer from PDDL
  reachability and LP production planning.
- Licence of Hunyuan3D-Omni for use from France and VRAM availability on the workstation are non vérifié.
- Persona simulation numbers come from one text-prototype study; equivalence ratios may not transfer.
