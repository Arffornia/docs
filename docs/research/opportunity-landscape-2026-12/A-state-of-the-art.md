# Chapter A: State of the art of Minecraft servers and modpacks

Research date: 2026-12-02. Confidence tags: [HIGH] primary source, [MED] secondary, [LOW] inferred or unverified. Items older than 12 months are marked [STALE - date].

## 0. Method limits (read first)

- Reddit (r/feedthebeast, r/admincraft) returned HTTP 403 to direct fetches and no Reddit URLs surfaced through search. All community sentiment below comes from reviews, forums, vendor blogs and operator posts, not Reddit. Treat "what players complain about" as [MED] to [LOW]. A manual Reddit pass is still worth doing before finalising the roadmap.
- The Hypixel SkyBlock wiki redirected to a thread titled "End of the official Hypixel wiki July 2026" (URL seen only as a redirect target, not read). Hypixel mechanics below therefore come from search snippets of the wiki, which may be 1 to 1.5 years old.
- Not researched in depth for lack of sources: CubeCraft, SkyFactory servers, Create-centric community servers, FTB's own server network, Stardew co-op, Discord Activities. They are flagged "Not found" where relevant.

## 1. Modded packs and servers

### 1.1 All the Mods 10 (ATM10)
- Facts [HIGH, CurseForge page fetched 2026-12-02]: NeoForge 1.21.1, about 500 mods, 23.3 million downloads, main file "All the Mods 10-8.6" updated 2026-11-14, "Tons of quests and a proper endgame", server files shipped as a separate download. The page shows an Akliz affiliate banner. https://www.curseforge.com/minecraft/modpacks/all-the-mods-10
- Complaints [MED, moddex.gg user reviews, undated]: quests spread over many chapters, the same item completing several near-identical quests, rewards that only clutter the inventory, quests teaching less than the in-game guidebooks, kitchen-sink imbalance (several tech trees converging on the same endgame). Positive reviews praise the quest book as an on-ramp for newcomers to tech mods. https://moddex.gg/modpack/all-the-mods-10/reviews/760 and https://moddex.gg/modpack/all-the-mods-10/reviews/762
- Maintenance signal [MED]: changelogs show continuous quest reworks and dependency fixes, so quest upkeep is a permanent cost. https://www.curseforge.com/minecraft/modpacks/all-the-mods-10/files/6763727/changelog
- Worth stealing: quest book as onboarding. Failure: quest bloat and duplicated quests.

### 1.2 FTB packs and FTB tooling
- FTB Quests and FTB Teams are the de facto stack for team-based quest progression: a new player is prompted to create a team when opening the quest book, and teams complete quests together [MED, Apex/StickyPiston host guides]. https://apexminecrafthosting.com/setup-and-play-a-ftb-interactions-server-in-minecraft/ and https://stickypiston.co/feed-the-beast/ftb-sky-adventures-server-hosting/
- The FTB repos exist on GitHub with no top-level license file for FTB-Quests and FTB-Teams (API reported license: none). Check licensing before depending on or forking. https://github.com/FTBTeam/FTB-Quests (README only points to FTB-Mods-Issues) [HIGH on the fact, LOW on implications].
- FTB server network official data: Not found. Hosts (BisectHosting, Nodecraft) sell FTB pack servers and Nodecraft says FTB-affiliated packs are mostly exclusive to the FTB launcher. https://nodecraft.com/landing/ftb
- Worth stealing: team-scoped progression, in-game team claims. Known risk: single-vendor tooling with unclear licence.

### 1.3 GregTech: New Horizons (GTNH) operator practices
- Source: Stone Legion operator post dated 2025-08-26 [STALE - 2025-08-26, MED]. They run three servers in parallel (2021 whitelisted, 2025 open hardcore, 2026 for newer or casual players), do not wipe, and say they keep servers up "until you're tired of them" even with a couple of players left. Stated goal: make all servers similar to ease updates. https://stonelegion.com/?p=416
- Official GTNH Discord listed roughly 85,902 members at the time of a search snapshot [LOW, undated]. https://discord.com/servers/gt-new-horizons-181078474394566657
- Worth stealing: parallel "lanes" by pace instead of one server for everyone, no forced wipes, grandfathering heavy progressors.
- Known failure mode (operator-stated): a few very advanced players consume a lot of resources and force whitelist lockdowns.

