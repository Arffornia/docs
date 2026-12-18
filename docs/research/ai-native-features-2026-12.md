# AI-native features (research and proposals, 2026-12)

| | |
|---|---|
| **Date** | 2026-12-16, revised the same day after two independent reviews (see [Review notes](#review-notes)) |
| **Kind** | Research note with ranked proposals. Decided since (owner, 2026-12-16, [decision log](../decisions/log.md)): alternates are visible to all players from the start (idea 1 option (b)); the slice mods are Create, AE2, Ars Nouveau and Farmer's Delight; no live AI talking to players in season 1, AI only to prepare events ([spec 030](../specs/030-daily-orders-and-live-events.md) D6). Everything else is open, for Brian |
| **Inputs** | Innovation burst `ops/burst-2026-12-16/innovation.md` (15 ideas, sources) and progression research `ops/burst-2026-12-16/progression-sota.md` (alternate recipe principles P1-P14, proposed `alt_*` lints), slice analysis `ops/burst-2026-12-16/slice-candidates.md`. All three live in the `ops` repo |
| **Does not repeat** | [Opportunity landscape](opportunity-landscape-2026-12/SYNTHESIS.md): E08 AI guide NPC (parked), weekly briefing, crash-log matcher, the generator and completability proofs of [spec 017](../specs/017-progression-model/spec.md) |
| **Confidence** | Desk research from web search summaries. No AI cost measured, no prices checked, no player data. Scores are reasoned opinions against the rubric in section 3 |

## Summary

- **Stance: authoring-time AI by default.** A model proposes structured data (recipes, report text from facts, IDs). A deterministic validator accepts or rejects it, and the game runs the checked data. Runtime calls (ideas 2 prose layer, 5 embeddings or classifier, 8, 9) happen only after the owner decides on the G3 gateway, and not in season 1 for anything that talks to players (spec 030 D6). No model output from free player text ever reaches other players, except moderated translation (idea 9).
- **The field looks open.** Search found no official generative AI feature at Hypixel, Wynncraft or Origin Realms (absence from search, not verified). Where Winds Meet's chatbot NPCs drew praise and abuse. Project Sid and Mindcraft show AI agents in Minecraft work but are costly and unreliable.
- **Top 5 after re-scoring for players:** 1 Alternate pool with pioneer credit, 2 Graph Pathfinder (its Ctrl+K palette already exists), 3 Factory Inspector (numbers first, no AI in v1), 4 Black-box accident reports, 5 Team Chronicle. Rival Consortium drops to 9: it is blocked on stats (spec 019) and the economy (docs#136).
- **Idea 1: option (b), decided 2026-12-16.** Every alternate is fully visible from the start (owner: "alternative recipes are visible to all players from the start, not hidden for discovery"). Masked inputs (option a) are out. Still open: whether the pool may be AI-proposed, and the "first team to run it" credit (section 7).
- **Beta 1 scope.** Only the alternate pool is Beta-1 relevant, and only as part of the playable slice (Create + AE2 + Ars Nouveau + Farmer's Delight). Everything else is "Plus tard" until Brian names it.

## 1. Ground rules for every proposal

| # | Rule | Why |
|---|---|---|
| G1 | The model outputs only schema-checked data: recipe JSON, report text from facts, item or milestone IDs, DSL rules | A validator can stand between model and game |
| G2 | Free-form player text never reaches a model whose output other players see, except translation (idea 9) with moderation | Minors on the server; Where Winds Meet abuse |
| G3 | Runtime calls go through one website gateway that holds the key, with a timeout and a deterministic fallback | One place for cost caps, quotas and logs |
| G4 | Quotas are equal for all players. Supporters never get more AI calls if it gives an advantage | No pay-to-win |
| G5 | AI-written text and images are labelled. Humans stay the named creators: discoverers, builders, voters | Part of the audience is hostile to "AI slop" (Mojang statement, VRChat protests) |
| G6 | Facts come from data. The model only explains, ranks or picks from fixed lists | No hallucinated numbers |
| G7 | Owner rules hold for anything generated: rewards never OP and never forced; milestones complete only in the Space Elevator ([ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md)); no glow, emissive light or magic look in visuals; family-friendly names | [Decision log](../decisions/log.md) |
| G8 | The workstation GPU is batch only. Anything players wait on uses a hosted API or a small CPU model, never a model on a game worker | PC often off; homelab memory is tight |
| G9 | Every feature works for an evening group (2 h a night) and for a solo player, not only for the most active team. Server-first credit is extra, never the only reward | Persona review 2026-12-16 |

## 2. What exists elsewhere

| Who | AI they ship | Lesson | Source |
|---|---|---|---|
| Hypixel, Wynncraft, Origin Realms | No official generative feature found; ML anticheat at Hypixel | Content and play AI looks unclaimed. Absence from search, **unverified** | [Hypixel Watchdog petition](https://www.change.org/p/eliminate-watchdog-prediction-anticheat-on-the-hypixel-network) |
| Mojang | Publicly rejects generative AI in its own development | Label AI output, credit humans | [TechRadar](https://www.techradar.com/gaming/gaming-industry/minecraft-developer-rejects-generative-ai-its-important-that-it-makes-us-feel-happy-to-create-as-humans) |
| Where Winds Meet (2025) | LLM chatbot NPCs | Buzz and abuse in equal measure | [Wccftech](https://wccftech.com/where-winds-meet-ai-chatbot-npcs-are-unironically-the-games-best-feature/), [PCGamesN](https://www.pcgamesn.com/where-winds-meet/reception-ai-chatbots) |
| Project Sid, Mindcraft | Many LLM agents in Minecraft | Good stories, high cost, weak teamwork, security risk on public servers | [arXiv 2411.00114](https://arxiv.org/abs/2411.00114), [Mindcraft README](https://raw.githubusercontent.com/mindcraft-bots/mindcraft/develop/README.md) |
| Infinite Craft | LLM answers each combination once, then caches | The hook is being **first** to discover, not the AI | [PC Gamer](https://pcgamer.com/this-browser-based-endless-crafting-game-starts-you-off-with-fire-and-water-but-it-quickly-escalates-to-god-the-big-bang-and-yin-yoda) |
| MC-Bench | Humans vote on AI builds | Humans judge; AI judging humans has no precedent found | [TechCrunch](https://techcrunch.com/2025/03/20/a-high-schooler-built-a-website-that-lets-you-challenge-ai-models-to-a-minecraft-build-off) |
| VRChat | Community protest against AI content | Label and limit AI content | [Kotaku](https://kotaku.com/vr-chat-community-protests-an-influx-of-ai-slop-onto-platform-hurting-discoverability-2000742109) |
| NeoForge LLM mods | Small Fabric/Ollama projects | Nothing to depend on; build a thin layer | [CraftAgent](https://modrinth.com/mod/craftagent), [AI NPC](https://modrinth.com/mod/ai-npc) |

The full source list is in `ops/burst-2026-12-16/innovation.md`. Retention or cost data for AI features on a live Minecraft server was not found.

## 3. Ranking

**Player value** is scored 1-5 per persona: N newcomer, O optimiser, M magic or farming lover, E evening friends group (2 h a night). It is the sum, 4-20. The personas are those of [personas-and-playthroughs](../specs/017-progression-model/personas-and-playthroughs.md), condensed.

**Feasibility F** = 5 minus the number of unresolved blockers (owner decisions, unbuilt specs) minus new subsystems beyond the first, floor 1. Blockers are listed so the score can be checked.

**Score** = Value x F. W (wow from the developer side) is kept for reference only.

| Rank | # | Idea | N | O | M | E | Value | F | Blockers and new subsystems | Score | W |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Alternate pool with pioneer credit, option (b) | 2 | 5 | 4 | 3 | 14 | 4 | New: `alt_*` lints, `alternate_of` field, ledger | 56 | 5 |
| 2 | 5 | Graph Pathfinder | 5 | 1 | 4 | 3 | 13 | 4 | Ctrl+K palette exists in the graph (re-scored 2026-12-17); new: intent table. Embeddings blocked on encoder choice | 52 | 3 |
| 3 | 2 | Factory Inspector, numbers first | 4 | 5 | 2 | 3 | 14 | 3 | New: scan, clipboard item, markers. AI prose layer blocked on G3 | 42 | 4 |
| 4 | 4 | Black-box accident reports | 3 | 2 | 2 | 5 | 12 | 3 | New: event recorder, batch writer, book-at-login delivery | 36 | 3 |
| 5 | 7 | Team Chronicle | 2 | 1 | 3 | 4 | 10 | 3 | Needs idea 4 events; batch writer shared with idea 4 | 30 | 3 |
| 6 | 6 | Lost Expedition caches | 3 | 3 | 3 | 4 | 13 | 2 | Needs idea 1 pool; uses the game slot for review | 26 | 4 |
| 7 | 10 | Mod taste radar | 2 | 1 | 3 | 2 | 8 | 3 | Needs idea 1 pool | 24 | 2 |
| 8 | 11 | Stuck-team Director | 4 | 1 | 3 | 4 | 12 | 2 | Blocked: spec 019 stats | 24 | 3 |
| 9 | 3 | Rival Consortium | 2 | 3 | 2 | 3 | 10 | 2 | Blocked: spec 019 stats, economy docs#136; new contract target | 20 | 4 |
| 10 | 9 | Live FR/EN chat bridge | 3 | 1 | 2 | 3 | 9 | 2 | Blocked: G3 gateway, privacy text | 18 | 2 |
| 11 | 12 | Team insignia from fixed lists | 2 | 1 | 2 | 4 | 9 | 2 | Art-direction review; decal rendering on machines | 18 | 3 |
| 12 | 13 | Build Critic | 2 | 1 | 2 | 2 | 7 | 2 | Contests do not exist | 14 | 3 |
| 13 | 8 | Dispatcher | 3 | 2 | 2 | 3 | 10 | 1 | Blocked: G3; DSL, interpreter, GUI | 10 | 5 |
| 14 | 15 | Patent Office | 1 | 4 | 1 | 2 | 8 | 1 | Blocked: economy docs#136 | 8 | 4 |
| 15 | 14 | Plan Table | 2 | 2 | 1 | 2 | 7 | 1 | Layout solver; may remove the fun | 7 | 4 |

Idea numbers (#) stay stable because issues docs#176-180 use them.

## 4. Top mini-specs

Sections keep the idea numbers. Idea 3 (Rival Consortium) keeps its mini-spec because its issue exists, with its blockers stated.

### 4.1 Idea 1: alternate pool with pioneer credit

Issue: [docs#176](https://github.com/Arffornia/docs/issues/176).

**Slice mod set.** Create, AE2, Ars Nouveau (magic) and Farmer's Delight (agriculture), as recommended in `ops/burst-2026-12-16/slice-candidates.md`, plus the stage 1 carry-ins Mekanism and Mystical Agriculture. The four slice mods are an owner decision (2026-12-16); the carry-ins follow the slice plan's D2, still open (recommendation there: keep them, they are already stage 1 inputs).

**Player experience, option (b), decided.** In JEI and the graph, `waxed_wire` shows two routes in the Assembler. Base: 1 copper ingot + 1 string + 1 honeycomb → 4. Alternate, dashed, badge "+50 % wire per copper", chip *organic* (Farmer's Delight): 1 copper ingot + 1 canvas + 1 honeycomb → 6. Cloth-wrapped wire is a real historical insulation. The farming player sees a reward for the crops they already grow, with no Create or AE2 needed. The first team on the server to run it gets *"Pioneer: Team Renard"* on the recipe page in the graph and on the website. Every team that runs it for the first time gets its own "found it ourselves" team badge.

**Design.**

| Element | Proposal |
|---|---|
| Visibility | Every alternate fully visible from the start, dimmed until its machine and inputs are reachable (P5). No masked inputs |
| Throughput-optional | Alternates are optional for stage completion **and** for reasonable pace. A base-recipe factory must reach every milestone within the stage curve tolerance |
| Gain | Spec 029 owns the bands ([docs#185](https://github.com/Arffornia/docs/pull/185), its D2, open): 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0, in raw cost per output. Cheaper-input type shows a swap badge instead, for example "-1 string, +1 canvas" |
| Chain cap | As spec 029: chain gain warning above 3.0, error above 4.0 (its D9, open). This note first proposed 2x |
| Where | Machines only, never the crafting table (P4). The other mod feeds or drives the machine, it does not add a decorative per-craft ingredient. One physical operation per machine (P10): the spec 028 Assembler stations (C3 walking beam: hearth, tilt hammer, lever press, tar and wax pots). New machines such as a forging press or an engraver are proposals for [spec 003](../specs/003-machine-tier-plan.md), not part of this pool |
| Pool quotas | Slice target 12-20 alternates. At least a quarter use inputs only from magic, agriculture, vanilla or Arffornia, with no Create or AE2. At least one per slice mod |
| Credit | Authoritative ledger in the mod (SavedData): recipe id → first FTB team, tick, players. The first server tick wins; the server thread gives a deterministic order inside one tick. A solo player is credited through FTB's personal party. Synced to the website through the [ADR 0012](../decisions/0012-keep-laravel-add-outbox-events.md) outbox with idempotent key `alt:<recipe id>`; the website being down only delays display. Achievement hook ([spec 024](../specs/024-achievements-and-badges.md)) |
| Team-relative credit | Per-team "found it ourselves" badge and "beat our own time" on a milestone, so evening groups get recognition (G9) |
| Never | Completes a milestone, opens a path earlier than its stage, replaces a base recipe, gives a random unlock, speeds up a machine (drive choice gives no buff, 2026-12-08) |

**Lints and checks.** The `alt_*` lints exist only in `ops/burst-2026-12-16/progression-sota.md`. Before the prototype they move into [design-rules](../specs/017-progression-model/design-rules.md) as proposed rules, with these additions:

| Code | Check | Level |
|---|---|---|
| `alt_gain_band` | As spec 029 (its D2, open): outside 1.15-1.5 for one extra currency or 1.5-2.0 for two or more warns, above 2.0 errors | warning / error |
| `alt_chain_gain` | As spec 029 (its D9, open): chain gain above 3.0 warns, above 4.0 errors | warning / error |
| `alt_stage_leak` | An alternate input is not reachable at the alternate's stage or earlier | error |
| `alt_only_route`, `alt_dominated`, `alt_same_currency`, `alt_handcraft`, `ingredient_role_missing` | As in progression-sota section 8 | as there |
| Completability without alternates | The completability proof passes with every alternate removed | error |
| Pacing with alternates | Stage times with all alternates used stay within the curve tolerance (86 h curve, 2026-11-28), because alternates cut the cost of the 1-2 Arffornia basics per delivery | warning |

**Roles visible to players.** Each gate ingredient's `role` (structure, motion, energy, control, storage, binding, organic) shows in its tooltip and in the graph, so the chips mean something.

**How AI enables it.** Offline, a model reads the pack recipe dump, `mod-tags.json` and spec 028, and proposes alternates with a role per input, a name and flavour line in EN and FR, and a "why it makes physical sense" note. The lints and completability check filter them. Ships as datapack recipes with an `alternate_of` field. No model at run time.

**Option (a), masked inputs, rejected by the owner decision of 2026-12-16** (alternates visible from the start). Kept for the record; the minimum spec it would have needed:

| Element | Requirement |
|---|---|
| Hiding | Undiscovered alternates live in a server-only registry, left out of the vanilla recipe sync. A custom JEI category is fed by an Arffornia packet with output, machine, categories and gain only. They are filtered out of the JEI-site export until discovered. A GameTest proves a client without the discovery receives no input list |
| Discovery scope | Per team: each team reveals its own inputs. The server ledger only records who was first |
| Try | A Try button on the machine screen, enabled only when every slot is filled; server-side; never fired by automation or ports. A wrong try consumes nothing and returns a grade per role. At most 3 graded tries per team per day. GameTests: no item consumed on a wrong try; the daily limit holds |
| Screen states | Silhouette (output, gain, role chips) → slots filled, Try enabled → grade per role shown → on success, recipe revealed for the team |

**Risks.**

| Risk | Mitigation |
|---|---|
| Alternate becomes mandatory | `alt_only_route`, pacing check, optimiser persona run on base recipes only |
| Gains compound | `alt_chain_gain` |
| Dead or nonsense alternates | `alt_dominated`, `ingredient_role_missing`, evaluator, owner sample sign-off |
| Alternates favour tech | Pool quota for magic plus agriculture only |
| Server-first race favours hardcore teams | Team-relative badges; pioneer credit is extra (G9) |
| Anti-AI sentiment | Curated data; label the pool "AI-assisted, human-approved" |

**Prototype.** Depends on spec 028 only; the unmerged machine catalogue (`wt-docs-machine-catalogue`) is not needed. Steps: (1) implement the `alt_*` lints and checks above in the generator, 1-2 days; (2) generate 40 candidates for the slice mod set against the Assembler, half a day; (3) evaluate, half a day.

Evaluation: the four personas score each accepted alternate 0-10 on machine-function logic, fun and clarity; pass mark 7. Negative cases must be rejected: one dominated alternate, one stage leak, one chain above 2x. Success: 12-20 accepted alternates at 7 or more, quotas met. Sign-off: the evaluator plus Brian on a 5-item sample per batch, not the whole pool.

**Decided 2026-12-16: (b).** Alternates are visible from the start; masked inputs (a) are out. Still open, for Brian: whether the pool may be AI-proposed at all, against (c) no AI in recipe authoring. Recommendation: AI-proposed, owner-reviewed, validated by the lints. This needs its own decision: spec 030 D6 covers event preparation only, not recipe authoring.

### 4.2 Idea 2: Factory Inspector, numbers first

Issue: [docs#177](https://github.com/Arffornia/docs/issues/177).

**Player experience.** Right-click a machine with the *Inspection Clipboard*, a separate item. The wrench keeps its current click and sneak-click bindings (side cycling, pylon config, ring check). After 60 s of measurement the clipboard shows a numbers table: *"Assembler: idle 62 %, waiting on copper ingots. Smelter: stopped 3 times, empty fuel. Fix: feed the Smelter's firebox from a coal buffer."* A plain block outline, in the vanilla selection style, marks the two culprits. No glow, no particles, no bloom (G7).

**Design.** A deterministic scan walks connected inventories, pipes and machines in a bounded radius. It samples working, idle and blocked ticks for Arffornia machines, and buffer fill and throughput deltas through item, fluid and energy capabilities for other blocks. Ranking is deterministic: most blocked or idle ticks first. Fixes come from a fixed list: add a buffer, fix fuel, fix input supply, add a machine, use alternate recipe X. Never drive-speed advice: all drives give the same craft time (spec 028, 2026-12-08), and combining kilns gives alloys and output, not speed (2026-11-29).

**Black boxes.** Other mods' machines, including magic ones, expose contents, not their working state. They show as "black box" with buffer and throughput deltas only. If black boxes are above 50 % of the scanned blocks, the report says so and shows only those deltas. The magic persona gets little from v1; stated as a known limit.

**AI layer, later and optional.** Once G3 is decided, a model may rewrite the same table as a short explanation in the player's language and level. It picks from the same fix list and shows the numbers. No quota wait on v1.

**Feasibility.** F=3: scan, clipboard item and markers are new. No AI in v1.

**Prototype (2 days, no game client).** JSON dumps of 12 stage 1 lines (Smelter, kiln, Assembler): 8 with planted bottlenecks, 2 with mixed idle and blocked causes, 2 dominated by black boxes. Success: the deterministic ranking names the planted bottleneck first in 8 of 8, and both black-box lines return the fallback. If the AI layer is tried, the four personas score clarity 0-10 with a pass mark of 7.

**Decision needed.** Go for v1 without AI. The AI layer waits for the G3 decision.

### 4.3 Idea 5: Graph Pathfinder

Issue: [docs#180](https://github.com/Arffornia/docs/issues/180).

**Player experience.** In the graph's command palette the player types *jetpack* or *je veux voler*. Chips let them prefer a category (magic, tech, agriculture). The graph shows the top 3 targets with a short "why this path" line listing the mods involved, for example *"Ars Nouveau: 3 milestones, no Create"*. The player picks one; the path lights up with the milestones still needed and the machines on the way. No prose answer.

**Design.** The no-AI baseline is lexical FR/EN search with a synonym list plus a curated intent table (fly, infinite water, store lots of stuff, about 50 intents), mapped to item and milestone IDs from the snapshot. The existing graph code computes the path. Optional upgrade: embeddings. Item-name embeddings can be precomputed, but the query must be embedded when typed. Either a small multilingual encoder runs in the browser (tens of MB, cold start), or a server call runs it, which is runtime AI under G3 and G8.

**Feasibility.** F=4 (re-scored 2026-12-17). The Ctrl+K palette exists in the website graph (`packages/progression-graph/src/view.ts:1084`, e2e `progression-graph.spec.ts`); the intent table and the path ranking are to build, and the launcher and mod have no palette.

**Prototype (1 day).** 40 newcomer-style queries in FR and EN against the stage 1-3 snapshot. Compare top-3 hit rate of the baseline and of embeddings. Success: the baseline reaches 85 %; embeddings are kept only if they add 10 points or more.

**Decision needed.** Ship the baseline. Embeddings only if the prototype shows the gain, then choose browser or gateway.

### 4.4 Idea 4: Black-box accident reports

Issue: [docs#179](https://github.com/Arffornia/docs/issues/179).

**Player experience.** A player moved a detector of the accelerator ring, the beam went out of line and broke a wall. At their next login each team member receives a written book from the *Bureau of Industrial Incidents*: timeline, root cause (*detector moved out of line two minutes before the run*), contributing factors, one dry joke. The team pins it on the base wall. The same report is on the team's website page.

**Design.**

| Element | Proposal |
|---|---|
| Recorder | Keeps the last N seconds of structured events near a team machine: Arffornia beam break on misalignment (decision 2026-11-29; new event to add), `LivingDeathEvent` with a Create saw damage type (type id not verified), `ExplosionEvent.Detonate` within range of a team machine. Space Elevator refusals are not incidents |
| Writer | Batch job turns the log into a blameless report in aviation-investigation style, in each reader's language (EN, FR) |
| Names | No report names a player as cause or as victim: "a team member". Blame the system |
| Delivery | A vanilla written book given to each team member at next login, plus a website page |
| Limits | Opt-out per team. At most 2 reports per team per day, deduplicated per incident. Labelled AI-written (G5) |

**Feasibility.** F=3: recorder, batch writer and delivery are new.

**Prototype (half a day, docs only).** Three fake logs: beam misalignment after a moved detector, a Create saw death, an explosion near a machine. The four personas score each report 0-10 on "would read to the end", "knows what to change in the base" and "tone not mocking". Pass mark 7.

**Decision needed.** None for Beta 1. Stays "Plus tard" until Brian names it.

### 4.5 Idea 3: Rival Consortium (rank 9, blocked)

Issue: [docs#178](https://github.com/Arffornia/docs/issues/178).

**Player experience.** The board shows an optional dispatch panel from the *Helion Consortium*, a fictional rival company paced against **your own team**: it is one step ahead of your last stage time and short on osmium. No notification; reading is optional. A 2 h-per-evening team can win.

**Design.** Simulated, not a bot in the world. Its pace follows the generator's cost model scaled to the team's own stage times. A daily batch writes the dispatch and keeps a character bible in a validated JSON state file. Contracts are delivered at a separate Contract Desk block, never the Space Elevator, and never complete milestones (ADR 0017).

**Blockers.** Team stage times need the stats of [spec 019](../specs/019-progression-editor-and-stats.md), not built. Contract rewards touch the undecided economy ([docs#136](https://github.com/Arffornia/docs/issues/136)). F=2.

**Prototype (1 day, after the blockers).** 14 days of dispatches from a simulated evening-group curve over stages 1-3. The four personas score 0-10 "I want to beat it" and "it does not feel like homework". Pass mark 7.

**Decision needed.** After spec 019 and docs#136: is a fictional rival on-brand?

## 5. Other ideas in brief

| # | Idea | Player experience | AI role | Main risk | Prototype | Decision |
|---|---|---|---|---|---|---|
| 6 | Lost Expedition caches | A wrecked rig with a logbook and a schematic page pointing to an alternate route | Offline stories, logbooks, build plans from the idea 1 pool, built with `tools/build` | Generic-looking builds; uses the game slot for review | One site, evaluator on screenshots | After idea 1 |
| 7 | Team Chronicle | Per-team history page with a chapter per week | Weekly prose around facts (milestones, incidents of idea 4) | Players dislike being narrated: opt-in, veto per chapter | 3 chapters from a fake 3-week log | Opt-in narrative on the site |
| 8 | Dispatcher | Type a logistics rule in plain words, confirm compiled blocks, it runs | Compiles text once into a bounded DSL; deterministic interpreter | Interpreter and GUI work; must not outclass AE2/Create logistics | 50 requests FR/EN, compile accuracy | Runtime gateway first |
| 9 | Live FR/EN chat bridge | Each player reads chat in their language, original on hover | Translation plus a moderation flag | Cost scales with chat; privacy policy must name the processor | Replay modded-slang chat lines | Runtime gateway first |
| 10 | Mod taste radar | Site profile radar by category, one "sideways" mod suggestion tied to an alternate | One sentence per player, nightly | Feels pushy: one suggestion, never a notification | 3 fake profiles | Needs idea 1 pool |
| 11 | Stuck-team Director | After a long stall, a side contract with an alternate route that uses what the team has | Matches stall to team mods, picks from the validated pool | Patronising: rare, dismissible, opt-out | Simulate stalls from persona playthroughs | Needs stats (spec 019) |
| 12 | Team insignia | Pick a shape, a symbol and colours from fixed lists; the decal is stamped on the team's machines | Offline: a model may draft the fixed symbol set once, reviewed by art direction. No free-text prompt, so G2 holds | Clashes with machine art rules: art-direction review of the set and of decal placement | 20 combinations on two machines | Art direction owner |
| 13 | Build Critic | Private rubric feedback on a contest build before the human vote | Vision scoring on fixed-angle screenshots | "AI judging art": feedback only, never a ranking | Score past machine rounds vs Brian's verdicts | After contests exist |
| 14 | Plan Table | Ghost layout of a ratio-correct chain | Layout planning, validated ratios | Removes the design fun; models weak at space | 5 stage 1 chains in a grid | Park |
| 15 | Patent Office | File a design, novelty check, license it to other teams | Embedding similarity, patent text | Economy abuse; economy undecided ([docs#136](https://github.com/Arffornia/docs/issues/136)) | None before economy decision | Park |

## 6. Cross-cutting risks

| Risk | Rule |
|---|---|
| Minors and free chat | G2. Player text only where the output is a schema (5, 8) or a translation (9), with moderation |
| Cost | G3, G4 and a global monthly cap. Each prototype measures tokens per call before any estimate. Prices not checked here |
| Hostile audience | G5. Opt-out for narrative features (4, 7) |
| Hallucination | G6. Validator between model and game |
| Machine or API down | G8. Timeout and deterministic fallback on every runtime call |
| Hardcore teams take all credit | G9. Team-relative badges next to every server-first credit |
| Law | EU AI Act Article 50 transparency duties for AI-generated content and AI interaction apply from August 2026. **To verify** with [spec 012](../specs/012-legal-compliance.md); the privacy policy must name the AI processor |
| Owner rules | G7 |

## 7. Proposed next steps

Beta 1 comes first (decision 2026-12-08) and the board allows at most 5 items in progress. Only step 2 is Beta-1 relevant, and only inside the playable-slice item, so it adds no board item. If the slice item is not in progress, step 2 waits.

1. Idea 1: option (b) is decided (2026-12-16). Open, for Brian: (i) may the pool be AI-proposed (recommendation: yes, owner-reviewed, section 4.1); (ii) the pioneer credit, first team named on the recipe page (recommendation: yes, cosmetic only).
2. Inside the slice item, if (i) is yes: move the `alt_*` rules into design-rules.md, implement the lints and checks of 4.1, generate and evaluate the pool for Create, AE2, Ars Nouveau and Farmer's Delight. Put 5-10 accepted alternates live in the slice. Playtest goal for Brian, about 30 minutes: build a base-recipe `waxed_wire` line, then switch it to the canvas alternate, and say whether the gain felt worth it and whether the farming route felt rewarded.
3. Ideas 2 (v1 without AI), 4 and 5 stay "Plus tard" until Brian names one.
4. No runtime AI work (2 prose layer, 5 embeddings by server, 8, 9) before one owner decision on the gateway, quotas, monthly cap and privacy text. Nothing that talks to players in season 1 (spec 030 D6). Batch AI text players read (idea 4 reports, 7 chronicle, 3 dispatches, 10 radar line) is reviewed by a human before it ships, as spec 030 P8 asks, or waits for season 2. Open, for Brian; recommendation: wait for season 2, since a daily review costs owner time every day.

## Gaps

- Evidence is from web search summaries; no full papers, no player interviews.
- No cost per call measured and no model prices checked.
- The EU AI Act timing and scope need a legal check.
- Whether other mods' magic machines expose any readable state for the Inspector is not verified.
- The Create saw damage type id is not verified.

## Review notes

Two independent reviews on 2026-12-16 scored the first draft 6/10 (player panel) and 4/10 (implementability). All issues were applied, with these exceptions or partial choices:

| Critique | Choice | Why |
|---|---|---|
| Consume inputs on a wrong try (option a) | Not taken; capped at 3 graded tries per team per day instead | Consuming inputs punishes newcomers more than optimisers, and does not stop bisection over several days anyway. The cap makes it a slow puzzle. Only relevant if (a) is chosen |
| Name the board item that step 2 displaces | Partly taken | Step 2 runs inside the existing playable-slice item, so it displaces nothing. Board: playable slice is the Bêta 1 item on project 4 (not verified from this worktree) |
| Factory Inspector example with `waxed_wire` starvation | Used copper ingots and Smelter fuel instead | `waxed_wire` is also an Assembler input (spec 028 thermopile and crystal detector); ingots and fuel were kept as the simpler example |
| Original Wow x Feasibility ranking | Replaced, W kept as a reference column | The reviews asked for a player-value axis and a checkable F; both are now the basis of the score |
