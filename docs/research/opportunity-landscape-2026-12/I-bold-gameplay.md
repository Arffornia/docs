# Chapter I: Bold gameplay and community

Research date: 2026-12-02. Scores are 1-5. Impact, effort, risk, originality: higher is more of that thing (so high effort and high risk are bad).
Confidence tags: [HIGH] primary source read, [MED] secondary reporting, [LOW] inferred or from my background knowledge, not verified in this session.

Tooling note: WebFetch could not resolve several domains this session (minecraft.net, medium.com, invenglobal.com, freshfields.com, web.archive.org was blocked). Most claims below come from WebSearch result summaries, not from reading full pages. Anything I could not corroborate is flagged "UNVERIFIED".

---

## 1. What the reference systems actually do (facts found)

| System | Mechanic found | Confidence | Translation lesson |
|---|---|---|---|
| Helldivers 2 Major Orders | Arrowhead creates them by hand to steer the Galactic War narrative. Every mission on a target planet counts for everyone. Miss the deadline and the order fails, no rewards, the story moves on. Players self-organised a "Freedom Alliance" to run their own orders. A GamesRadar critique notes 100 percent participation would make every order always win. | [MED] fan wiki and press, no Arrowhead doc | Hand-authored weekly goal plus real failure consequence. Needs a target tuned to active population, otherwise always-win or never-win. |
| Hypixel SkyBlock mayors | Players vote in an Election Room. The winner holds office for one SkyBlock year and its perks apply to all players. Pool of candidates is shuffled each cycle, last winner excluded, special candidates appear occasionally. Patch 0.20.3 "Better Mayors" capped a mayor at 4 perks. Details such as term length differ between sources. | [MED] official wiki and patch thread via search | Rotating global modifiers chosen by players are cheap to build and create dialogue. Exact numbers need checking before copying. |
| FFXIV Ishgardian Restoration | Server-wide crafting and gathering effort that rebuilt the Firmament. Lodestone has a per-server Builders' Progress Report. Items were traded through the Market Board. It later led to the Empyreum housing district. One critic was disappointed it rebuilt only the Firmament, not the city. | [HIGH] Lodestone page exists, [MED] rest | Public per-server progress page plus a visible permanent reward is a proven pattern. Crafters get a role in the war effort. |
| Warframe Epoch Operation: Taubound | Community event started 2026-10-15, global objective with an in-game progress tracker, rewards tied to the community total, plus a single-player prologue quest. End date reported as Nov 17 or 18 depending on source. | [MED] Xbox news and Inven | Global bar plus individual story hook. Very close to a Space Elevator delivery bar. |
| Foxhole | Wars last weeks. Victory points decide the winner, then the map resets. War 87 was one day short of the record, then a 71-day war ("Charlie 9") occurred and devs stepped in to cut the cycle. Logistics players ("L.O.G.I.", about 1,800 members) went on strike in 2025-26 over stockpile pull times and lack of closed-loop logistics. | [MED] NME, PC Gamer, GamesRadar | Logistics is both the heart and the burnout point. Cycles need a hard end. The role that carries the supply chain needs good tooling and recognition. |
| EVE Online | CCP calls it a sandbox where players are the content. PC Gamer reported 50 percent of wars are started by 5 groups and only 4 percent of defenders scored a kill. CCP data reportedly showed targeted corps lose activity and do not recover. Player-elected Council of Stellar Management. | [MED] sources are 2010-2019 [STALE] | Conflict drives retention but unchecked predation kills small groups. Do not ship open PvP wars to a small server. "Monuments" claim: not found, UNVERIFIED. |
| r/place | Canvas with no owner, anyone can overwrite. Coordination happened on Discord and Twitch. Alliances across time zones, one participant describes nine. Academic study (arXiv 2408.13236) finds coordination costs, social loafing, and more cooperation under competition. | [HIGH] arXiv, [MED] rest | Scarce shared canvas plus rivalry creates organic alliances. Time-zone alliances map to protecting offline bases. |
| Factorio multiplayer | Co-op default shares research and containers, turrets do not hit friendly players, default scenario is launch a rocket together. No dev source found on team-role friction. | [HIGH] wiki | Shared-force co-op is the baseline players know. |
| Twitch Plays, Destiny seasons, ARGs | Nothing found in this session. | UNVERIFIED | Use only as inspiration, no factual claims made below. |