### 1.4 Monifactory, Star Technology, Craftoria
- Monifactory: remaster of Nomifactory CEu on GregTech CEu Modern, Forge 1.20.1, 222 mods, about 3.5M CurseForge downloads, quest-driven [LOW, snapshot from search snippet, undated]. https://www.curseforge.com/minecraft/modpacks/monifactory
- Star Technology: Forge 1.20.1, tier ladder primitive/kinetic/steam, electric, runic, draconic, star; endgame milestone Draconic Stargate (UIV); README says playable up to Maxwell (mid UIV) with post-UHV in development; MIT-licensed repo, not for beginners; separate hardmode pack. [HIGH, GitHub and CurseForge listing] https://github.com/StarT-Dev-Team/Star-Technology and https://www.curseforge.com/minecraft/modpacks/star-technology
- Craftoria: NeoForge 1.21.1, by TeamAOE, over 500 mods, about 3.2M downloads, version 1.37.0 on 2026-09-13, BisectHosting listed as hosting partner, structured quest progression. Quest count conflicts across sources: "1,500+" (header), "1000+" (feature section), "2000+" (search snippet). [HIGH for version/date, conflict flagged] https://www.curseforge.com/minecraft/modpacks/craftoria
- Craftoria review criticisms [MED, single review]: guide out of date, missing "how to use" quests, some mods not updated from 1.20 to 1.21. https://moddex.gg/modpack/craftoria/reviews/644
- Worth stealing: explicit tier ladders with named milestones (Star Technology), a hardmode sibling pack, official hosting partner for one-click servers.
- Create-centric servers (Create Above and Beyond style) and SkyFactory servers: Not found. Search returned only generic whitelist mods.

### 1.5 Modded-server licensing note (feeds Chapter B)
- Create: code MIT, but `src/main/resources/assets/` is All Rights Reserved. https://github.com/Creators-of-Create/Create (LICENSE.md) [HIGH]
- Botania: license has a "Non-Monetary Clause" forbidding charging for the distribution or restricting access to it behind a paywall, while stating that charging for in-game goods or cosmetics on a server is not distribution and falls under Mojang's rules. [HIGH] https://github.com/VazkiiMods/Botania (LICENSE.txt)
- Mekanism MIT, Applied Energistics 2 LGPL-3 with additional terms (code); AE2 art may differ, check. [MED]

## 2. Large networks: what to steal, what failed

### 2.1 Hypixel and SkyBlock
- Scale [MED, GamesRadar 2025-07-29, STALE - 2025-07-29]: 38,717,739 unique players over 13 years per its founder, first place on server lists with over 34,000 online at time of writing, still very active. https://www.gamesradar.com/games/minecraft/usd1-1-billion-worth-of-minecraft-accounts-have-played-the-hypixel-minecraft-server-in-the-past-13-years-founder-says-and-its-still-growing
- Failure signal [same article]: patch 0.23.2 shipped incomplete and a staffer admitted it would have been better to delay by a few days. Lesson: do not ship half a progression stage.
- SkyBlock Election: a yearly election with 5 candidates, winner gets all perks for the next year, runner-up becomes Minister with one perk; special mayors like Jerry rotate perks every 6 real hours; Derpy has 2 good and 2 bad perks. [LOW-MED, wiki snippets 1 to 1.5 years old, wiki now discontinued] https://wiki.hypixel.net/Mayors
- Economy risk [LOW, host blog]: every SkyBlock-style economy meets an inflation crisis without currency sinks. https://space-node.net/blog/minecraft-skyblock-game-loop-player-retention
- Stealable: community-voted server-wide modifiers (election), themed seasonal events, grindy-but-broad collections and quests.

