# Innovation burst: AI-enabled server features almost nobody has

> **Superseded on two points (2026-12-17).** Alternative recipes are priced as one unit, the **gain** = base raw
> cost / alternative raw cost, in the band of spec 029 D2 (catalogue question Q4). Alternatives are visible to
> every player from the start (decision log 2026-12-16), so hidden discoveries are dropped. The body below is as written on 2026-12-16.

Date: 2026-12-16. Author: agent (innovation burst). Data confidence: **desk research only**, from web search summaries. No full papers read, no lab measurement, no player data. Nothing here is decided. It feeds the "à décider" list, not the board.

Read first: `docs/docs/research/opportunity-landscape-2026-12/SYNTHESIS.md`. That catalogue already holds E08 "AI guide NPC" (parked: minors in chat, prompt injection), the auto-generated weekly briefing and timelapse (chapter I), the crash-log matcher (C) and the generator plus completability proofs (spec 017). None of the 15 ideas below repeats them. Idea 5 is a deliberate, safer reframe of E08 and says so.

## 0. The design stance that makes AI fit Arffornia

The owner wants a progression that is **logical, tested and proven completable**. Free-running LLMs are the opposite: unpredictable, costly per message, and risky with minors in chat. Most AI features on the market are chatbot NPCs, and that is where both the praise and the scandals come from (section 1).

So every idea below follows one rule: **AI at authoring or compile time, deterministic at run time.**

1. The model proposes structured data (recipes, layouts, DSL programs, text), never free behaviour.
2. A deterministic validator accepts or rejects it: the generator's balance rules, the completability check, a throughput simulation, a schema, an art-rule lint.
3. What ships is plain data (datapack JSON, lang strings, NBT, a DB row). The game runs it without calling a model.
4. Player text input, where it exists, is never echoed back by a model to other players without a filter, and children never get a free-form chat partner.

This turns the LLM into a compiler or a design assistant, which is the one place almost no server uses it. It also keeps the runtime cost near zero and fits the Brian rules: static proofs, no OP rewards, no fallback screens.

Two hardware facts shape feasibility:
- The RTX 5080 (16 GB) is on Brian's workstation, which is often off. Anything that runs **while players play** must use a hosted API (Claude Haiku class) or a small CPU model in the homelab. The local GPU suits **batch** generation only (images, pools of content).
- The homelab already has tight memory (G01 in the synthesis). Do not put a local LLM on a game worker.

## 1. What exists out there (research)

| Who | What AI they ship | Lesson | Confidence |
|---|---|---|---|
| Hypixel, Wynncraft, Origin Realms | No official generative AI feature found in search. Hypixel's Watchdog anticheat is described as ML-trained on player data (secondary blog). Wynncraft has only a third-party "Wynncopilot" helper mod | Big servers use ML for anticheat, not for content or play. The field is open | LOW-MED, search summaries only |
| Mojang | Publicly rejects generative AI in Minecraft's own development ("feel happy to create as humans") | Part of the audience is hostile to "AI slop". Label AI content, keep humans as the visible creators | MED (TechRadar) |
| Where Winds Meet (2025 MMO) | LLM chatbot NPCs everywhere. Viral praise ("dream come true"), and viral abuse (players made an NPC accept an invented pregnancy). Some players quit over it | Free chat NPCs drive buzz and abuse in equal measure. Unacceptable with minors | MED (PC Gamer, PCGamesN, Wccftech) |
| Altera Project Sid (2024) | 10 to 1000+ LLM agents in Minecraft formed an economy, jobs and a religion | Agent societies make great stories, but results were likely tuned and cost is high | MED (arXiv 2411.00114 abstract, press) |
| Mindcraft / MineCollab (2025) | LLM bots drive Mineflayer players with 47 tools; README warns against public servers with code execution on | Embodied bots are feasible but slow, unreliable at teamwork, and a security risk | MED (arXiv 2504.17950, README) |
| Minecraft LLM mods 2026 | AI-NPC Launcher, GPTbuddy, CraftAgent, AIBot, The Entity: mostly Fabric, Ollama or OpenAI, small projects | Nothing on NeoForge 1.21.1 worth depending on. Build our own thin layer | MED (Modrinth, CurseForge listings) |
| FTB Quests MCP, QuestTapestry | LLM agents write FTB quests live (11 downloads); QuestTapestry's AI generation is "under overhaul" | Generated quests repeat without rich context. Our generator already beats this | LOW-MED |
| Infinite Craft (2024) | Every combination is answered by an LLM, cached after the first ask; "first discovery" became the hook | The social fantasy of being *first* to discover something is the viral part, not the AI | MED (PC Gamer, Wikipedia) |
| MC-Bench | Humans vote on AI-made builds | Humans judge, AI makes. The reverse (AI judges humans) has no prior art we found | MED (TechCrunch) |
| AI game master research | Agentic GMs beat static ones on immersion; persistent world state is the unsolved problem; small specialised models cut cost | Keep state in validated data, not in narration | MED (arXiv 2502.19519, 2606.16014, 2601.23206) |
| ML anticheat plugins | OverWatch-ML, Watchcat, LumoAIDetector on Paper: per-player profiles plus heuristics | Already a known category; not novel enough to list | MED |