---

## 2. Ideas

Format: title, paragraph, inspiration, then Impact / Effort / Risk / Originality.

### I-1. Weekly Orbital Directive (Major Order for the Space Elevator)
Every week the server gets one authored directive on the website and in game, for example "deliver 40,000 titanium plates and 2,000 circuits to the Elevator by Sunday 20:00". All deliveries from all teams count toward a single bar. Success unlocks a server-wide buff for the following week. Failure triggers a visible negative event (rolling brownouts, higher stage costs, a story beat). The target is computed from the trailing 7-day active-player count times a per-player factor, so it stays winnable but never guaranteed. Flag: the GamesRadar piece shows the always-win problem is real, so keep a hidden failure probability around 25 to 35 percent (my number, not sourced).
Inspiration: Helldivers 2 Major Orders, Warframe Epoch Operation.
Impact 5 / Effort 2 / Risk 2 / Originality 3.

### I-2. The Tether: a server megaproject that rebuilds the sky
One enormous multi-phase construction, for example the Space Elevator cable and orbital ring, whose phases need huge contributions from everyone. Each phase completed visibly changes the shared world: a ring segment appears in the sky, night skybox changes, a new dimension or biome becomes reachable, a heliostat beam lights up. It is permanent and per-world, not per-player. Public progress page shows contributions per team.
Inspiration: FFXIV Ishgardian Restoration (visible permanent reward, public per-server progress), Satisfactory Space Elevator phases.
Impact 5 / Effort 4 / Risk 3 / Originality 3.

### I-3. Epochs: permanent world, seasonal competitive board
Keep the world and stages permanent so no one loses progress. Run 8 to 10 week "Epochs" where only the leaderboard, Epoch-limited cosmetics, and the Elevator directive chain reset. The previous epoch is archived on the website as a Hall of Fame with a final podium and a map snapshot. Foxhole resets the entire map every war, which is too harsh for a modded factory world, but its hard cycle end is the useful part.
Inspiration: Foxhole war cycles (devs intervened when a war ran 71 days), Hypixel mayor terms, Warframe limited events.
Impact 4 / Effort 2 / Risk 2 / Originality 2.

### I-4. Cooperative by default, competitive by contribution share
Team leaderboards come in two types. A global cooperative bar (everyone wins or loses) and a per-team throughput podium (items delivered, normalised by team size so a solo player is not crushed). The r/place study found cooperation rises under competition, which supports mixing both. Publish only normalised stats so large teams do not trivially win.
Inspiration: r/place research (arXiv 2408.13236), Helldivers.
Impact 4 / Effort 2 / Risk 2 / Originality 2.

### I-5. Mayor of the Week: rotating global modifier with a tradeoff
Each Sunday the server votes (website or Discord, linked accounts) between 3 candidate modifiers drawn from a pool, each with a perk and a cost: "Overclock Week: machine speed +20 percent, machines have a 1 percent chance per hour to overheat", "Quiet Week: no events, stage costs +10 percent". Last winner excluded. Optional candidate who is wildcard and random, as with Hypixel Jerry (perks randomly selected from other mayors, per search result).
Inspiration: Hypixel SkyBlock mayors.
Impact 4 / Effort 3 / Risk 2 / Originality 3.

### I-6. Stress events that attack factories, telegraphed and insurable
Announce events a few hours ahead: solar flare (power grids lose 30 percent), meteor shower (outposts hit), supply storm (a random raw resource doubles then halves). Teams can prepare with buffers, shielding, or a "Resilience" research line. The event is global so it is a shared story, and Elevator deliveries remain the way to unlock mitigation. Players who built redundant grids look smart. No source for the exact design: this is my synthesis. Risk is griefing the offline player, so apply damage only to throughput, never destroy blocks.
Inspiration: Factorio biter pressure (general knowledge, UNVERIFIED), Helldivers narrative consequences.
Impact 4 / Effort 4 / Risk 4 / Originality 3.

