# AI-native features (research and proposals, 2026-12)

| | |
|---|---|
| **Date** | 2026-12-16 |
| **Kind** | Research note with ranked proposals. Nothing here is decided or planned |
| **Inputs** | Innovation burst `ops/burst-2026-12-16/innovation.md` (15 ideas, sources) and progression research `ops/burst-2026-12-16/progression-sota.md` (alternate recipe principles P1-P14, lints) |
| **Does not repeat** | [Opportunity landscape](opportunity-landscape-2026-12/SYNTHESIS.md): E08 AI guide NPC (parked), weekly briefing, crash-log matcher, the generator and completability proofs of [spec 017](../specs/017-progression-model/spec.md) |
| **Confidence** | Desk research from web search summaries. No AI cost measured, no prices checked, no player data |

## Summary

- **Stance: AI at authoring time, plain data at run time.** A model proposes structured data (recipes, reports, IDs, rules). A deterministic validator accepts or rejects it. The game runs the checked data without calling a model. No player ever chats freely with a model.
- **The field is open.** Search found no official generative AI feature at Hypixel, Wynncraft or Origin Realms; big servers use ML only for anticheat. Where Winds Meet's chatbot NPCs went viral for praise and for abuse, which confirms keeping minors away from free chat. Project Sid and Mindcraft show that AI agents in Minecraft work but are costly and unreliable.
- **Top 5:** 1 Discovery Bench (cross-mod alternate recipes generated offline, credited to the first team that runs them), 2 Factory Inspector, 3 Rival Consortium, 4 Black-box accident reports, 5 Graph Pathfinder.
- **Key fix to idea 1.** The burst draft hid alternates until someone found them. That breaks progression principle P5 (every alternate visible) and invites "dead option" and datamining problems. This page proposes a **silhouette** version: the alternate always works and always shows its output, machine, mod categories and gain; only its exact inputs stay masked until a team first runs it.
- **First slice, docs only, no game slot:** the alternate-recipe pool for idea 1 (useful even if the discovery mechanic is rejected) and the accident report prototype of idea 4.
- **Before any runtime AI (ideas 2, 5, 8, 9):** one owner decision on a single AI gateway, equal per-player quotas, a monthly cap and the privacy policy text ([spec 012](../specs/012-legal-compliance.md)).

## 1. Ground rules for every proposal

| # | Rule | Why |
|---|---|---|
| G1 | The model outputs only schema-checked data: recipe JSON, report text from facts, item or milestone IDs, DSL rules | A validator can stand between model and game |
| G2 | Free-form player text never reaches a model whose output other players see, except translation (idea 9) with moderation | Minors on the server; Where Winds Meet abuse |
| G3 | Runtime calls go through one website gateway that holds the key, with a timeout and a deterministic fallback | One place for cost caps, quotas and logs |
| G4 | Quotas are equal for all players. Supporters never get more AI calls if it gives an advantage | No pay-to-win |
| G5 | AI-written text and images are labelled. Humans stay the named creators: discoverers, builders, voters | Part of the audience is hostile to "AI slop" (Mojang statement, VRChat protests) |
| G6 | Facts come from data. The model only explains, ranks or picks from fixed lists | No hallucinated numbers |
| G7 | Owner rules hold for anything generated: rewards never OP and never forced; milestones complete only in the Space Elevator ([ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md)); no glow or magic look; family-friendly names | [Decision log](../decisions/log.md) |
| G8 | The workstation GPU is batch only. Anything players wait on uses a hosted API or a small CPU model, never a model on a game worker | PC often off; homelab memory is tight |

## 2. What exists elsewhere

| Who | AI they ship | Lesson |
|---|---|---|
| Hypixel, Wynncraft, Origin Realms | No official generative feature found; ML anticheat | Content and play AI is unclaimed ground |
| Mojang | Publicly rejects generative AI in its own development | Label AI output, credit humans |
| Where Winds Meet (2025) | LLM chatbot NPCs | Buzz and abuse in equal measure |
| Project Sid, Mindcraft | Many LLM agents in Minecraft | Good stories, high cost, weak teamwork, security risk on public servers |
| Infinite Craft | LLM answers each combination once, then caches | The hook is being **first** to discover, not the AI |
| MC-Bench | Humans vote on AI builds | Humans judge; AI judging humans has no precedent found |
| NeoForge LLM mods | Small Fabric/Ollama projects | Nothing to depend on; build a thin layer |