Gaps: Reddit not reachable, no retention data for any AI feature in Minecraft, no published cost per player-hour for LLM features in a live server, "1001 Nights" and "Vaudeville" not found by search.

## 2. The 15 ideas, ranked by wow x feasibility

Scale 1 to 5. Wow = how much a player would tell a friend. Feasibility = on our stack (NeoForge 1.21.1 mod, Laravel site, homelab k8s, generator in docs, local GPU for batch) with our team of agents. Score = W x F.

| Rank | Idea | W | F | Score | Runtime AI? | Fits owner vision |
|---|---|---|---|---|---|---|
| 1 | Discovery Bench: first-to-find alternative recipes | 5 | 4 | 20 | No | Alternative multi-mod recipes, rewarded not forced |
| 2 | Factory Inspector: wrench diagnosis of your production line | 4 | 4 | 16 | Yes, on click | Fun, logical, helps newcomer and min-maxer |
| 3 | Rival Consortium: a simulated AI company racing the server | 4 | 4 | 16 | Batch, daily | Solves the small-server crowd problem |
| 4 | Black-box accident reports | 3 | 5 | 15 | Batch, per event | Realistic mechanics, humour |
| 5 | Graph Pathfinder: say what you want, see the path | 3 | 5 | 15 | Yes, intent only | Newcomer persona, graph stays the UI |
| 6 | Lost Expedition caches | 4 | 3 | 12 | No | Exploration category, teaches alternatives |
| 7 | Team Chronicle and landmark canon | 3 | 4 | 12 | Batch, weekly | Story and community gaps of the synthesis |
| 8 | Dispatcher: plain-language logistics compiled to a safe DSL | 5 | 2 | 10 | Yes, at compile | A machine whose function fits: a control room |
| 9 | Live FR/EN chat bridge | 2 | 5 | 10 | Yes, per message | Bilingual server, "language must work everywhere" |
| 10 | Mod taste radar and one-step-sideways suggestion | 2 | 5 | 10 | Batch | Shows mod categories on the site |
| 11 | Stuck-team Director | 3 | 3 | 9 | Batch, hourly | Encourages more mods when a team stalls |
| 12 | Team insignia forge | 3 | 3 | 9 | Yes, per request | Team identity on machines |
| 13 | Build Critic: rubric feedback before a human vote | 3 | 3 | 9 | Batch, per contest | Builder persona |
| 14 | Plan Table: ghost layout for a recipe chain | 4 | 2 | 8 | Yes, per plan | Logistics help, risk of removing the fun |
| 15 | Patent Office with novelty check | 4 | 2 | 8 | Batch | Player-made designs, economy |

Recommended first slice: **1 + 4**, then **2**. Idea 1 is the strongest fit with the owner's multi-mod alternative-recipe vision and needs zero runtime AI. Idea 4 is the cheapest way to see if players enjoy AI-written text at all. Idea 2 is the first real runtime AI feature and needs a cost cap.