### I-7. Charters and a contract board for inter-team trade
At team creation, a team picks a specialty charter that grants a small production bonus in one domain (Create, Mekanism, AE2 each). Stage and Elevator costs need all three domains, so teams must trade. A website-and-in-game contract board with escrow lets a team post "I need 2,000 steel, I pay 500 Arffornia credits". Trade creates reasons to talk to strangers, which is the main small-server retention lever. EVE has a player contract system but I did not verify details, UNVERIFIED.
Inspiration: EVE player economy (UNVERIFIED details), FFXIV Market Board.
Impact 5 / Effort 4 / Risk 3 / Originality 4.

### I-8. Freight network between bases with a named logistics role
Make hauling between bases a first-class activity: a rail or drone freight line the mod provides, with cargo manifests, and a public "Haulers" leaderboard that credits transported value. Foxhole shows logistics is simultaneously the heart of the game and the first thing players strike over, so invest in tooling (stockpile queries, pull times, closed-loop containers).
Inspiration: Foxhole logistics strike (NME, PC Gamer, 2025-26).
Impact 3 / Effort 4 / Risk 3 / Originality 3.

### I-9. The Museum: monthly factory showcase
A hall in the world where the monthly winning factories are reproduced via structure templates, with a plaque and a link to a 3D web view and a design write-up by the team. Nominations come via Discord, vote by linked account, winner receives a cosmetic banner and a bonus crate key. Doubles as teaching material for the tutorial, since new players see what good looks like.
Inspiration: general showcase culture, FFXIV housing ward tours (LOW).
Impact 4 / Effort 3 / Risk 1 / Originality 2.

### I-10. Mission Control website: live everything
Site shows Elevator bar, directive countdown, per-team throughput, a 3D map (BlueMap has a NeoForge build, dedicated server only, per modrinth listing; Dynmap CE targets Fabric/Forge, no NeoForge found), and auto-generated weekly timelapse of chosen regions. Public profile pages show achievements. Streamers get a read-only JSON endpoint and an overlay. I did not find a Prometheus exporter for NeoForge in search, UNVERIFIED, so the mod would expose its own metrics.
Inspiration: FFXIV Builders' Progress Report, Helldivers community trackers.
Impact 4 / Effort 3 / Risk 1 / Originality 2.

### I-11. Spectator director mode
A permission-limited spectator mode that follows a team's active machine, with camera presets at the particle accelerator and heliostat field. Streamers can request a "feature slot": the server announces who is live and gives viewers a chat command to trigger a harmless effect (fireworks over the base). Keeps Twitch-Plays-like interaction safe: viewers can only pick from a whitelist. Twitch Plays lessons not verified.
Inspiration: r/place Twitch coordination (Vice, arXiv).
Impact 3 / Effort 4 / Risk 2 / Originality 3.

### I-12. Pixel-canvas of heliostats ("The Mirror Field")
The heliostat multiblock field doubles as a giant pixel display. Each heliostat is a pixel with 2 or 3 states. Teams buy pixel slots with Arffornia items and can paint within their zone, with a weekly lock that archives the image. Cross-team collaboration unlocks larger images. This is a direct r/place-meets-megastructure idea, visible from the website live. Risk: offensive imagery, so moderate with a pre-approved palette and a report button.
Inspiration: r/place.
Impact 3 / Effort 4 / Risk 4 / Originality 5.

### I-13. Shift handover: protect offline players via time-zone alliances
Teams can designate a "guardian team" for offline hours. While guardians are online, events that would hit the absent team are reduced and the guardian gets a small reward. Formalises the time-zone alliances seen in r/place and lowers the biggest small-server problem: asynchronous play across time zones.
Inspiration: r/place (alliances across time zones, personal account via Medium so [LOW]).
Impact 3 / Effort 3 / Risk 2 / Originality 4.

