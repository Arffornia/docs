# Pipelines inventory (2026-12-16)

> **Superseded on two points (2026-12-17).** Alternative recipes are priced as one unit, the **gain** = base raw
> cost / alternative raw cost, in the band of spec 029 D2 (catalogue question Q4). Alternatives are visible to
> every player from the start (decision log 2026-12-16), so hidden discoveries are dropped. The body below is as written on 2026-12-16.

Read-only inventory of every content and production pipeline Arffornia has. For each: stages, quality gates, where a
human decides, known failures. Then the pipelines that are missing for the owner's vision of 2026-12-16 (logical,
tested, fun progression; Arffornia machines that gate milestones; multi-mod alternative recipes; a playable
Create + AE2 + magic + agriculture slice).

**Sources:** `origin/main` of every repo as of this morning, fetched into a scratch archive. The local checkouts are
stale; see finding X1. Also read: agent-kit `origin/main` 7d8c8f2, the installed plugin cache, open agent-kit
`harness-feedback` issues #19 to #33, `ops/handoff-2026-12-16.md`, `ops/beta1-gaps-2026-12-16.md`, the decisions log,
and `docs/docs/research/visual-quality-pipeline-2026-12.md`.

**Not verified:** no tool was run. Every stage and gate below comes from docs, Makefiles, skills and CI files. I did
not execute any of them. Board 4 was not read.

---

## 0. Cross-cutting findings (read first)