---

### 1. Discovery Bench: first-to-find alternative recipes

**Player fantasy.** "I fed Create pressure and an AE2 fluix crystal into the Arffornia Press in a way nobody had tried, and the server announced *Kylian's Cold-Pressed Gear*. Now everyone who uses that route gets 30% more gears, and my name is on it forever."

**How it works.** The owner's vision wants cheaper or more profitable alternative recipes made in machines that need several mods. Instead of listing them all in JEI from day one, part of them are **hidden discoveries**. When a player loads an unusual input set into an Arffornia machine (Assembler, Press, a future engraver), the machine checks a hidden pool. On a match, the recipe unlocks for everyone, credits the discoverer in the graph, the achievements and the website, and appears in JEI from then on. A failed try consumes nothing and gives a hint grade ("the press hums: the shape is right, the material is not").

**How AI enables it.** Infinite Craft's hook is "first discovery", but it lets the LLM invent anything live, which would break balance. Here the LLM works **offline**: it reads the mod recipes dump, mod-tags.json and the machine catalogue, and proposes hundreds of plausible cross-mod alternatives with a name, a one-line flavour text in EN and FR, and a "why it makes physical sense" note (a hammer for hard metal, an engraver for circuits). The existing generator and completability tools filter them: must need 2+ mod categories, must stay within a yield bonus cap (for example 10 to 30%), must not open a path earlier than its stage, must not replace a keystone. Brian or a reviewer agent signs off the pool. The pool ships as a datapack with recipes marked `hidden_until_discovered`.

**Feasibility.** High. The datapack recipe system (spec 001), the generator (spec 017) and the machine framework (spec 002) exist. New pieces: a discovery flag on recipes, a server-wide discovery ledger (website DB row), a hint function (count of matching inputs), a chat and graph announcement. No model at run time.

**Risks.**
- Balance: mitigated by the validator and the yield cap. Never OP, never required.
- Datamining: a client with the datapack could read the pool. Keep the hidden pool server-side only (recipes synced to the client only after discovery).
- Spoilers on Discord: acceptable, it is still a reward for the first finder.
- Brute-force automation of tries: rate-limit tries per machine, require real inputs.
- Cost: one batch generation per pack update, a few hundred calls.

**Cheap prototype (1-2 days, no game client).** In the docs repo, a script asks Claude for 50 alternative recipes for Create + AE2 + one magic + one farming mod against the current Assembler and spec 028 items. Run them through the generator's balance and completability checks. Measure the accept rate and have a persona evaluator rate the names and logic. Success = 15+ accepted recipes that an evaluator calls "logical and fun".

---

### 2. Factory Inspector: wrench diagnosis of your production line

**Player fantasy.** "My steel line is slow. I sneak-click the Arffornia wrench on it, and ten seconds later a clipboard appears: *the Assembler waits on gaskets 62% of the time; your alloy kiln has one firebox and runs at half speed; a second kiln or Create rotation on the Press would double output*. Little markers float over the two culprits."

**How AI enables it.** A deterministic scan does the measuring: from the clicked block, walk connected inventories, pipes and machines within a bounded radius, sample each machine's working, idle and blocked ticks over 60 s, and build a small JSON graph (machine, recipe, rate, idle reason, buffer fill). That part needs no AI. The LLM turns the graph into a ranked, human explanation in the player's language and the player's level (newcomer vs min-maxer), and suggests at most two fixes taken from a fixed list of fix types, including "an alternative recipe exists in machine X with mod Y". No server explains a player's own factory to them today. Modded players spend hours on this with spreadsheets.

**Feasibility.** Medium-high. Arffornia machines already expose state for GUIs. Other mods' machines: read via NeoForge capabilities (energy, item, fluid handlers) and the vanilla `BlockEntity` ticking state where possible; unknown blocks are shown as "black box". The call goes from the mod to a small website endpoint that holds the API key and a per-player daily quota.

