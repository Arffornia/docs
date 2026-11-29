# Research · Game onboarding for a co-op factory pack

| | |
|---|---|
| **Date** | 29 Nov 2026 |
| **Feeds** | [023 Tutorials](../specs/023-tutorials.md) |
| **Related** | [017](../specs/017-progression-model/spec.md) (stage 1 tutorial milestones) · [021](../specs/021-unified-guide.md) (GuideME guide) |
| **Status** | Research, done |

## Question

How do servers, modpacks and factory games teach new players, and what delights or annoys them?
The answer shapes the Arffornia tutorial: short, optional, not boring, for a chill co-op server.

Method: web search and page fetches on 29 Nov 2026. Every link was fetched or seen in search
results. Claims that could not be checked are listed under **Gaps** and not used.

## Findings in one paragraph

Pushed tutorials are skipped and do not improve task success much (NN/g). What works is opt-in
entry at spawn, teaching by building the real thing (Satisfactory's HUB), docs on the object the
player looks at (Ponder, AE2's guide), help that can be recalled (Factorio's tips hotkey, Hypixel's
`/guides`), short first quests (Wynncraft, 5 to 10 minutes) and one concept per step (Portal).
What annoys: forced grind with no visible purpose (Factorio's old campaign), walls of text (GTNH),
tips shown once and gone, and skips that also remove the lesson for friends (Satisfactory servers).

## 1. Minecraft servers

| Example | Mechanic | Delights | Annoys | Source |
|---|---|---|---|---|
| Wynncraft, King's Recruit | Tutorial quest in the Ragni Outskirts. You walk with two NPCs (Aledar, Tasim) to Ragni. The area is only reachable during King's Recruit and A Journey Home. | Forum posters call the reworked version "a great introduction now". A rework added an item-identification tutorial. Players say it takes about 5-10 minutes. | Older threads: "does not explain enough about wynncraft", wants combat and professions earlier. A returning player: it teaches mechanics but "doesn't give an impression of how Wynncraft plays". Dislikes the web-map pointer and a crate ad in Ragni. | [Ragni Outskirts](https://wynncraft.wiki.gg/wiki/Ragni_Outskirts), [King's Recruit (1.17)](https://wynncraft.wiki.gg/wiki/King%27s_Recruit_(1.17)), [forum thread](https://forums.wynncraft.com/posts/3714938/) |
| Wynncraft skip | One undated forum reply says you cannot skip the tutorial until you have a higher-level character. `/toggle autojoin` only skips class selection. | Returning players are not forced through class select. | Skip rule is unclear and unofficial. | [forum post](https://forums.wynncraft.com/goto/post?id=3114029), [PC Gamer overview](https://pcgamer.com/welcome-to-wynncraft-a-full-fat-minecraft-mmo-mod) |
| Hypixel main lobby | Per the fan wiki, a server-wide tutorial sits next to spawn and starts by right-clicking an icon. Opt-in, not forced. | Opt-in entry point at the spawn. | I could not fetch the page body, only the search snippet. No player reaction found. | [Hypixel wiki, Main Lobby](https://hypixel.fandom.com/wiki/Main_Lobby) |
| Hypixel SkyBlock guides | NPC "Biblio" and any NPC with a GUIDE tag above the head. `/guides` replays every guide you have learned. | Guides are discovered in the world, then replayable on demand. | No official linear tutorial. Newcomers rely on community guides. | [Biblio](https://hypixelskyblock.minecraft.wiki/w/Biblio), [community guide index](https://hypixelskyblock.minecraft.wiki/w/User:Weslon/sandbox/Tutorials/Hypixel_SkyBlock:From_Beginner_to_Master) |
| Mineplex lobbies | Pre-game waiting lobby with kit selection, team selection, map voting, stats NPC. Studio goal: queue straight from the hub. | Short path from hub to game. | Not an onboarding tutorial. Nothing found on player reactions. | [Lobby module docs](https://docs.mineplex.com/docs/sdk/features/lobby), [FAQ](https://docs.mineplex.com/docs/auxiliary/faq) |
| First-join cinematic tools | Prologue (NeoForge 1.21.1, client side) plays a cutscene on first world load. Config per world, modpack or player. Has an optional skip for repeat players. | Fits a pack-controlled first join. | Skip behaviour for normal players is not documented on the page. | [Prologue](https://www.curseforge.com/minecraft/mc-mods/prologue), [The History Scene](https://www.curseforge.com/minecraft/mc-mods/the-history-scene) |
| Instanced tutorial worlds | Plugins exist: Sandboxed (world per player on join, deleted on leave or restart), PlayerWorldManager (private worlds, Void terrain, auto-unload when empty), EpicBoundaries (copy a world to a temporary instance, removed when empty). | Isolation, no griefing, no queue. | No server documented its own instancing. All are Bukkit/Sponge plugins, not NeoForge. Per-player copies cost memory and disk. | [Sandboxed](https://modrinth.com/plugin/sandboxed), [PlayerWorldManager](https://hangar.papermc.io/Prorickey/PlayerWorldManager), [EpicBoundaries](https://forums.spongepowered.org/t/epicboundaries-create-temporary-instances-of-worlds/28215) |

## 2. Modpacks and in-game docs

| Example | Mechanic | Delights | Annoys | Source |
|---|---|---|---|---|
| FTB Quests | Chapters hold quests. Quests hold tasks and rewards. Visibility: always visible, hidden until dependencies met, or secret. Dependency lines give linear or free paths. Chapters can be grouped. | Rewards and hidden-until-ready quests pace reveal. | A modpack author thread asks how to write a beginner path without patronising experts and suggests an easy and a hard route. Quest book UI addons exist to jump to completable quests. | [fan wiki summary](https://www.9minecraft.net/ftb-quests-mod/wiki/), [UI overhaul addon](https://www.curseforge.com/minecraft/mc-mods/ftb-quests-ui-overhaul), [forum thread](https://forum.feed-the-beast.com/threads/1-7-10-the-ferret-business-wip-bq-hqm-500-quests-v-0-2-6.64930/post-1718947) |
| GregTech New Horizons | Quest book is the spine. Tiers from Stone Age to MAX. | Pack tells you what to do next in the book. Best on servers. | Wiki: book is "word heavy and content dense". "There's really nothing easy anymore". Estimates of about 1,600 h for a team. Skipped quests can lose rewards. Quest-linked items may need crafting twice if the quest is not yet registered. | [GTNH Beginner Tips](https://wiki.gtnewhorizons.com/wiki/Beginner_Tips) |
| Create Ponder | Hold the forward key on an item in any UI to open an animated 3D scene. Scene = schematic + storyboard of timed instructions (`showSection`, `idle`, `rotateCameraY`, `showText`). One item can have several scenes. Core registration is Java (`PonderRegistry.addStoryBoard`). | Docs sit on the item the player is already looking at. | Scenes are baked into the jar. Authoring needs Java or an addon such as Ponder for KubeJS. | [Create wiki, Ponder UI](https://github.com/Creators-of-Create/Create/wiki/Internal---Ponder-UI), [Ponder for KubeJS](https://kubejs.com/wiki/addons/ponder-for-kubejs), [Ponder mod](https://www.curseforge.com/minecraft/mc-mods/ponder) |
| AE2 guide on GuideME | In-game guide in Markdown with 3D scenes built from structure files. Hold W over an item, or `/ae2 guide`. Same content published on the web. Web scenes: drag to rotate. | Docs as data, versioned with the mod, searchable since 15.4.0. | Needs the library mod, game crashes at startup without it (per one source). | [AE2 guides](https://appliedenergistics.org/guides), [web guide](https://guide.appliedenergistics.org/1.21), [GuideME](https://www.curseforge.com/minecraft/mc-mods/guideme) |

## 3. Factory games

| Example | Mechanic | Delights | Annoys | Source |
|---|---|---|---|---|
| Satisfactory Onboarding (Tier 0) | Ordered Tier 0 milestones build the HUB step by step. New-game checkbox skips onboarding: HUB fully built, Tier 1 unlocked, starter items given. | Skippable for veterans. The HUB doubles as base and progression board. | Players report dedicated servers skip it, so friends never see it. A hosting guide suggests playing Tier 0 solo and uploading the save. 1.0 notes list a multiplayer soft lock when leaving during Objective 4. | [Onboarding](https://satisfactory.wiki.gg/wiki/Onboarding), [Steam thread](https://steamcommunity.com/app/526870/discussions/0/601891467285255926), [Patch 1.0](https://satisfactory.wiki.gg/wiki/Patch_1.0) |
| Factorio tutorial campaign | Five fixed levels: Crash, Mining outpost, Power plant, Science and automation, Abandoned rail base. Optional, freeplay does not need it. | Optional, structured, ends with a report. | FFF 241 tester notes: "about 30-45 minutes to get to automation", "Player actions are so heavily constrained that the player learns just how to solve the tutorial", grindy tasks with "no clear purpose", "information is scattered". Devs wanted "Teaching by experimentation instead of jumping through arbitrary tasks". | [Wiki: Campaign](https://wiki.factorio.com/Campaign), [FFF 241](https://factorio.com/blog/post/fff-241) |
| Factorio tips and tricks | In-game tips window. FFF 208: old version showed only at new game start and could not be reopened. Fix: hotkey to recall it, back button, works in multiplayer. | Recallable on demand. | Old window "rarely read" per devs' own admission in 2017. | [FFF 208](https://factorio.com/blog/post/fff-208) |
| Shapez 2 | Structured tutorial, reworked for 1.0. | Press coverage says it is the first factory game a reviewer got "past a tutorial". Reviewers call the 1.0 rework important. | Early access reviews: slow start, about five hours through the tutorial level, unclear points. One Steam poster: "Starting for me was confusing". Details of the 1.0 changes are not documented in sources I read. | [GamingOnLinux](https://www.gamingonlinux.com/2026/05/shapez-2-is-a-thoroughly-chilled-time-building-up-a-shape-cutting-factory/), [FinalBoss](https://finalboss.io/shapez-2-hits-version-1-0-new-manufacture-mode-mods-and-a-tutorial), [Steam thread](https://steamcommunity.com/app/2162800/discussions/0/4629232489537241933) |
| Dyson Sphere Program | Pop-up hints that appear after research, not a guided level. | PC Gamer calls it "decent" and easing. | A preview calls pop-ups reactive, some machines poorly explained, text size not adjustable. Players go to outside guides. Skippability not verified. | [PC Gamer](https://pcgamer.com/if-you-love-factorios-automation-play-dyson-sphere-program-next), [GamesRadar guide](https://www.gamesradar.com/uk/dyson-sphere-program-tips-guide) |

## 4. UX principles

| Principle | Evidence | Source |
|---|---|---|
| Push tutorials are skipped and do not help much | NN/g: "users frequently skip them", tutorials "don't result in better task performance". Study of 70 users, 4 iOS apps: success 91% (tutorial) vs 94% (skip), not significant. Perceived ease 4.92 vs 5.49, significant (p=0.047). | [NN/g tutorials](https://www.nngroup.com/articles/onboarding-tutorials/), [NN/g mobile study](https://www.nngroup.com/articles/mobile-tutorials/) |
| Pull, contextual help | Help "triggered by some signal", easy to "dismiss (and recall)". Walkthroughs only for novel interactions. | [NN/g tutorials](https://www.nngroup.com/articles/onboarding-tutorials/) |
| Learn by doing, one concept at a time | Portal commentary: "an extended player training exercise". Early builds: playtesters "would charge down the stairs without noticing what was creating the portals". Team "still ended up introducing some concepts too quickly" and added chambers. "Overwhelmed players tend not to digest new information." "Player training doesn't always stick", so concepts return later. | [Portal commentary](https://theportalwiki.com/wiki/Portal_developer_commentary) |
| Show in the level, not in text | Level layout as a natural tutorial (GDC China 2012 workshop slides). Half-Life 2 "invisible tutorial" is discussed in secondary write-ups only. | [GDC China 2012 slides](https://www2.slideshare.net/JoelBurgess/level-design-workshop-gdc-china-2012) |
| Reveal key features early | Game Developer tips piece: standout features should be discoverable in the first five minutes. Another piece: scrutinise the first 30 minutes. Test with about ten people. | [Game Developer](https://gamedeveloper.com/business/gamedev-protips-how-to-properly-capture-your-player-s-attention), [Game Developer](https://www.gamedeveloper.com/business/the-importance-of-the-new-player-s-experience) |
| Skippable by design | Apple onboarding guidance gives Carcassonne as an example of an optional rules tutorial. Unity suggests tooltips, reminders and loading-screen tips beyond the tutorial. | [Apple](https://developer.apple.com/app-store/onboarding-for-games/), [Unity](https://unity.com/how-to/10-first-time-user-experience-tips-games) |
| Cognitive load | Hodent's GDC 2016 talk "UX of Onboarding and Player Engagement" and book cover cognitive load. I did not read the talk, so no specifics are used. | [talk summary search hit](https://acagamic.com/newsletter/2023/04/04/dont-spook-the-newbies-unveiling-5-proven-game-onboarding-techniques/) |
| Co-op onboarding | A Hamburg HAW master's thesis builds a co-op tutorial prototype and derives guidelines. I did not read it. Game Informer: a tutorial cannot fully prepare you for online play, so weave mechanics into the main flow. | [thesis](https://reposit.haw-hamburg.de/bitstream/20.500.12738/19699/3/MA_Onboarding_in_cooperative_multiplayer_games.pdf), [Game Informer](https://gameinformer.com/b/features/archive/2017/07/18/the-right-and-wrong-ways-developers-teach-us-to-play-their-games) |

## 5. Cross-cutting: delights and annoyances

| Delights | Annoys |
|---|---|
| Opt-in entry points (Hypixel icon, Factorio campaign optional) | Forced steps with arbitrary targets (Factorio level 2 grind) |
| Docs on the object (Ponder, AE2 guide) | Dense text books (GTNH) |
| Replayable guides (`/guides`, Factorio hotkey) | Tips shown once, then gone (old Factorio tips window) |
| Skip option with sane defaults (Satisfactory) | Skip that also removes the lesson for friends (Satisfactory dedicated servers) |
| Short first quest (Wynncraft 5-10 min) | Tutorial that does not show the real game (Wynncraft feedback) |
| Tutorial that is the game, HUB building (Satisfactory) | Reactive pop-ups with fixed text size (DSP) |
## Lessons

1. Make the first session playable without any tutorial step. NN/g shows skippers do as well on task success (94% vs 91%, not significant). Basis: NN/g, Satisfactory skip box.
2. Offer an opt-in guided path at spawn, not a forced one. Basis: Hypixel lobby icon, Factorio optional campaign, Wynncraft's unclear skip as the counterexample.
3. Teach by building the real thing. Basis: Satisfactory HUB, Factorio devs' goal of "teaching by experimentation". Do not constrain the player to the solution (FFF 241).
4. Cap the guided path near 10 minutes to the first visible reward. Basis: Wynncraft 5-10 min vs Factorio 30-45 min to automation.
5. One new concept per step, then reuse it later. Basis: Portal commentary ("training doesn't always stick", added chambers).
6. No arbitrary grind targets in tutorial quests. Every task must unlock something the player can see. Basis: Factorio "no clear purpose" note.
7. Put docs on the item: hold a key to open a scene, plus a command to open the guide. Basis: Ponder, AE2 guide. Reuse Ponder or GuideME instead of a bespoke system, since both are data driven.
8. Keep quest text short. One screen per quest, link to the guide for detail. Basis: GTNH "word heavy" warning.
9. Make every tip replayable by hotkey or command and register what the player has seen. Basis: Biblio `/guides`, Factorio FFF 208.
10. Never make the tutorial depend on the host. If onboarding is skipped on the server, the pack must still show the first-steps quests to every new player. Basis: Satisfactory dedicated servers skipping Tier 0.
11. Gate quests by dependencies and hide later chapters. Reveal in small groups. Basis: FTB Quests visibility modes, GTNH loss-of-rewards warning, so never make a missed quest lose rewards.
12. Support two players doing steps at once. Test leaving mid-step. Basis: Satisfactory multiplayer soft lock in 1.0 notes, Game Informer on weaving mechanics into normal play.
13. If you add an intro cinematic, keep it short and skippable per player, plays once. Basis: Prologue's skip option, NN/g on skipped push content. I could not verify any server's cinematic.
14. If you use a private tutorial world, treat it as a cost. Per-player worlds need cleanup on leave. Prefer a shared starter area with markers unless griefing is a real risk. Basis: Sandboxed and PlayerWorldManager behaviour. No server documentation found.
15. Playtest with about ten new players in pairs and watch where they stop. Basis: Game Developer tip, Portal playtests.

## Gaps (not used)

- Origin Realms: no verifiable source for a custom resource-pack onboarding or cinematic. Dropped.
- Mineplex: only lobby docs found, no onboarding. Dropped from lessons.
- Hypixel lobby tutorial: only a search snippet, page not fetchable.
- GTNH quest book "famous difficulty": only the wiki's own warnings, no Reddit thread found.
- Factorio 2.0 tutorial changes, DSP skippability, Shapez 2 1.0 changes: not verified.
- Half-Life 2 "invisible tutorial": secondary sources only. Hodent and the Hamburg thesis: not read in full.

## What this means for Arffornia

| Lesson | In spec 023 |
|---|---|
| 1, 10 · The game must be playable without the tour | The tour is optional; the field guide teaches in the real world; the stage 1 milestones of 017 are the real first steps |
| 2 · Opt-in at spawn | Welcome card once, tutorial gate at spawn, `/tutorial` |
| 3, 6 · Build the real thing, no arbitrary tasks | Each step uses a real Arffornia block and powers a part of the plot's factory |
| 4, 8 · Short, little text | About 6 minutes, one objective line, one hint line |
| 7 · Docs on the item | Ponder scenes for Arffornia blocks, GuideME pages |
| 9 · Recallable | `/tutorial`, replay, `/tutorial hint` |
| 12 · Co-op and leaving mid-step | Party plots, checkpoints, restore on disconnect, tested |
| 13 · Short skippable cinematic | 15 s arrival, any key skips, once |
| 14 · Private worlds cost | Bounded plots in one dimension, loaded only while used, capped |
| 15 · Watch new players | Playtest plan and the drop-off funnel |