### 2.2 Wynncraft
- Facts [MED, GamesRadar 2024-04-04, STALE - 2024-04-04]: all server-side, no client mods needed, running since 2013, funds a paid dev team plus volunteers, over 1,000 concurrent daily and 80,000 to 100,000 unique players per month at the time. Lead dev says endgame is "the weakest part"; Lootrun is a roguelike endgame with choose-your-challenge loops, and he wants to rearrange and replace endgame systems every few months. https://gamesradar.com/after-11-years-minecrafts-biggest-mmo-is-tackling-the-genres-biggest-problem-making-enough-endgame-content-when-mmo-players-always-want-more
- Guild territory wars: guilds capture territories on the map, with Season Rating; the public API exposes guild territories and seasons. [MED] https://wynncraft.wiki.gg/wiki/Guilds and https://docs.wynncraft.com/docs/modules/guild
- Ranks page lists loaned ability points, queue priority tiers and extra slots alongside cosmetics. That is gameplay-adjacent convenience. [MED, wiki, undated] https://wynncraft.wiki.gg/wiki/Rank
- Wynncraft store case study by Tebex (vendor, 403 to fetch, only a search snippet was read): store integrated in website and client. [LOW] https://tebex.io/resources/inside-wynncrafts-store-13-years-5-2-million-players-zero-payment-members
- Stealable: public API plus website leaderboards, territory/guild competition, endgame rotation.

### 2.3 MCC Island (Noxcrew)
- Closed beta opened 2022-08-20; free-to-play; hub of MCC mini-games [MED]. https://noxcrew.com/news-feed/mccisland
- Progression layers per wiki and support pages [MED, fan wiki, snapshots differ]: Crown Level (skill and style), Style Level with up to 15 Style Perks earned by collecting cosmetics, cosmetics from crates, Battle Pass, factions and quests, Daily Meter fed by Island XP, Fishing as a persistent side game, Blueprints that add variations to cosmetics, daily quests that reset at 10am UTC. https://mccisland.wiki/Cosmetics and https://support.mccisland.net/Questing-on-MCC-Island-6beccbed4bb34c3aa6ec6638be29b853 and https://support.mccisland.net/Style-Level-and-Style-Perks-22b739c7bb4f80ada595fa66f352c0a6
- Monetization [MED]: ranks Champ, Grand Champ, Grand Champ Royale and MCC+ subscription (lifetime prices $9.99, $34.99, $69.99 per one wiki; perks include remote queueing and extra Fusion Forge slots); premium Battle Pass buyable with Gems; official page says ranks cannot be bought with gems. https://mccisland.wiki/Ranks and https://support.mccisland.net/Ranks-and-how-to-get-them-d9756a08708e43708358cd1c7fe2424d
- Stealable: cosmetic collection as a progression axis, Daily Meter, single hub with many parallel loops.

### 2.4 Origin Realms, Mineplex, CubeCraft, Lifesteal, 2b2t
- Origin Realms: Java server with custom blocks, biomes, characters and dungeons, plugin-only server whose visuals rely on a custom resource pack; fans produce unofficial companion packs, and an official client mod "Origins Enhanced" exists. [LOW-MED, listing and Modrinth pages] https://minecraft-mp.com/server-s276705 and https://modrinth.com/modpack/origin-realms-expansion. A TV Tropes entry notes its Origin Isles Arcade closed December 2022 for breaching Mojang's EULA [LOW] https://tvtropes.org/pmwiki/pmwiki.php/YMMV/OriginRealms. Lesson: custom resource pack is a strong identity lever, and arcade-like monetization drew Mojang enforcement.
- Mineplex: shut down 2023-05-11, bought back and relaunched via closed betas (2024-08-09 paid, 2025-05-02 Java and Bedrock), plans a "Mineplex Studio" for community-made games; public status sources conflict (one Wikipedia version says relaunched 2026-06-12). [MED, conflict flagged] https://en.wikipedia.org/wiki/Mineplex. Lesson: nostalgia brand revivals depend on a creator platform, not just minigames.
- CubeCraft: Not found.
- Lifesteal SMP: kill a player to gain a heart, lose one on death, hearts craftable or tradeable, some servers cap at 5 to 20 hearts to help newcomers. [LOW, Minehut wiki and plugin pages] https://minehut.wiki.gg/wiki/Lifesteal. Lesson: a single legible risk/reward rule beats deep systems for virality. Poor fit for a cooperative factory server.
- 2b2t: priority queue is paid; one blog says priority can be revoked after payment and a veteran queue was removed in December 2017 after account trading [LOW, single blog]. https://blog.6b6t.org/2b2t-queue/. Relevance: a paid queue skip is a gameplay/access entitlement and sits in a grey zone of Mojang's rules (see Chapter B).