**Risks.**
- Cost: one call per inspection, a few thousand tokens. Quota: for example 5 per day per player, more for supporters is **not** allowed if it gives an advantage; keep it equal for all.
- Wrong advice: the model only ranks measured facts and picks from fixed fix types; the measured numbers are shown next to the text.
- Server load: bounded radius, sampling at a low rate, one inspection per player at a time.
- No minors risk: no free text input.

**Cheap prototype (2-3 days).** Use an existing GameTest structure or `make scene` output to dump one stage 1 line (Smelter, Alloy Furnace, Assembler) as JSON with fake rates. Feed 10 variants with planted bottlenecks to Claude with a fixed prompt. Score: did it name the planted bottleneck first, in 10 of 10?

---

### 3. Rival Consortium: a simulated AI company racing the server

**Player fantasy.** "The server is small, but we are not alone: the *Helion Consortium*, a rival company, is also climbing the stages. Every morning their dispatch lands on the board: they hit stage 2 yesterday, they are short on osmium, they offer a contract. We beat them to the first stage 3 launch and got a server title."

**How AI enables it.** The synthesis warns that crowd mechanics (votes, directives, contract boards) are thin under 20 players. Project Sid shows that LLM agent societies make compelling stories but cost a lot to run for real. Here the rival is **simulated**, not embodied: its progress follows the generator's cost model at a pace set from real players' median (so it is beatable by an active team). Once a day, an LLM writes the rival's dispatch, picks a "need" from the graph (for contracts), and keeps a persistent character bible (CEO, engineers, mishaps) in a JSON state file, following the research advice to keep world state in validated data. Contracts are paid in normal rewards, never in milestone completion (owner rule).

**Feasibility.** High. A daily batch job on the website side, a new board panel, and contracts as normal Arffornia delivery targets that cannot complete milestones. No bots in the world, no game slot needed.

**Risks.**
- Feels fake if the pace is wrong: tune from telemetry, show it clearly as a fictional company.
- Text moderation: the model writes, no player input. Family-friendly prompt plus a reviewer pass in CI for the first weeks.
- Owner rule check: contract deliveries must be a separate target type, as already noted for A01.
- Cost: one call per day.

**Cheap prototype (1 day).** Generate 14 days of dispatches from a simulated progress curve and the stage 1-3 graph. Have a persona evaluator (team player, newcomer) read them and say whether they would want to beat the rival.

---

### 4. Black-box accident reports

**Player fantasy.** "Our accelerator beam was misaligned and broke a wall. Next morning a report from the *Bureau of Industrial Incidents* appears in our team mailbox: timeline, root cause (*detector 7 was placed one block off after the chunk reload*), three contributing factors, and a dry joke. We pinned it on the base wall."

**How AI enables it.** The mod already knows the events that matter: misaligned beam breaks (spec 022 decision), machine overheat or explosions from other mods via events, Elevator launch failures, a player falling into a Create saw. A black-box recorder keeps the last N seconds of structured events near the incident. A batch job turns it into a written book in the style of an aviation investigation report, in the player's language. Nobody does post-mortems as content. It is very on-brand for a DevOps owner, and it teaches the mechanics through failure.

**Feasibility.** Very high. Event hooks, a JSON log, one call per incident (deduplicated, capped per team per day), the result delivered as a vanilla written book or a website page.

**Risks.** Low. No player text input. Keep it kind: never mock a named player, blame "the system" (blameless format). Label as written by AI.

**Cheap prototype (half a day).** Write three fake event logs (beam misalignment, Elevator launched empty, Create saw accident). Generate the reports. Ask a persona evaluator if they would read it to the end.

---

### 5. Graph Pathfinder: say what you want, see the path

**Player fantasy.** "I type *jetpack* or *je veux voler* in the graph's Ctrl+K box, and the graph lights up the path: the three milestones I still need, the machines and the alternative route through Botania I could take instead."

**How AI enables it.** This is the safe version of E08 "AI guide NPC", parked for minors and prompt injection. The model **never answers in prose**. It only maps free intent ("fly", "infinite water", "store lots of stuff") to item and milestone IDs from the snapshot (embedding search plus a tiny classification call). The path is computed by the existing graph code. Output is a highlighted subgraph, not text, so there is nothing to abuse.