| # | Finding | Evidence | Impact |
|---|---|---|---|
| X1 | **The installed agent-kit plugin is from 2026-12-09.** It has no `visual-tournament` skill. Yet the Assets skills on main (`machine-model`, `cosmetic-pet`) now require `/arffornia:visual-tournament` at P0. | `~/.claude/plugins/installed_plugins.json`: `166428f38a86`, lastUpdated 2026-12-09. The skill list holds no `arffornia:visual-tournament`. agent-kit main has it since #31 (16 Dec). | Agents that follow the Assets skill cannot load the step it requires. They will improvise the tournament or skip it. |
| X2 | **Stale local checkouts and ghost skills.** Local `Arffornia_Assets` main is at 7434800 (8 Nov), while origin is at 4025f6b (16 Dec). The skill list registers `machine-model` and `cosmetic-pet` 6 times, from worktrees (`wt-assets-235`, `-concepts26`, `-elev-ctrl`, `-elev-detail`, `-elev224-export`), and some of those worktrees no longer exist. | `git log -1` per repo; the session's skill listing | An agent can load an old copy of a skill. The old copies predate the process-sheet rule, the tournament and the no-glow rule. |
| X3 | **The no-glow rule (2026-12-16) is not in the skills.** `machine-model` still says "glowing windows", "Glow only where hot or powered", and tier trims with "violet energy conduits" and "teal lights". `cosmetic-pet` has `lamp`/`hot` glow ramps and "glow tasteful". The website hero has "light pools and glows". | Assets `.claude/skills/*/SKILL.md`, `tools/scenes/website-hero/README.md`; decisions log, Art direction, 2026-12-16 | The next model or render breaks an owner rule while passing every gate. Spec 002 is already fixed on docs main. |
| X4 | **Owner verdicts are not tied to a dated source** (agent-kit#33). The phase runner accepted an owner `keep` 0.24 s after the evaluator's score. | Assets#25, `phase.json` | The P6 gate can be forged without intent. Nothing checks the decisions log. |
| X5 | **The judge calibration set is tiny.** `evals/judge-pairs/owner-verdicts.json` holds 10 verdicts. The research asks for 30 to 50 and 80 % agreement before trusting the judge. | agent-kit main | The tournament can rank but must not filter alone. Every rejected round (Assembler x6, screens x3) should have been logged as pairs. Today it is not systematic. |
| X6 | **The Claude reviewer gates P1 to P5 with an absolute 7/10.** The research says absolute VLM scores bunch at 6-7 and are unreliable. Pairwise comparison is only used at P0. | `docs/MODEL-PHASES.md`, research §1.2 | Elevator P2 looped 4 → 5 → 6. The Smelter passed P5 and then scored 4/10 in game (agent-kit#21). |
| X7 | **No pipeline starts from game design.** Every visual pipeline starts at "a machine to draw". Nothing decides *which* machine exists, what it makes, for which mod categories, and which alternative recipes it carries. Spec 028 did this by hand once (the Assembler, the combos). | §3 | This is the core of Brian's vision, and it is the least tooled part. |

---

## 1. Harness and delivery pipelines (agent-kit)

### 1.1 Code delivery: ticket → branch → review → PR → merge

| | |
|---|---|
| **Where** | agent-kit skills `work-ticket`, `debug`, `verify`, `review` (+ agents `review-finder`, `review-verifier`, `reviewer`, `security-reviewer`, `test-writer`, `verifier`), `publish`; hooks in `plugins/arffornia/hooks` |
| **Stages** | issue → branch `<type>/<n>-slug` in `wt-<repo>-<slug>` → test from the acceptance criteria → implement → `make check` → `/arffornia:review` (risk-routed: parallel finders, then one verifier per candidate) → review stamp per tree → `/arffornia:publish` (branch, secrets, check, evidence) → CI → agent merge (allowed since 2026-12-08) |
| **Gates** | Stop hook blocks until `make check` is green and the tree is stamped. CI per repo. Review keeps only confirmed findings. |
| **Human decides** | Tags, releases, production, infra merges. Class-C PRs are held for a playtest (Arffornia_Playtest checklists). |
| **Known failures** | #29: the stop hook runs `make check` outside `nix develop`, so docs fails without noodle/mkdocs and the website fails under PHP 8.3. #30: review asked on a checkout that only gained a worktree. #26: the round cap leaves round-3 fixes unstamped. #23: no base for stacked branches. #24: `risk.py` needs PyYAML on bare NixOS python. #25: GameTest OOM under a 4 GB scope with no `-Xmx`. |

### 1.2 Harness improvement loop

| | |
|---|---|
| **Where** | skills `harness-feedback`, `harness-audit`; automations `harness-feedback`, `review-feedback`, `harness-audit`, `practice-watch`, `quality-score`, `doc-gardener`, `onboarding-audit`, `security-audit`, `deps-upgrade`, `weekly-brief` (`automations/schedule.tsv`, run by `run-local.sh` at session start when due, never on timers); `evals/` (triggers, reviewer, judge) |
| **Stages** | owner correction or repeated friction → issue labelled `harness-feedback` with evidence and a patch → monthly batch → agent-kit PR → plugin reinstall |
| **Gates** | `evals/run.py check` offline; trigger and reviewer evals with `claude -p`. Only 1 reviewer case is committed. |
| **Human decides** | Brian merges agent-kit (agents never push there). |
| **Known failures** | 15 open issues (#19 to #33) and none closed. The loop collects much faster than it applies. The last step, reinstalling the plugin, is not automated, hence X1. #19: session-start exits silently at the workspace root on a stale install. #22, #28: the orchestrator idles on a clock or an owner decision, and has no usage signal. #20: owner questions must name a server with its role. |

### 1.3 Visual tournament (choose among candidates)

| | |
|---|---|
| **Where** | agent-kit `skills/visual-tournament` (`scripts/tournament.py`: `schedule`, `judge`, `rank`, calibration); `evals/judge-pairs/owner-verdicts.json` |
| **Stages** | `brief.md` (goal, 3-6 references including one approved asset *of the same kind*, 5-8 yes/no criteria) → separate critique agent (blocking items fixed) → 4-6 divergent candidates → cheap drops → pairwise judge, each order in a fresh isolated call → Bradley-Terry rank with `p_first` and a position-bias flag → top 2-3 to Brian → his pick logged as calibration pairs |
| **Gates** | `POSITION-BIASED` above 20 % flips means noise. `p_first` < 0.6 means the top 3 goes to Brian, not a single winner. The judge is trusted only above 80 % agreement with owner pairs. |
| **Human decides** | The final pick among 2-3. |
| **Known failures** | First run (16 Dec): the Sonnet judge scored instead of comparing, the Opus judge saw both orders in one context, and the anchor was the wrong kind (a Smelter for an Assembler). Fixed in #31. Calibration is 8-9/10 on 10 pairs, a 49-94 % interval. Not installed locally (X1). The Assembler v2 page still reads 3-5/10. |

### 1.4 Framing, challenge, planning, handoff

`cadrage` (interview → PROJECT.md or a spec), `challenge` (against, for, alternatives, pre-mortem, jury), `exec-plan`
(checked-in plan + tasks.json), `prio` (rank issues), `handoff`, `onboard`, `explain`, `learning-card`. The human
decides on scope at cadrage and on priority. Gap: nothing links `cadrage` to the visual brief of 1.3. A spec's
"player experience" section is not turned into tournament criteria automatically.

---

## 2. Visual and asset pipelines (Arffornia_Assets unless stated)

### 2.1 Concept images (image lab)

| | |
|---|---|
| **Where** | `tools/pix/lab.sh` and `tools/pix/round.sh` (rounds as TSV + `groups.json`, `THEME=magic|wardrobe`); older `tools/concepts/generate.py`, `review.py`, `brief.json`, `machines.json` (lineage modes); image-generation-lab (ComfyUI in Docker, `qwen21-q4`, about 30 s per image, RTX 5080); Concept Picker artifact (`tools/pix/picker/pack.mjs`) |
| **Stages** | process sheet (machines) or fit sheet (wearables) → brief → TSV of prompts → GPU render → contact sheet → drop broken and near-duplicate images → tournament → Picker → Brian's pick in `picks.json` and the decisions log |
| **Gates** | `generate.py check` (lineage consistency); a picker "prediction score" per round |
| **Human decides** | The concept pick (P0). The only stage where his opinion is cheap. |
| **Known failures** | The Assembler (6 directions) and the machine screens (3) were all rejected on 16 Dec because no process sheet came first (agent-kit#32, #21). AI images draw "crates" unless the mechanism is in the prompt. The docker stack must be stopped after use. Two generations of tooling coexist (`tools/concepts` against `tools/pix/round.sh`). |

### 2.2 Machine model (P0-P6)

| | |
|---|---|
| **Where** | skill `.claude/skills/machine-model`; `docs/MACHINE-PIPELINE.md`, `MODEL-PHASES.md`, `MODEL-RULES.md`; `tools/pix/phase.mjs`, `build.mjs`, `pix.mjs`, `parts.mjs`, `palettes.mjs`, `tools/da/kit.mjs`; `tools/lint` (`checks.mjs`, `mechanics.mjs`, `geom.mjs`); `tools/pix/visibility.mjs`; `tools/pix/bench` (Oritech references); `geckolib.mjs`; `gif.mjs`; viewer (`tools/pix/viewer/pack.mjs`) |
| **Stages** | P0 process sheet (`<id>.process.md`: step, real-world basis, part, animation) + concepts → P1 part plan and clay blockout → P2 shape against the concept → P3 face pass → P4 rig and animation (`working`; from tier 2 also `packaged` and `deploy`) → P5 GeckoLib export, true-size render, `--ingame` → P6 Brian. Ledger `tools/pix/machines/<id>.phases.json`. |
| **Gates** | Deterministic lint: overlap, floating, stability, footprint over the sweep, ports, cantilever, z-fight, texel density, bare share ≤ 0.55, gears (centre distance, ω·r, tooth pitch and phase), belts, drives and power sources, joints, whole-turn loops, thin moving parts, deploy. `visibility.mjs`: process parts readable at 420 px (P2). A fresh Claude reviewer must give 7/10 or more, 3 loops at most, then escalation. `npm test` covers the lint. |
| **Human decides** | P0 pick and P6 keep, maybe or no. Process sheets are validated by Claude alone (owner rule). |
| **Known failures** | Smelter merged in game, then 4/10 "process unreadable", and Elevator P2 stuck at 4-6/10 (agent-kit#21). Static sheets shown to Brian instead of the interactive viewer (#27). Owner verdict written without a source (#33). The no-glow rule is missing (X3). Not proven by the lint: material flowing downhill, fluid levels, bevel drives, cam-tappet contact. `MACHINE-MODEL-STATUS.md` was last updated on 7-8 Nov. Brian's newer rules ("nothing tall and busy on top", "the function decides the machine") are only in the handoff and agent-kit#32. |

### 2.3 Cosmetics and pets (wardrobe)

| | |
|---|---|
| **Where** | skill `.claude/skills/cosmetic-pet`; `docs/COSMETICS-PIPELINE.md`, `-BENCHMARK.md`, `-GAME-DESIGN.md`; `tools/wardrobe/*` (`build`, `lint`, `rules.json`, `gait`, `dangle`, `closeup`, `gallery`, `bench`); shared `phase.mjs` |
| **Stages** | brief + `THEME=wardrobe` concept round + tournament → fit sheet → model as code → build (lint, GeckoLib, render) → gallery (Wardrobe artifact) → Brian keep, maybe or no → `<round>.picks.json` |
| **Gates** | Wardrobe lint: fit over 24 poses and both arm widths, helmet, face cover, back band y 12-22, dangles settle, gait (planted feet, IK), house ramps only, budget per slot, ability allowlist and caps, `detail` floors; machine physics applied to wearables; `lint.test.mjs` builds every example |
| **Human decides** | Concept pick, keep, maybe or no per item, ability design. |
| **Known failures** | #33 (forged owner keep on the sparrow). No in-game proof yet: `make cosmetic-preview` is planned but not built. The mod render layer does not exist, so G16 is not started in Mods. The sparrow looked like a small robot in 3D. Abilities have no pets spec yet. |

### 2.4 Item icons and UI icons

`tools/pix/items/icon.mjs` + `components.mjs`: 16x16 item textures painted by code, lit from the top left like
vanilla, with a provenance rule (the icon shows the mods it eats). `tools/icons/iso` renders isometric UI icons
(`npm run icons:ui`). Gates: none automated beyond the build. Human: Brian picked set I1 on 16 Dec. Gaps: no palette or
readability lint for 16x16 icons and no tournament use yet. The website icon export (`Arffornia_Website
scripts/icons`, `make icons-export|icons-publish`, `scripts/item-names.sh`) renders *pack* items for the site, a
separate pipeline.

### 2.5 Render outputs and website hero

`render/build.mjs` driven by `pipeline.json`: per model an icon (1024²), a night card, a turntable (mp4/webp), a
sprite sheet and an animated SVG. `render/publish.mjs` copies them into consumer checkouts and is never pushed by CI.
`tools/scenes/website-hero`: an isometric three.js factory loop with a `validate.mjs` (+ test) and violation lists.
Known failures: the site videos still show the old Smelter crown (handoff). The hero uses conveyors and "light pools
and glows", against the 2026-12-15 and 2026-12-16 rules (X3). Nothing re-renders when a model changes upstream.

### 2.6 GUI mockups (in-game screens, new DA)

| | |
|---|---|
| **Where** | `Arffornia_Assets/ingame-ui-mockup/` (**uncommitted**): HTML/CSS mockups (`src/*.html`, `tokens.css`), `tools/shoot*.cjs` (headless shots), `compare.py` (before and after), `pairs.py`; `machines-v2/` (brief, refs, tourney, eval, eval2, Python renderers `mcgui.py`, `smelter.py`, `assembler.py`, `elevator.py`); token generators `Arffornia_Mods/tools/tokens`, Website `make tokens` |
| **Stages** | brief → HTML mockup → screenshot at 1080 → before and after board → tournament → Brian |
| **Gates** | None automated: gui-lint only runs on in-game shots, not on mockups. |
| **Human decides** | Layout choice (3 options pending, Mods#238). |
| **Known failures** | v1 rejected as "too simple, fully custom". Brian wants the vanilla grey frame with an animated process diagram. Item counts overflow their slots in v2. Nothing is committed, so the work exists only on this disk. |

### 2.7 In-game GUI QA (Arffornia_Mods)

| | |
|---|---|
| **Where** | `make screens` (spec 007 baselines, `tools/screens/screens.py`, masks, `screens-approve`), `achievement-screens`, `tutorial-screens`, `ponder-screens`, `station-screens`, `gui-lint` + `tools/gui-lint/gui_lint.py` (P0 rules GUI-01..28: overflow, overlap, fit, contrast 4.5:1, text size, pixel scale, truncation, HUD zone; scales 1-4, 1280x960, 4K, EN and FR); skills `mc-ui-check`, `mc-ux-gate`; agent `ux-evaluator`; CI `ui-tests.yml` (nightly 03:17), `ingame-gates.yml` (nightly 18:17) |
| **Gates** | gui-lint fails on any P0 violation. Screens are compared to baselines. The ux-evaluator gives a verdict from screenshots only. |
| **Human decides** | Look and feel; baselines are approved by `screens-approve`. |
| **Known failures** | The checks are good at text and layout but say nothing about "does the screen explain the process". The vanilla-frame process diagram (G7) has no rule yet. |

### 2.8 Zones (spawn, arenas, station)

`Arffornia_Mods/tools/build` (Python DSL `dsl.py`, `plan.py`, `build.py`, `check.py`, `export.py`, `nbt.py`,
`BUILD_RULES.md` B1-B13, `zones/station.py`) with skill `mc-zone-build`; `make zone`, `zone-preview` (placed on real
terrain, fixed seed, manifest cameras), `spawn-preview`, `capsule-preview`. Gates: `check.py` (palette shares, accent
≤ 10 %, light flood with 0 spawnable dark surfaces) plus screenshots read by the agent. Human: Brian judged the spawn
"too weak" (8 Dec) and is looking for an open-source spawn. Not placed on prod without his validation.
`tools/elevator` (`import_model.py`, `layout.py`, `platform.py`) turns the Elevator model into a placed structure.

### 2.9 Machine scenes (dev screenshots)

`make scene SCENE=smelter|alloy_furnace|alloy_craft|heliostat|settling_tank|tunnel_kiln|tour|elevator|all` under
xvfb, with a recipe pack from `tools/scene/recipe-pack`. This gives evidence for P5 `--ingame`. No automatic judge
is attached.

---

## 3. Game content pipelines

### 3.1 Progression graph: dump → generator → checks → website → recipe pack → mod

| | |
|---|---|
| **Where** | Mods `/arffornia dump recipes` (`graph/DumpCommand.java`, `RecipeGraphDumpGameTests`; reports banned and replaced recipes since Mods#232); docs `scripts/recipe_graph.py compact|check`, `progression_gen.py`, `progression_check.py`, `progression.py convert|lint`; inputs `mod-tags.json`, `basics.json`, `stage1-tutorial.json`, `milestone-names.json`, `staged-equivalents.json`; `make progression-generate|progression-check|progression-lint`; Website `progression:import-draft`, the editor (`/admin/progression`, badges), `PublishProgressionDraft`, `RecipeDatapackService` → `recipe-pack.zip`; Mods fetches the pack at boot (`/arffornia recipes reload`); `tools/progression/refresh-model-snapshot.sh` feeds `TutorialLintTest` |
| **Stages** | full-pack dedicated-server dump (326 mods, about 35.8k recipes) → compact graph → deterministic generator (candidates, keystones, tier families, caps per mod, gating by wrapping originals in `arffornia:staged`) → editor checks + completability → report, register of excluded mods, design lint, checklist against the hand tree → import draft on staging → publish (admin) → datapack → server |
| **Gates** | Same input gives the same bytes. Completability 370/370, 0 leaks, 0 never-craftable, 0 unwrapped originals. The design lint follows `design-rules.md` (rules A, V, C...). `test_*.py` run in docs `make check`. `import-draft` reports 0 errors. |
| **Human decides** | What goes into a draft, publishing to prod (his), the tutorial list, tags, caps. |
| **Known failures** | Staging and prod drift: the prod pack bans 6 of the 7 stage-1 keystones until Brian publishes v6 (docs#168). "Power is a proxy" (tier words, depth): there is no throughput or FE model. Basics exist only for stages 1-3. Shallowest route only. Loot, rituals and multiblock formation are invisible to the check. Delivery counts grow to millions at stage 11. Stage 1 is a hard stop in the persona walk until deliveries are filled. **The generator gates existing mod content. It has no notion of Arffornia alternative recipes beyond hand-written combos** (X7). |

### 3.2 Persona playthroughs (simulated)

`docs/specs/017-progression-model/personas-and-playthroughs.md`: 5 personas (newcomer, modded veteran, team of 4,
min-maxer, builder) walked by hand over the tree, with hour estimates. **It is a document, not a tool.** It is not
re-run when the graph changes, and the numbers are "estimates to rank problems". The real-client counterpart is the
tutorial playthrough (3.3), which covers only two tutorials.

### 3.3 Tutorials and first hour

Data in Mods (`tutorials`, rules `tutorials.md`, `tutorial-client.md`) → `TutorialLintTest` against the live model
snapshot → `make playthrough TUT=new_player|first_steps [NO_SKIP=1]` (headless client, xdotool, WebGUI runtime,
screenshots and a report) → CI `playthrough.yml` on every PR (Mods#237, 10/10 green, about 6 min) and nightly at
04:41 → `mc-ux-gate` + `ux-evaluator` → owner replay before a release. Website: `TutorialEventController`,
`TutorialFunnel`, admin funnel page (telemetry). Human: Brian's two-account playtest (G22) is still missing.

### 3.4 Mod machines (code side)

Skill `mc-machine` (MachineType + model + lang + data recipes, or a checklist on Crafter-style code), `mc-gametest`
(about 430 GameTests), datagen (`ComponentRecipeProvider`, `make data`), GeckoLib files copied from Assets P5.
Gates: GameTests in CI (`gametest.yml`), `make check`. Human: function and look. Gap: the link from a spec 028 recipe
table to datagen and to the dump is manual and was proven once (spec 028 "Proof").

### 3.5 Achievements, crates, shop rewards

Achievements: catalogue seed (`SeedAchievementCatalogue`, `ComputeAchievementRarity`, `BackfillAchievement`), Mods
`achievement` tests, `make achievement-screens`. Crates: spec 020, `CrateOddsTest`, `StreakCalendarTest`. Rewards:
`RewardPlannerTest`, the reward ledger. Gates: unit tests. Human: Brian reviews the 43 achievement names (G23) and
crates on the test slot (G21). There is no content lint for loot tables.

### 3.6 Guide and wiki

Guide source in Mods (`GuideSourceTest`), generated guide resources, Website `scripts/wiki-sync.sh` copies it into
`resources/wiki`. Gate: the source test. There is no step for "guide chapter per new mechanic" (G2 is a manual item).

### 3.7 Translations

Skill `i18n-sync` (key parity across launcher, website and mod, placeholders, FR drafts marked for review), Website
`make lint-i18n` (`scripts/lint-i18n.php`), Mods `LangFilesTest`, `LanguageWatchTest`, gui-lint in FR, milestone names
FR and EN (docs#166, 370 entries). Human: none formal. French drafts are "marked for review" but no one is assigned.

### 3.8 Paths, kits and quests (spec 027)

The website side is seeded (`SeedPathCatalogue`, Website#264-267). The spec defines the content as data and a
**`check-content` tool that runs in CI only**: ids exist, items are not gated, and `team_has` on gated quests. **It
does not exist**: a grep of Mods, Website and docs found nothing. Kits and quests are not written (G11).

---

## 4. Release and ops pipelines

| Pipeline | Where | Stages and gates | Human | Known failures |
|---|---|---|---|---|
| Mod release | Mods `prerelease.yml` (pre-release jars), `build.yml`; agent-kit `release-notes` (EN and FR player notes, drafts only) | build → pre-release jar → replay both tutorials on final main (`NO_SKIP=1`) → notes draft → tag | Tag and release are Brian's | Staging sleeps 03:00-07:00, which blocks playthroughs that need it |
| Modpack change | agent-kit `modpack-change`; Provisioning `make indexes`, `make locks`, `generateIndexes.ts`, `generateModLocks.ts`, CI `build_app`, `generateExtIndex` | resolve the exact file → NeoForge 1.21.1, side, deps, duplicates → regenerate indexes and locks → one content PR | Mod choice | Spec 011 mod intake is still "Draft: needs decisions" |
| Launcher | Launcher `make check` (lint, arch guards, preload exposure, tests, build), `make smoke` (real launch on the test slot under xvfb), `beta.yml`, `release.yml` | as listed | Release is Brian's, no signing for the beta | Launcher rework (#130) is out of Beta 1 |
| Playtest slots | Arffornia_Playtest `playtest up <pr>`, `envfiles` pack-files, `checklists/sessions.json`, `agent/` autonomous playtester | slot per PR → URL + 10 min checklist → Brian | Brian plays | The autonomous playtester is "not wired in yet". Batched owner tests are the rule (2026-12-09) |
| Docs and architecture | docs `make check` (script tests, noodle lint, `mkdocs --strict`), skill `noodle-arffornia`, `make discover` | as listed | | #29 (hook outside nix develop) |
| Board | docs `scripts/sync_board.py`, `chantiers.py`, `board-sync.yml` | | Brian sets priorities | Board 4 is not readable by agents until `gh auth refresh -s project` (handoff) |
| Ideation (one-off) | `docs/docs/research/opportunity-landscape-2026-12/` (A-J + SYNTHESIS), idea issues docs#107-131, `cadrage`, `challenge` | research → synthesis → idea issues | Brian picks | One-shot, not a loop (see 5.6) |

---

## 5. Missing pipelines

Ranked by how much they serve the vision of 16 Dec and the Create + AE2 + magic + agriculture slice. For each: what
is missing, a proposed shape that reuses what exists, and where Brian decides.

### 5.1 Machine and component design (the game-design front of every machine) — highest value

**Missing.** Nothing decides which shared Arffornia machines exist, what each makes, for which mod categories, which
alternative recipes it carries, and which mods it needs. Spec 028 did it once by hand (the Assembler, three combos).
The art pipeline then starts from "draw machine X". This is the gap behind the rejected Assembler round (X7).

**Proposed shape.**
1. A *component catalogue* as data (docs, next to `basics.json`): each component, the mod categories that consume it
   (`mod-tags.json` tags), its real-world process, and the stage.
2. A *machine roster*: each machine, the function that fits it (a heavy hammer for hard metal parts, laser or
   engraving for microelectronics), the components it makes, its power, and the mods it needs. A lint checks: few
   machines, every category covered, each machine serves 3 or more categories, no machine per mod.
3. The process sheet as the first artifact, before any concept (agent-kit#32). The Assets P0 sheet moves here and is
   checked against the roster.
4. Hand-off to 3.1 (recipes into the dump), 2.2 (model), 2.6 (GUI diagram from the same process steps) and 3.4 (code).

**Human decides:** the roster and the function of each machine, once, on one page. Not per image.

### 5.2 Alternative recipes and balance tuning

**Missing.** Combo recipes follow one rule ("+100 % yield at most, never speed", 2026-12-08), but nothing generates,
prices or checks them. "Power is a proxy": there is no throughput, FE or time-to-craft model. Delivery counts grow to
12.5 M at stage 11. Persona hours are estimates written by hand.

**Proposed shape.** A cost model over the compact graph: raw items, time, energy by type (Create SU, FE, mana, ...),
and the number of mods touched. Outputs:
- for each alternative recipe, the saving against the base and a check that it rewards without being overpowered:
  cheaper or other resources, ≤ +100 % yield, and the base route always exists;
- per stage, the expected hours per persona, re-computed on every graph change, so the personas doc becomes a CI
  report;
- a flag when one mod's route dominates every other.

The G3 target ("first delivery under 20 min") becomes a test.

**Human decides:** target hours per stage and the reward ceiling for combos.

### 5.3 Vertical slice integration (Create + AE2 + magic + agriculture)

**Missing.** There is no pipeline that takes a slice from graph to playable: pick the mods → roster subset (5.1) →
generate and check the sub-graph → recipes in the mod → models and GUIs → a scripted playthrough of the slice → a
Brian playtest on a slot. The parts exist (3.1, 3.3, Arffornia_Playtest), but the playthrough harness only knows two
tutorials.

**Proposed shape.** Add a `SLICE=` filter to the generator (by mod list), a "slice" scenario in the playthrough
harness (or the Playtest `agent/` playtester once wired), and a checklist card generated from the slice for the
batched owner test.

### 5.4 Kits, quests and paths content (spec 027)

**Missing.** The `check-content` tool is specified and not built. There is no authoring flow for quests and kits.
**Proposed shape:** catalogue JSON → `check-content` in CI (ids exist, not gated or `team_has`, path kits hold only
their own mods' tools, P9) → generated EN and FR texts through `i18n-sync` → a review table for Brian (names and
rewards) → seed. Reuse the trigger format of 023 and 024.

### 5.5 Events and the live loop

**Missing entirely.** Weekly Orbital Directive (docs#116), seasonal events, the Founders Monument (docs#111), event
arenas (`mc-zone-build` mentions them but no event data exists), announcements. **Proposed shape:** event definition
as data (goal type that never completes milestones, scaling to active players, rewards through the reward ledger,
dates) → lint → staging dry run → news post draft (`release-notes`-like) → Brian schedules.

### 5.6 Player feedback loop

**Missing.** Telemetry exists (tutorial funnel, `ArfforniaMetrics`), but nothing reads it on a schedule. There is no
intake for player bug reports or Discord feedback, and no interview cadence. `J-method-and-gaps.md` proposes weekly
interviews, a pinned "what annoyed you today" thread and a quarterly Kano poll. **Proposed shape:** a `player-pulse`
automation (like `weekly-brief`): funnel drop-offs, stage times against the 5.2 targets, crash and log counts,
tagged feedback → a short report and proposed issues. Brian triages. It needs players first, so it starts with the
closed beta.

### 5.7 Feature ideation as a loop

The opportunity landscape was a one-off. **Proposed:** a monthly or per-milestone `ideation` automation that
re-reads feedback (5.6), the board and competitor patch notes, scores ideas (ICE and carry cost, as J proposes) and
appends to the idea issues. Brian keeps the filter.

### 5.8 Shop and cosmetic catalogue

The wardrobe makes items, and Website has `SeedCosmeticCatalogue`. Nothing connects them: from a kept item to a
catalogue entry (earn, price in cosmetic currency per ADR 0018, supporter or event flag, FR and EN) to a preview
render (2.5) to the website and mod sync. The crate and shop item tables (G15) have no lint. **Proposed:** generate
the catalogue entry from `meta.fr`/`earn` at P6 keep, then a `check-content` extension for loot tables (odds sum, no
paid keys, earnable free to play).

### 5.9 Mod intake (new mod into the progression)

`modpack-change` adds a mod file. Spec 011 (draft) is the content side: tags, keystones, excluded or partial register,
where its machines sit, which Arffornia components it consumes or feeds (5.1). **Proposed:** `modpack-change` →
fresh dump → generator diff for that mod only → roster impact → Brian ok.

### 5.10 Smaller gaps

- **Process diagram for machine GUIs**: generate the animated vanilla-frame diagram from the same process steps as
  the model (5.1 → 2.6 → Mods screen), with a gui-lint rule for slot count overflow.
- **Owner-verdict ledger**: one dated source per verdict, used by the phase runner (agent-kit#33) and auto-appended
  as judge pairs (X5).
- **Re-render on model change**: site videos and hero (2.5) rebuild when a model changes in `concepts/pix`.
- **Sound and particles**: `meta.fx` is "a contract for the mod". There is no sound pipeline at all.
- **Lore and naming**: milestone names were rewritten in one batch (docs#166). There is no style guide or lint for
  new names and descriptions.
- **Server performance budget**: there is a per-slot budget for cosmetics, but no TPS or entity budget for machines
  and multiblocks.
- **French review**: drafts are marked for review, but there is no reviewer or queue.

---

## 6. Suggested next steps (smallest first)

1. Reinstall the agent-kit plugin from main and prune dead worktree skill registrations (X1, X2). Pull local mains.
2. Patch the `machine-model`, `cosmetic-pet` skills and the hero README for the no-glow rule (X3). Land agent-kit#32
   and #33.
3. Commit `ingame-ui-mockup/` on a branch so the GUI work is not only on disk (2.6).
4. Write the machine roster and component catalogue for the slice (5.1). It is a docs spec that `cadrage`,
   `challenge` and the tournament can run on, and it needs one owner sitting.
5. Build `check-content` (5.4) and a first cost model (5.2) in docs `scripts/`, both deterministic and offline.