### I-14. ARG lore layer binding the website, tutorial and Discord
The tutorial narrative continues in hidden website pages and encoded Discord posts. Solving a puzzle gives a one-off cosmetic or a lore log in game. Run it as a 4 week arc at launch to attract the curious and to seed the first community conversations. No ARG sources were found, so effort and results are my estimate, UNVERIFIED.
Inspiration: ARG practice (UNVERIFIED).
Impact 3 / Effort 3 / Risk 2 / Originality 4.

### I-15. Council of Stellar Management lite
Three elected player seats per Epoch with a real remit: veto one proposed directive, propose one server-wide event, and read the monthly stats. Cheap governance, gives power-users a role. EVE's CSM moved from "glorified focus group" to a stakeholder per the reporting, so hand over a small but real decision.
Inspiration: EVE CSM (MED, older reporting).
Impact 3 / Effort 1 / Risk 3 / Originality 3.

### I-16. Risky: optional sabotage and espionage league
Opt-in rivalry between willing teams: they may raid each other's non-core outposts for a capped share of resources, in a flagged arena zone and window. EVE's data shows targeted groups lose activity permanently, so hard cap losses, require mutual opt-in, and never allow it against new players. Probably not before the server has 50 or more players.
Inspiration: EVE wars, Foxhole.
Impact 3 / Effort 4 / Risk 5 / Originality 3.

---

## 3. Retention and social design for 10 to 100 players

What I found, with honest source quality:
- No genuine small-server owner post-mortem was retrieved. A Medium post titled "the experiment has failed" by ProgrammerDan appeared in search but I could not open it (medium.com unreachable), so its content is UNVERIFIED. Re-read it directly: it is likely a Civ-style server post-mortem.
- Liquid Web survey (via TechRadar): 25 percent of admins say they lost players and friends over lag, crashes or downtime. [MED], date not confirmed.
- Kotaku and PC Gamer: Mojang's guideline change in 2020 (see J-method gaps section) shaped what servers can sell. Mineplex's decline is blamed on pay-to-win perception by a low-quality source (CyberPost) and on competition from Hypixel and The Hive by a hosting vendor (Shockbyte, commercial interest). [LOW]
- Hosting and marketing blogs (2026) say onboarding in the first minutes, visible staff, and Discord as core infrastructure drive retention. Data claims such as "300 servers" are undocumented. [LOW]
- Discord reports linked players show a median 34 percent higher D28 retention, from its Social SDK partner data for games in general. [MED], vendor data, not Minecraft.

Design consequences I would adopt (my synthesis, not sourced):
1. Never require simultaneity. Every goal should be satisfiable asynchronously, since a 20-player server rarely has more than a handful online at once.
2. Scale all targets to the active population, not to nominal one.
3. Keep a named human face (staff or owner) in every onboarding step.
4. Publish uptime and lag stats. The only quantified loss driver found was downtime.
5. Prefer reasons to talk (trade, mayors, museum votes) over reasons to fight.

---

## 4. Spectator, streamer and Discord features

- Live map: BlueMap NeoForge builds exist (version 5.26 seen, dedicated server only, supports MC 26.x per modrinth listing, accessed via search). Config allows serving the web app and live data from separate locations, which suits a separate website. Dynmap CE: Fabric/Forge only in results. [MED]
- Discord account linking: DiscordSRV supports `/discord link`, role sync (bot role must sit above target roles), webhooks for achievement and death channels. Other plugins (Discord-Link on Modrinth) provide code-based linking and slash commands. Whether these work on NeoForge with ~200 mods was not checked. UNVERIFIED for NeoForge. [MED]
- Discord Social SDK guidance: account linking should be optional so unlinked players can still play. [HIGH] docs.discord.com.
- Tebex has a Discord bot for store roles. [MED]
- Ideas: weekly "Briefing" post auto-generated from stats, achievement feed, "Directive nearly complete" pings, slash command `/elevator`, a role for each stage reached.

---

## 5. Accessibility and welcoming design