**Feasibility.** Very high. Ctrl+K already exists in the viewer (decision 2026-11-21). Embeddings of item and milestone names in EN and FR can be precomputed at snapshot time and searched in the browser; a call is only needed for vague intents.

**Risks.** Wrong mapping: show the top 3 targets and let the player pick. Cost: near zero with precomputed embeddings.

**Cheap prototype (1 day).** Embed the stage 1-3 snapshot names, run 40 newcomer-style queries in FR and EN, measure top-3 hit rate.

---

### 6. Lost Expedition caches

**Player fantasy.** "Deep in a ravine I found the wreck of an earlier Arffornia expedition: a collapsed drill rig, a logbook, half a schematic. The logbook explains why they failed and the schematic is the first page of an alternative recipe for Mekanism plates using Create crushing. I went back with my team to find the other two pages."

**How AI enables it.** Offline generation at scale with our existing zone pipeline (mc-zone-build skill, `tools/build`): an LLM writes a set of expedition stories that lead to alternative recipes from idea 1's pool, plans each site with a fixed palette (realistic rigs, no glow, no magic look), and writes the logbooks in EN and FR. The build tools and a reviewer turn them into structure NBT that worldgen places in the exploration layer. No server ships authored-looking lore at this density because it costs too much by hand.

**Feasibility.** Medium. Structure placement through datapack worldgen is standard on NeoForge. The builds need a visual review loop (screenshots), which counts against the single game slot.

**Risks.** Quality: AI builds can look generic; cap at 8-12 sites and hold them to the art rules. Worldgen conflicts with other mods' structures. Spoilers: fine.

**Cheap prototype (2 days).** One site: generate story, logbook and a build plan, build it with the zone tools in a test world, evaluator scores from screenshots only.

---

### 7. Team Chronicle and landmark canon

**Player fantasy.** "Our team page on the website has a *Chronicle*: the night we launched the first Elevator, the week the whole base flooded, the name the server gave our mega-factory. Visitors read it like a history book, with a pixel-art illustration per chapter."

**How AI enables it.** Different from the server-wide weekly briefing of chapter I: this is per team and persistent. Inputs are facts only (milestone dates, achievements, incidents from idea 4, deliveries, builds). Weekly, an LLM writes or extends one chapter. Optional illustration from the local image lab in batch (Qwen-Image), only when Brian's PC is on, reviewed against the art rules. Team members can veto a chapter.

**Feasibility.** High on text, medium on images (GPU availability, style consistency).

**Risks.** Players may dislike being narrated: opt-in per team. Factual errors: facts come from data, the model only writes prose around them. Anti-AI sentiment: label it.

**Cheap prototype (1 day).** Fake a team's 3-week event log, generate 3 chapters, ask the team-player persona evaluator.

---

### 8. Dispatcher: plain-language logistics compiled to a safe DSL

**Player fantasy.** "I don't know AE2 or ComputerCraft. In the Dispatcher control desk I type: *keep 64 steel plates in the Assembler, send the rest to the chest, and stop the kiln at night*. It shows me the rule as clear blocks, I press Confirm, and it just runs."

**How AI enables it.** The model translates natural language once into a tiny, bounded rule language (when / if / move N items from port to port / limit / redstone). The player sees the compiled rules in plain blocks and confirms. At run time a deterministic interpreter executes them on item and fluid capabilities, at the same throughput as an ordinary pipe. No model runs per tick. This is "programming for people who cannot program", which no server offers.

**Feasibility.** Low-medium. The interpreter, capability access, chunk-load behaviour and GUI are real work, and it must not outclass the pack's logistics mods (keep it slow, local and gated mid-stage, as an Arffornia machine).

**Risks.** Player text goes to a model: use input moderation, never show model text to other players. Prompt injection is harmless because the output must parse against a strict schema. Balance with AE2, RS and Create logistics.

**Cheap prototype (2 days, no game).** Define the DSL schema, collect 50 newcomer-style requests in FR and EN, measure correct compile rate.