Sources are listed in the burst report. Retention or cost data for AI features on a live Minecraft server was not found.

## 3. Ranking

Wow and feasibility on a 1-5 scale, score = W x F. Feasibility is on our stack: NeoForge 1.21.1 mod, Laravel site, homelab k8s, the generator in docs, local GPU for batch.

| Rank | Idea | W | F | Score | Runtime AI | Serves |
|---|---|---|---|---|---|---|
| 1 | Discovery Bench | 5 | 4 | 20 | None | Cross-mod alternates, rewarded not forced |
| 2 | Factory Inspector | 4 | 4 | 16 | On click | Newcomer and min-maxer, alternates surfaced in context |
| 3 | Rival Consortium | 4 | 4 | 16 | Daily batch | Small-server crowd gap |
| 4 | Black-box accident reports | 3 | 5 | 15 | Per incident, batch | Realistic mechanics, cheapest text test |
| 5 | Graph Pathfinder | 3 | 5 | 15 | Intent only | Newcomer; safe reframe of E08 |
| 6 | Lost Expedition caches | 4 | 3 | 12 | None | Exploration, teaches alternates |
| 7 | Team Chronicle | 3 | 4 | 12 | Weekly batch | Story and community |
| 8 | Dispatcher (plain language to safe DSL) | 5 | 2 | 10 | At compile | Logistics for non-programmers |
| 9 | Live FR/EN chat bridge | 2 | 5 | 10 | Per message | Bilingual server |
| 10 | Mod taste radar | 2 | 5 | 10 | Nightly batch | Mod categories on the site |
| 11 | Stuck-team Director | 3 | 3 | 9 | Hourly batch | Unsticking via alternates |
| 12 | Team insignia forge | 3 | 3 | 9 | Per request | Team identity on machines |
| 13 | Build Critic | 3 | 3 | 9 | Per contest | Builder persona |
| 14 | Plan Table | 4 | 2 | 8 | Per plan | Logistics help; may remove the fun |
| 15 | Patent Office | 4 | 2 | 8 | Batch | Needs the economy decision first |

## 4. Top 5 mini-specs

### 4.1 Discovery Bench: first team to run an alternate gets its name on it