## 3. Cross-domain inspirations

| Source | Mechanic | Evidence |
|---|---|---|
| Helldivers 2 Major Orders | Developer-authored community-wide, time-limited goals; success or failure changes the war state; individuals only contribute | GamesRadar, wiki.gg [MED] https://www.gamesradar.com/helldivers-2-major-orders and https://helldivers.wiki.gg/wiki/Major_Orders |
| EVE Online monument | Real-world monument in Reykjavik with names of primary characters created before 2014-03-01, unveiled April 2014; separate player-made Molea cemetery made permanent in game by CCP | Engadget 2014, PC Gamer [MED] https://www.engadget.com/2014/05/01/is-your-name-written-on-this-giant-eve-statue-in-iceland/ and https://pcgamer.com/eve-onlines-developers-turned-its-player-made-cemetery-into-a-permanent-monument |
| EVE CSM | 10 elected player members plus 2 CCP-picked advise development | CCP [HIGH] https://community.eveonline.com/community/csm/ |
| r/place 2022 | About 3.5 days, over 10.4M users placing tiles per Statista and Adweek, 6M per Streams Charts (conflict); streamers mobilised communities | [MED] https://www.statista.com/statistics/1360668/reddit-r-places-engagement and https://streamscharts.com/news/reddit-place-2022-overview |
| Satisfactory FICSMAS | Annual 2025-12-01 to 2026-01-18 event with advent calendar, research tree, and a build-contest for scenes that also run efficiently; can be disabled in options | [MED] https://satisfactory.wiki.gg/wiki/FICSMAS and https://www.gamewatcher.com/news/satisfactory-ficsmas-2025-event-community-competition. 2026 edition: Not found |
| Destiny 2 / Warframe | Seasons create FOMO and burnout per critics; Warframe Nightwave described by users as relaxed; Halo Infinite kept old passes earnable | Opinion pieces [LOW-MED] https://techraptor.Net/gaming/opinions/destiny-2-seasons-2021-ups-downs and https://pcgamer.com/for-many-destiny-2-players-season-of-the-plunder-was-a-season-of-burnout-and-its-only-going-to-get-worse |
| Animal Crossing NH | Large changes take a real day or two, so sessions stay short and daily | Game Developer interview with director and producer [MED] https://gamedeveloper.com/design/an-inviting-mini-world-how-nintendo-made-i-animal-crossing-i- |
| Discord-linked servers | Link codes plus rewards for linking, invite and boost; no retention data | Plugin docs only [LOW] https://modrinth.com/mod/linking |
| Stardew co-op | Not researched, Not found |  |

## 4. Synthesis: what keeps players and what pushes them out

- Retention drivers with evidence: multiple parallel loops (MCC Island), cosmetic collection as progression, server-wide events and votes (Hypixel), shared deadlines with consequence (Helldivers), long-lived servers without wipes (GTNH operator), endgame refreshed periodically (Wynncraft).
- Churn drivers with evidence: quest bloat and duplicates (ATM10 reviews), out-of-date guides (Craftoria review), half-finished updates (Hypixel 0.23.2), economy inflation (SkyBlock hosts), FOMO seasons (Destiny critics), resource hogging by a few veterans (GTNH operator).
- Gap in the evidence: no numbers on retention for modded servers specifically.

## Ideas for Arffornia

Scores 1 to 5. Impact, Effort (5 = heavy), Risk (5 = risky), Originality.