---

### 9. Live FR/EN chat bridge

**Player fantasy.** "I write in French, my English teammate reads English, and both of us see the original on hover."

**How AI enables it.** LLM translation handles game slang and mod names far better than classic MT. The same call returns a moderation flag, which gives us a better chat filter for free.

**Feasibility.** Very high. A server-side chat hook, a per-player language from the existing language setting, a cache, and a fallback to the original text when the call fails or times out.

**Risks.** Cost scales with chat volume; cap per message length and translate only when the receivers' languages differ. Minors: messages are player-written, the model only translates; keep the moderation flag. Privacy: chat goes to a third party, write it in the privacy policy (spec 012).

**Cheap prototype (half a day).** Replay a sample of real or fake chat lines with modded slang, check translation quality and latency.

---

### 10. Mod taste radar and one-step-sideways suggestion

**Player fantasy.** "My website profile shows a radar of my playstyle: 70% tech, 20% storage, 10% farming. Under it: *you love Create; one Botania milestone would open the Mana-Pressed Plate, 25% cheaper for your gear line*."

**How AI enables it.** The radar is plain counting from milestones and mod-tags.json. The AI part picks one adjacent mod and writes one sentence tying it to a concrete reward from the alternative pool, so the encouragement to use more mods is personal and rewarded, never forced.

**Feasibility.** Very high. Website profile plus a nightly batch.

**Risks.** Low. Never suggest more than one thing, never as a notification.

**Cheap prototype (half a day).** Three fake player profiles, generate suggestions, persona check.

---

### 11. Stuck-team Director

**Player fantasy.** "We had been stuck on the same milestone for two evenings. A side contract appeared: *the Bureau needs 40 brass casings, and here is an alternative route using the farm you already have*. We got unstuck without a guide."

**How AI enables it.** Like the Left 4 Dead director, but for progression. Deterministic stall detection (time on a milestone, repeated failed attempts, missing inputs). The LLM matches the stall to the team's mods and picks one validated alternative route or side contract from the pool, and writes the offer.

**Feasibility.** Medium. Needs progression telemetry (spec 019 stats) and the alternative pool of idea 1.

**Risks.** Feeling patronised: rare, dismissible, never for the veteran persona if they opt out. Never skips a milestone.

**Cheap prototype (1 day).** Simulate stalls from the persona playthroughs (spec 017) and check the offers make sense.

---

### 12. Team insignia forge

**Player fantasy.** "We described our company's logo: *a fox holding a wrench, copper and dark green*. We got four pixel-art proposals, picked one, and now it is stamped on the side plates of every Arffornia machine we own."

**How AI enables it.** Image generation (local lab in batch, or a hosted model) constrained to a 16x16 or 32x32 decal grid and the server palette. A vision check rejects anything off-rules. Machines already belong to a team (decision 2026-12-09), so a team decal is natural.

**Feasibility.** Medium. Decal rendering on machine models is new client work; generation depends on the GPU being up or an API.

**Risks.** Moderation is the main one: player prompts can be offensive, and images can hide symbols. Use a word filter on prompts, a vision moderation pass, and a human approval queue for public display. Mojang guidelines on player-made cosmetics: check before any paid link (keep it free).

**Cheap prototype (1 day).** 20 prompts through the image lab with a fixed style prompt, measure usable rate at 16x16.

---

### 13. Build Critic: rubric feedback before a human vote

**Player fantasy.** "I entered the *most realistic factory* contest. Within the hour I got private feedback: *strong silhouette, but the roof is flat and the pipes have no supports*. I fixed it before the deadline. The final vote was by players."

**How AI enables it.** A vision model scores screenshots taken by a server-side camera at fixed angles against a public rubric, and gives private, constructive notes. Humans still decide winners (MC-Bench shows humans judging is accepted; the reverse has no prior art we found). This is the same method we already use internally for machines (ux-evaluator on screenshots).

**Feasibility.** Medium. Needs a headless camera to capture builds, which uses the game slot.

**Risks.** Backlash against "AI judging art": keep it feedback only, never a ranking. Cost per entry is small.