Evidence found is thin. Nothing sourced on French plus English community design. What I can state from my own reasoning, flagged [LOW]:
- Ship the tutorial, website and quest text through resource-pack language files so FR and EN stay in sync and the Discord has both channels.
- Offer a "calm mode" for younger players: chat filter on by default, no PvP outside flagged zones, no purchase prompts. This also aligns with the EU direction on minors (see J file).
- Use buddy pairing: each newcomer is assigned a veteran for the first stage, with a small reward to the veteran.
- Make the first Space Elevator delivery trivially achievable in the first hour, because early success is the strongest onboarding hook (my judgment).
- Steam Deck Verified rules (readable text at 30 cm, controller text entry) are a useful checklist for the launcher and website UI. [HIGH] Steamworks docs.

---

## 6. Top picks for Arffornia

1. I-1 Weekly Orbital Directive (cheap, uses existing Elevator, very high impact).
2. I-7 Charters and contract board (forces cross-team contact).
3. I-2 The Tether megaproject (long arc, visible world change).
4. I-3 Epochs (permanent world with seasonal boards).
5. I-12 Mirror Field pixel canvas (most original, riskier).

---

## Sources (accessed 2026-12-02, mostly via WebSearch result summaries)

- https://www.gamesradar.com/helldivers-2-major-orders
- https://helldivers.wiki.gg/wiki/Major_Orders
- https://www.pcgamer.com/games/third-person-shooter/arrowheads-latest-major-order-is-exploiting-the-helldiver-2-communitys-greatest-weakness-communication
- https://gamesradar.com/games/third-person-shooter/helldivers-2-has-a-major-order-problem-but-the-solution-isnt-simple-because-having-100-percent-participation-means-the-mos-will-always-be-won-and-that-introduces-other-issues
- https://hypixelskyblock.minecraft.wiki/w/Mayor_Elections
- https://hypixel.net/threads/5692280
- https://na.finalfantasyxiv.com/lodestone/ishgardian_restoration/builders_progress_report
- https://massivelyop.com/2019/11/18/wisdom-of-nym-final-fantasy-xivs-ishgard-restoration-after-the-first-phase/
- https://news.xbox.com/en-us/2026/10/13/warframe-sets-course-epoch-operation-taubound/
- https://www.invenglobal.com/articles/27254/warframe-launches-epoch-operation-taubound-community-event
- https://www.nme.com/features/how-a-logistics-strike-in-foxhole-created-a-war-like-no-other-3163884
- https://www.gamesradar.com/games/mmo/a-battle-in-this-ww2-mmo-went-on-for-over-2-months-and-killed-9-million-players-so-devs-stepped-in-to-end-it-early-only-for-one-last-hurrah-to-win-it-anyway
- https://www.pcgamer.com/50-percent-of-all-wars-in-eve-online-are-caused-by-just-5-groups-and-its-a-huge-problem
- https://gamerant.com/eve-online-ccp-games-developer-communities-war-interview/
- https://arxiv.org/html/2408.13236v2
- https://www.vice.com/en/article/twitch-influencers-ruined-rplace-for-everyone/
- https://wiki.factorio.com/Multiplayer
- https://github.com/BlueMap-Minecraft/BlueMap
- https://modrinth.com/mod/bluemap/version/5.8-neoforge
- https://www.curseforge.com/minecraft/mc-mods/dynmap-ce-mod
- https://modrinth.com/plugin/discord-link
- https://docs.discord.com/developers/platform/account-linking
- https://docs.discord.com/developers/game-development/how-to-create-a-community-for-your-game
- https://www.techradar.com/pro/25-percent-of-minecraft-admins-have-lost-friends-over-server-decisions-according-to-study
- https://medium.com/@ProgrammerDan/the-experiment-has-failed-dbe435a6053c (listed in search, NOT opened)
- https://blog.shockbyte.com/mineplex-has-officially-shut-down/
- https://dev.to/a_richards_8e5195d4bab61e/title-how-to-grow-a-small-minecraft-server-in-2026-real-data-from-300-servers-1e98 (not opened, claims undocumented)
- https://partner.steamgames.com/doc/steamdeck/compat