1. **Server Council vote on the global stage modifier.** Each week players vote on one of three server-wide modifiers (for example faster mining in a dimension, cheaper assembly-chain research, a themed event drop table), with a runner-up minor perk like Hypixel's Minister. Votes are cast on the website, results applied by the progression mod. Inspiration: Hypixel SkyBlock mayors, EVE CSM. Impact 4, Effort 3, Risk 2, Originality 4.
2. **Major Orders for assembly chains.** Developer-authored, time-limited global goals (deliver N units of a product through the community's chains) with visible progress on the website and in game, a reward on success and a narrative twist on failure rather than punishment. Individuals only contribute. Inspiration: Helldivers 2. Impact 5, Effort 3, Risk 3 (needs content authoring cadence), Originality 4.
3. **Founders Monument.** An in-world monument and a website page with the names of closed-beta players, frozen after the beta, plus later "Founders of season N". Cheap, permanent, emotional. Inspiration: EVE Reykjavik monument. Impact 3, Effort 2, Risk 1, Originality 3.
4. **Pace lanes instead of wipes.** Run a relaxed lane and a hardcore lane of the same pack (or a rolling new world every N months) with a persistent website profile carrying badges and cosmetics across worlds. Keep old worlds online. Inspiration: GTNH operator model, Star Technology hardmode sibling. Impact 4, Effort 4, Risk 3, Originality 2.
5. **Quest hygiene rules.** One quest per concept, no duplicate completions, rewards that unlock or save time rather than clutter, every quest links to the wiki page, and an owner for the quest book per mod chapter. Cheap quality lever against the top ATM10 complaint. Inspiration: ATM10 reviews. Impact 4, Effort 2, Risk 1, Originality 2.
6. **Blueprint of the Month contest.** Monthly build or factory contest scored on looks and measured efficiency (items per minute from mod telemetry), gallery on the website, podium integration. Inspiration: Satisfactory FICSMAS contest. Impact 3, Effort 2, Risk 1, Originality 3.
7. **Low-FOMO daily loop.** Daily keys already exist, so make the daily meter a 10-minute loop that accumulates (a weekly bucket) instead of a streak that resets, and keep old rewards earnable. Inspiration: MCC Island Daily Meter, Animal Crossing pacing, Halo Infinite passes. Impact 3, Effort 2, Risk 2, Originality 2.
8. **Cosmetic collection level.** Achievements and badges on the website feed a "Style level" that unlocks in-game or website cosmetics only, never gameplay. Inspiration: MCC Island Style Level. Impact 3, Effort 3, Risk 2, Originality 3.
9. **Team throughput seasons.** Teams (FTB Teams-style) compete on weekly production metrics on a public leaderboard with a season rating, with territory-style claims as an optional later layer. Inspiration: Wynncraft guilds, FTB Teams. Impact 4, Effort 4, Risk 3, Originality 3.
10. **Public read API plus Discord bot.** Expose global stage progress, profiles and Major Order status through an open API (as Wynncraft does) and a Discord bot with slash commands and milestone announcements; account link grants a badge. Inspiration: Wynncraft API, Minecraft Discord link plugins. Impact 3, Effort 2, Risk 1, Originality 2.
11. **Endgame rotation.** Every season introduce and retire one endgame modifier ("challenge chain") so the endgame reshuffles, as Wynncraft's lead dev wants. Impact 3, Effort 4, Risk 3, Originality 3.
12. **Community canvas event.** A time-boxed shared megaproject (giant pixel-art plot or a communal landmark) with Discord coordination and streamer participation, once per season. Inspiration: r/place. Impact 3, Effort 3, Risk 2, Originality 3.
13. **Sink-first economy rule.** If any player market is added, ship currency sinks first and cap inflation sources, since SkyBlock-style economies inflate. Impact 3, Effort 3, Risk 4, Originality 1.
14. **Never ship half a stage.** Publish a roadmap and gate releases on completeness of the stage, with a staging environment for the beta. Inspiration: Hypixel 0.23.2 admission. Impact 3, Effort 1, Risk 1, Originality 1.

## Sources (accessed 2026-12-02)

- https://www.curseforge.com/minecraft/modpacks/all-the-mods-10
- https://moddex.gg/modpack/all-the-mods-10/reviews/760
- https://moddex.gg/modpack/all-the-mods-10/reviews/762
- https://www.curseforge.com/minecraft/modpacks/all-the-mods-10/files/6763727/changelog
- https://www.curseforge.com/minecraft/modpacks/craftoria
- https://moddex.gg/modpack/craftoria/reviews/644
- https://www.curseforge.com/minecraft/modpacks/monifactory
- https://github.com/StarT-Dev-Team/Star-Technology
- https://www.curseforge.com/minecraft/modpacks/star-technology
- https://stonelegion.com/?p=416
- https://discord.com/servers/gt-new-horizons-181078474394566657
- https://github.com/FTBTeam/FTB-Quests
- https://apexminecrafthosting.com/setup-and-play-a-ftb-interactions-server-in-minecraft/
- https://stickypiston.co/feed-the-beast/ftb-sky-adventures-server-hosting/
- https://nodecraft.com/landing/ftb
- https://github.com/Creators-of-Create/Create (LICENSE.md via GitHub API)
- https://github.com/VazkiiMods/Botania (LICENSE.txt via GitHub API)
- https://www.gamesradar.com/games/minecraft/usd1-1-billion-worth-of-minecraft-accounts-have-played-the-hypixel-minecraft-server-in-the-past-13-years-founder-says-and-its-still-growing
- https://wiki.hypixel.net/Mayors (redirected to hypixel.net thread on wiki end, July 2026)
- https://space-node.net/blog/minecraft-skyblock-game-loop-player-retention
- https://gamesradar.com/after-11-years-minecrafts-biggest-mmo-is-tackling-the-genres-biggest-problem-making-enough-endgame-content-when-mmo-players-always-want-more
- https://wynncraft.wiki.gg/wiki/Guilds
- https://docs.wynncraft.com/docs/modules/guild
- https://wynncraft.wiki.gg/wiki/Rank
- https://tebex.io/resources/inside-wynncrafts-store-13-years-5-2-million-players-zero-payment-members (403, snippet only)
- https://noxcrew.com/news-feed/mccisland
- https://mccisland.wiki/Cosmetics
- https://mccisland.wiki/Ranks
- https://support.mccisland.net/Questing-on-MCC-Island-6beccbed4bb34c3aa6ec6638be29b853
- https://support.mccisland.net/Style-Level-and-Style-Perks-22b739c7bb4f80ada595fa66f352c0a6
- https://support.mccisland.net/Ranks-and-how-to-get-them-d9756a08708e43708358cd1c7fe2424d
- https://minecraft-mp.com/server-s276705
- https://modrinth.com/modpack/origin-realms-expansion
- https://tvtropes.org/pmwiki/pmwiki.php/YMMV/OriginRealms
- https://en.wikipedia.org/wiki/Mineplex
- https://minehut.wiki.gg/wiki/Lifesteal
- https://blog.6b6t.org/2b2t-queue/
- https://www.gamesradar.com/helldivers-2-major-orders
- https://helldivers.wiki.gg/wiki/Major_Orders
- https://www.engadget.com/2014/05/01/is-your-name-written-on-this-giant-eve-statue-in-iceland/
- https://pcgamer.com/eve-onlines-developers-turned-its-player-made-cemetery-into-a-permanent-monument
- https://community.eveonline.com/community/csm/
- https://www.statista.com/statistics/1360668/reddit-r-places-engagement
- https://streamscharts.com/news/reddit-place-2022-overview
- https://satisfactory.wiki.gg/wiki/FICSMAS
- https://www.gamewatcher.com/news/satisfactory-ficsmas-2025-event-community-competition
- https://techraptor.Net/gaming/opinions/destiny-2-seasons-2021-ups-downs
- https://pcgamer.com/for-many-destiny-2-players-season-of-the-plunder-was-a-season-of-burnout-and-its-only-going-to-get-worse
- https://gamedeveloper.com/design/an-inviting-mini-world-how-nintendo-made-i-animal-crossing-i-
- https://modrinth.com/mod/linking