**Cheap prototype (1 day).** Use existing screenshots of our own machine rounds, score them with a rubric, compare to Brian's past verdicts.

---

### 14. Plan Table: ghost layout for a recipe chain

**Player fantasy.** "I chose the gasket chain on the Plan Table, gave it the space I have, and it projected a ghost layout on the ground, like the multiblock hologram. I moved two machines and built it."

**How AI enables it.** Text-to-build research (APT, Mindcraft) shows LLMs can plan layouts. Here the model plans a ratio-correct layout for a chosen chain; a deterministic check validates ratios and ports; the existing wrench hologram shows it.

**Feasibility.** Low-medium: spatial planning is the weak spot of current models, and ports of other mods' machines vary.

**Risks.** It may remove the fun of designing for the builder and min-maxer personas. Offer only ratios and a rough block, never a full build.

**Cheap prototype (2 days).** Ask the model for layouts of 5 stage 1 chains in a grid, validate ratios with a script.

---

### 15. Patent Office with novelty check

**Player fantasy.** "I designed a compact Create-powered smelting array. I filed it at the Patent Office; it measured 40 ingots per minute in a sandbox, confirmed nobody had filed something similar, and now other teams can license my hologram. I earn Arffs each time."

**How AI enables it.** Embedding similarity over filed schematics (block layout plus machine set) gives a novelty check; an LLM writes the patent text. Throughput is measured by a deterministic sandbox run.