Issue: [docs#176](https://github.com/Arffornia/docs/issues/176).

**Player experience.** In JEI and the graph, the Arffornia Press shows a dashed route to *precision gear set* with a "+50 %" badge and two category chips, *motion* (Create) and *binding* (magic). The inputs show as "?". The player reasons: Create rotation into the press, and something magic as a binder. They try a source-gem slurry. It works. Chat says *"Team Renard discovered the Cold-Pressed Gear Set"*; the route now shows its inputs for everyone, with the team's name, in JEI, the graph and on the website.

**Design.**

| Element | Proposal |
|---|---|
| Pool | 20-40 alternates per stage, all passing the [design-rules](../specs/017-progression-model/design-rules.md) lints plus the proposed `alt_*` lints (P1-P6, P9) |
| Visibility | Silhouette: output, machine, mod categories, gain badge always shown. Inputs masked until first run. The recipe works for everyone from day one: discovery reveals, it never unlocks |
| Gain | Target 1.25x-1.5x per raw input, hard cap 2x, never stacked on one step (P3) |
| Where | Machines only, never the crafting table (P4); fits the shared machines (Assembler, a forging press, an engraver) |
| Credit | Server-wide ledger (website DB): first team, date, players. Achievement hook ([spec 024](../specs/024-achievements-and-badges.md)) |
| Hint | A wrong try consumes nothing and returns a grade: "right shape, wrong binder". Counts matching ingredient roles only |
| Never | Completes a milestone, opens a path earlier than its stage, replaces a base recipe, gives a random unlock |

**How AI enables it.** Offline, a model reads the pack recipe dump, `mod-tags.json` and the machine catalogue, and proposes many cross-mod alternates with an ingredient `role` per input (structure, motion, energy, control, storage, binding, organic), a name and flavour line in EN and FR, and a "why it makes physical sense" note (hammer for hard metal, engraver for circuits). The generator lints and completability check filter them. A persona evaluator rates logic and fun. Brian signs off the pool. It ships as datapack recipes with an `alternate_of` field. Writing 100 such recipes by hand is the bottleneck the AI removes.

**Feasibility on our stack.** High. Datapack recipes (spec 001), machine framework (spec 002) and generator (spec 017) exist. New: `alternate_of` and `role` fields, an inputs-masked JEI/EMI category, a ledger table and endpoint, a chat and graph announcement. No model at run time.

**Risks.**

| Risk | Mitigation |
|---|---|
| Datamining the pool from the datapack | Recipes are visible anyway in silhouette; only inputs are masked, so a leak spoils a puzzle, not balance |
| Alternate becomes mandatory | `alt_gain_band`, `alt_only_route`; persona playthrough that ignores all alternates must finish each stage |
| Dead or nonsense alternates | `alt_dominated`, `ingredient_role_missing`, evaluator pass, owner sign-off |
| Brute-force tries by automation | Rate limit per machine, real inputs required for a try |
| Anti-AI sentiment | Recipes are curated data; label the pool "AI-assisted, human-approved" |

**Prototype (1-2 days, docs only).** A script asks Claude for 50 alternates for Create + AE2 + one magic + one agriculture mod against the spec 028 items and the Assembler. Run them through the lints. Measure accept rate; a persona evaluator scores names and logic. Success: 15+ accepted alternates rated "logical and fun". The pool is reused by the vertical slice even if the discovery mechanic is rejected.

**Decision needed.** (a) Silhouette discovery, (b) all alternates fully visible with no discovery layer (pool still AI-generated), or (c) no AI in recipe authoring.

### 4.2 Factory Inspector: the wrench explains your production line

Issue: [docs#177](https://github.com/Arffornia/docs/issues/177).

**Player experience.** Sneak-click the Arffornia wrench on a slow line. After a 60 s measurement a clipboard opens: *"The Assembler waits on gaskets 62 % of the time. Your kiln has one firebox and runs at half speed. A second kiln, or Create rotation on the Assembler, would double output."* Markers float over the two culprits. Measured numbers sit next to the text.

**Design.** A deterministic scan walks connected inventories, pipes and machines in a bounded radius, samples working, idle and blocked ticks for 60 s, and builds a small JSON graph (machine, recipe, rate, idle reason, buffer fill). The model only ranks the measured facts and writes the explanation in the player's language and level, choosing at most two fixes from a fixed list of fix types, one of which is "an alternate route exists in machine X with mod Y". Unknown blocks show as "black box".

**Feasibility.** Medium-high. Arffornia machines already expose state for their screens. Other mods are read through NeoForge energy, item and fluid capabilities. The mod calls the website gateway (G3).

**Risks.** Cost: one call of a few thousand tokens per inspection; equal daily quota per player (G4). Wrong advice: model picks from fixed fix types, numbers shown. Server load: bounded radius, low sampling rate, one inspection per player at a time. No free player text.

**Prototype (2-3 days, no game client).** Dump one stage 1 line (Smelter, Alloy Furnace, Assembler) as JSON with fake rates; make 10 variants with planted bottlenecks; fixed prompt. Success: the planted bottleneck is named first in 10 of 10.

**Decision needed.** Accept runtime AI calls through a website gateway with equal quotas (blocks ideas 2, 5, 8, 9).

### 4.3 Rival Consortium: a simulated company racing the server

Issue: [docs#178](https://github.com/Arffornia/docs/issues/178).

**Player experience.** Every morning the board shows a dispatch from the *Helion Consortium*, a fictional rival company: it reached stage 2 yesterday, it is short on osmium, it offers a contract. An active team can beat it to the first stage 3 launch and earn a title.

**Design.** The rival is simulated, not a bot in the world. Its pace follows the generator's cost model, tuned from the real players' median so an active team wins. A daily batch writes the dispatch, picks a "need" from the graph for contracts, and keeps a character bible (CEO, engineers, mishaps) in a validated JSON state file. Contracts are a separate delivery target type with normal rewards; they never complete milestones (ADR 0017).

**Feasibility.** High. Website batch job, a board panel, a new contract target type. No game slot.

**Risks.** Feels fake if the pace is wrong: tune from telemetry, show clearly that it is fiction. Text safety: no player input; family-friendly prompt and a reviewer pass in CI during the first weeks. Overlap with the contract board idea ([docs#119](https://github.com/Arffornia/docs/issues/119)): the rival can be its first client. Cost: one call a day.

**Prototype (1 day).** Generate 14 days of dispatches from a simulated curve over the stage 1-3 graph. Team-player and newcomer persona evaluators say whether they want to beat the rival.

**Decision needed.** Is a fictional rival on-brand for Arffornia, and may contracts pay normal rewards?

### 4.4 Black-box accident reports

Issue: [docs#179](https://github.com/Arffornia/docs/issues/179).

**Player experience.** The accelerator beam was misaligned and broke a wall. Next morning the team mailbox holds a report from the *Bureau of Industrial Incidents*: timeline, root cause (*detector 7 sat one block off after a chunk reload*), three contributing factors, one dry joke. The team pins it on the base wall.

**Design.** A black-box recorder keeps the last N seconds of structured events near an incident: misaligned beam breaks (owner decision 2026-11-29), Elevator launch failures, machine overheats or explosions from other mods' events, a player caught in a Create saw. A batch job turns the log into a blameless report in aviation-investigation style, in the player's language, delivered as a vanilla written book and a website page. One call per incident, deduplicated, capped per team per day.

**Feasibility.** Very high. Event hooks, a JSON log, a batch job.

**Risks.** Low. No player text input. Never mock a named player; blame the system. Labelled AI-written. Spam: cap per team per day.

**Prototype (half a day).** Three fake logs (beam misalignment, Elevator launched empty, Create saw accident). Generate reports. A persona evaluator says whether they read to the end and what they would change in their base. This is the cheapest test of whether players like AI-written text at all.

**Decision needed.** Go for the docs prototype; if it pleases, decide book, website or both.

### 4.5 Graph Pathfinder: say what you want, see the path

Issue: [docs#180](https://github.com/Arffornia/docs/issues/180).

**Player experience.** In the graph's Ctrl+K box the player types *jetpack* or *je veux voler*. The graph highlights the three milestones still needed, the machines on the way, and a dashed alternate route through another mod. No prose answer.

**Design.** The safe version of E08. The model never writes text to the player. It maps free intent ("fly", "infinite water", "store lots of stuff") to item and milestone IDs from the snapshot; the existing graph code computes the path. Embeddings of EN and FR names are precomputed at snapshot time and searched in the browser; a small classification call is used only for vague intents. The UI shows the top 3 targets and the player picks.

**Feasibility.** Very high. Ctrl+K exists in the viewer (decision 2026-11-21). Snapshot build already runs in docs.

**Risks.** Wrong mapping: top 3, player chooses. Cost near zero with precomputed embeddings. Free text goes to a model only for vague intents, and its output is a list of IDs, so injection has nothing to say.

**Prototype (1 day).** Embed the stage 1-3 snapshot names, run 40 newcomer-style queries in FR and EN, measure top-3 hit rate. Success: 85 % or more.

**Decision needed.** Allow the optional classification call (otherwise ship embeddings only, no runtime AI).

## 5. Ideas 6-15 in brief

| # | Idea | Player experience | AI role | Main risk | Prototype | Decision |
|---|---|---|---|---|---|---|
| 6 | Lost Expedition caches | A wrecked rig with a logbook and a schematic page pointing to an alternate route | Offline stories, logbooks, build plans from the idea 1 pool, built with `tools/build` | Generic-looking builds; uses the game slot for review | One site, evaluator on screenshots | After idea 1 |
| 7 | Team Chronicle | Per-team history page with a chapter per week | Weekly prose around facts (milestones, incidents of idea 4) | Players dislike being narrated: opt-in, veto per chapter | 3 chapters from a fake 3-week log | Opt-in narrative on the site |
| 8 | Dispatcher | Type a logistics rule in plain words, confirm compiled blocks, it runs | Compiles text once into a bounded DSL; deterministic interpreter | Interpreter and GUI work; must not outclass AE2/Create logistics | 50 requests FR/EN, compile accuracy | Runtime gateway first |
| 9 | Live FR/EN chat bridge | Each player reads chat in their language, original on hover | Translation plus a moderation flag | Cost scales with chat; privacy policy must name the processor | Replay modded-slang chat lines | Runtime gateway first |
| 10 | Mod taste radar | Site profile radar by category, one "sideways" mod suggestion tied to an alternate | One sentence per player, nightly | Feels pushy: one suggestion, never a notification | 3 fake profiles | Needs idea 1 pool |
| 11 | Stuck-team Director | After a long stall, a side contract with an alternate route that uses what the team has | Matches stall to team mods, picks from the validated pool | Patronising: rare, dismissible, opt-out | Simulate stalls from persona playthroughs | Needs stats (spec 019) |
| 12 | Team insignia forge | Describe a logo, pick one of four pixel decals, stamped on the team's machines | Constrained image generation plus vision moderation | Offensive prompts and hidden symbols: filter, vision pass, human queue | 20 prompts at 16x16 | Moderation queue owner |
| 13 | Build Critic | Private rubric feedback on a contest build before the human vote | Vision scoring on fixed-angle screenshots | "AI judging art": feedback only, never a ranking | Score past machine rounds vs Brian's verdicts | After contests exist |
| 14 | Plan Table | Ghost layout of a ratio-correct chain | Layout planning, validated ratios | Removes the design fun; models weak at space | 5 stage 1 chains in a grid | Park |
| 15 | Patent Office | File a design, novelty check, license it to other teams | Embedding similarity, patent text | Economy abuse; economy undecided ([docs#136](https://github.com/Arffornia/docs/issues/136)) | None before economy decision | Park |

## 6. Cross-cutting risks

| Risk | Rule |
|---|---|
| Minors and free chat | G2. Player text only where the output is a schema (5, 8) or a translation (9), with moderation |
| Cost | G3, G4 and a global monthly cap. Each prototype measures tokens per call before any estimate. Prices not checked here |
| Hostile audience | G5. Opt-out for narrative features (7, 4) |
| Hallucination | G6. Validator between model and game |
| Machine or API down | G8. Timeout and deterministic fallback text on every runtime call |
| Law | EU AI Act Article 50 transparency duties for AI-generated content and AI interaction apply from August 2026. **To verify** with spec 012; the privacy policy must name the AI processor |
| Owner rules | G7 |

## 7. Proposed next steps

1. Status page "à décider": idea 1 option (a), (b) or (c), and go for the idea 4 docs prototype.
2. If idea 1 is (a) or (b): an agent generates the 50-candidate pool for Create + AE2 + one magic + one agriculture mod and runs it through the lints. Report accept rate and evaluator scores. The accepted pool feeds the vertical slice.
3. In parallel: idea 4 prototype on three fake logs.
4. No runtime AI work (2, 5 classification, 8, 9) before one owner decision on the gateway, quotas, monthly cap and privacy text.

## Gaps

- Evidence is from web search summaries; no full papers, no player interviews.
- No cost per call measured and no model prices checked.
- The EU AI Act timing and scope need a legal check.
- The silhouette variant of idea 1 is an untested inference that reconciles the burst idea with progression principle P5; the prototype should test whether masked inputs still feel fair.