**Feasibility.** Low-medium: needs schematic capture, a sandbox simulation (game slot or a headless server), and an economy that is not decided yet (barter vs currency, docs#136).

**Risks.** Economy abuse, copy-paste culture replacing play, disputes. Park until the economy exists.

**Cheap prototype.** None worth doing before the economy decision.

---

## 3. Cross-cutting risks and rules

| Risk | Rule |
|---|---|
| Minors and free chat | No free conversation with a model. Player text only where the output is a schema (8) or a translation (9), with moderation |
| Cost | Every runtime feature has a per-player daily quota equal for everyone and a global monthly cap; the call goes through one website gateway holding the key. Measure tokens per call in each prototype before any estimate. Prices not checked in this burst |
| Hostile audience to AI | Label AI-written text and images. Keep humans as named creators (discoverers, builders, voters). Offer opt-out for narrative features |
| Hallucination | Facts come from data, the model only explains or chooses from fixed lists, and a validator stands between model output and the game |
| Machine down | Workstation GPU is batch-only. Every runtime call has a timeout and a deterministic fallback text |
| Law | EU AI Act transparency duties for AI-generated content and chat with AI (Article 50) apply from August 2026: **to verify** with spec 012. Privacy policy must name the AI processor |
| Owner rules | Rewards never OP, never forced; alternatives never complete milestones; no glow or magic look in generated builds or decals |

## 4. Suggested next steps for the orchestrator

1. Put one line on the status page "à décider": try idea 1 (Discovery Bench) as a docs-only prototype? It needs no game slot and directly serves the alternative-recipe vision.
2. If yes, an agent writes the 50-candidate pool for Create + AE2 + one magic + one farming mod and runs it through the generator checks. Report accept rate and evaluator scores.
3. In parallel and cheap: idea 4 (accident reports) prototype on fake logs, as the first test of whether AI-written text pleases the personas.
4. Do not start runtime-AI work (2, 5, 8, 9) before the gateway, quota and privacy-policy questions have one owner decision.

## Sources

- [Tom's Guide: Project Sid, 1,000 AI agents in Minecraft](https://www.tomsguide.com/ai/a-company-gave-1000-ai-agents-access-to-minecraft-and-they-built-a-society)
- [arXiv 2411.00114, Project Sid](https://arxiv.org/abs/2411.00114?context=cs)
- [MIT Technology Review: Minecraft town of AI characters](https://technologyreview.com/2024/11/27/1107377/a-minecraft-town-of-ai-characters-made-friends-invented-jobs-and-spread-religion)
- [arXiv 2504.17950, Mindcraft and MineCollab](https://arxiv.org/html/2504.17950v1)
- [Mindcraft README](https://raw.githubusercontent.com/mindcraft-bots/mindcraft/develop/README.md)
- [arXiv 2411.17255, APT text-to-build](https://arxiv.org/abs/2411.17255v1)
- [arXiv 2601.05215, MineNPC-Task](https://arxiv.org/html/2601.05215v2)
- [Modrinth AI-NPC](https://modrinth.com/mod/ai-npc), [CraftAgent](https://modrinth.com/mod/craftagent), [GPTbuddy](https://www.curseforge.com/minecraft/mc-mods/gptbuddy), [The Entity](https://www.curseforge.com/minecraft/mc-mods/the-entity-an-ai-based-presence-in-your-game)
- [Wynncopilot (third-party)](https://modrinth.com/mod/wynncopilot)
- [TechRadar: Minecraft developer rejects generative AI](https://www.techradar.com/gaming/gaming-industry/minecraft-developer-rejects-generative-ai-its-important-that-it-makes-us-feel-happy-to-create-as-humans)
- [player.games: AI mod tool backlash](https://www.player.games/blog/ai-mod-tool-minecraft-backlash)
- [Kotaku: VRChat protests AI slop](https://kotaku.com/vr-chat-community-protests-an-influx-of-ai-slop-onto-platform-hurting-discoverability-2000742109)
- [PC Gamer: Where Winds Meet AI chatbot NPCs abuse](https://www.pcgamer.com/games/rpg/wuxia-mmo-where-winds-meet-is-full-of-ai-chatbot-npcs-and-people-are-doing-all-the-standard-obscene-stuff-to-them-i-made-him-think-that-my-character-was-pregnant-with-his-child)
- [PCGamesN: Where Winds Meet reception](https://www.pcgamesn.com/where-winds-meet/reception-ai-chatbots)
- [Wccftech: Where Winds Meet AI NPCs best feature](https://wccftech.com/where-winds-meet-ai-chatbot-npcs-are-unironically-the-games-best-feature/)
- [PC Gamer: guardrails for AI chatbot NPCs](https://www.pcgamer.com/software/ai/judging-by-the-gpt-4o-situation-game-developers-will-have-a-big-problem-if-they-get-serious-about-ai-chatbot-npcs)
- [alphaXiv 2607.00527, AI Native Games survey](https://www.alphaxiv.org/abs/2607.00527v2)
- [Inworld: improvisational game design (Suck Up!)](https://inworld.ai/blog/how-ai-is-fueling-improvisational-game-design)
- [arXiv 2606.16014, structured world state for LLM GMs](https://arxiv.org/html/2606.16014)
- [arXiv 2502.19519, static vs agentic game master](https://arxiv.org/html/2502.19519v1)
- [arXiv 2601.23206, small language models for dynamic content](https://arxiv.org/html/2601.23206)
- [PC Gamer: Infinite Craft](https://pcgamer.com/this-browser-based-endless-crafting-game-starts-you-off-with-fire-and-water-but-it-quickly-escalates-to-god-the-big-bang-and-yin-yoda), [Wikipedia: Infinite Craft](https://www.wikipedia.org/wiki/Infinite_Craft)
- [arXiv 2510.16952, real-time world crafting from natural language](https://arxiv.org/html/2510.16952v1)
- [TechCrunch: MC-Bench](https://techcrunch.com/2025/03/20/a-high-schooler-built-a-website-that-lets-you-challenge-ai-models-to-a-minecraft-build-off)
- [FTB Quests MCP](https://skinmc.net/project/ftb-quests-mcp), [QuestTapestry](https://www.curseforge.com/minecraft/mc-mods/questtapestry/files/7110391), [Monarch's AutoQuest](https://www.curseforge.com/minecraft/mc-mods/autoquest)
- [OverWatch-ML](https://github.com/denfry/OverWatch-ML), [Watchcat](https://modrinth.com/plugin/watchcat), [Hypixel Watchdog petition](https://www.change.org/p/eliminate-watchdog-prediction-anticheat-on-the-hypixel-network)
