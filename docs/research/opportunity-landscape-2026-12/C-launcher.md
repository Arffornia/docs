# Chapter C: Launchers

Research date: 2026-12-02. Confidence tags: [HIGH] primary source, [MED] secondary, [LOW] inferred or unverified.
Scores are 1-5. Impact: higher is better. Effort and risk: higher is worse. Originality: higher is rarer.

## 1. Findings

### 1.1 Minecraft launcher survey

| Launcher | What it does well | Weak points | Confidence and source |
|---|---|---|---|
| Modrinth App | Tauri (Rust) backend, Vue frontend, GPLv3. Since mid-2026 it has shared instances, a friends list, user blocking, social privacy settings, server-list sync and "Jump In" to join servers. | Shared instances capped at 50 users. Friends are tied to Modrinth accounts, so a custom pack cannot reuse them. | [HIGH] [changelog](https://modrinth.com/news/changelog), [docs](https://docs.modrinth.com/contributing/theseus/) |
| CurseForge app | Biggest one-click modpack catalogue. | Closed source and built on Overwolf, which runs extra background processes. | [MED] [champbop](https://champbop.com/minecraft/best-minecraft-mod-launcher/), [space-node](https://space-node.net/blog/prism-launcher-vs-curseforge-launcher-2026) |
| Prism Launcher | Strong instance isolation, light, favoured by power users. | Described as beta-labelled and not beginner friendly. Java is not auto-picked in some comparisons, which is disputed by other guides. | [MED] [champbop](https://champbop.com/minecraft/best-minecraft-mod-launcher/), [tech-insider](https://tech-insider.org/prism-launcher-setup-2026/) |
| ATLauncher | Pulls from CurseForge, Modrinth, FTB and Technic. Handles Java automatically. | Dated UI according to community comparisons. | [MED] same comparison pages |
| GDLauncher (Carbon) | Clean look, installs CurseForge and Modrinth packs, managed Java using Azul Zulu. | Own comparison page is promotional. | [MED] [gdlauncher.com/vs](https://gdlauncher.com/vs), [Java guide](https://gdlauncher.com/de/guides/manage-java-versions) |
| FTB App | Electron launcher for FTB and Curse packs. Moved to Electron in 1.25.0. A direct precedent for Arffornia's stack. | Not studied in depth. | [HIGH] [FTB-App repo](https://github.com/FTBTeam/FTB-App) |
| Lunar Client | Acquired Badlion Client in March 2025. One launcher now starts either client. Ships an official Hypixel Skyblock modpack inside the launcher and supports NeoForge and Quilt. | Cosmetics store, emotes and friends not verified. | [HIGH] [Lunar 2025 review](https://www.lunarclient.com/news/lunar-client-2025-year-in-review) |
| LabyMod (Laby Launcher) | Bundled mods, 3D screenshots with automatic player tagging, friends chat independent of servers, proximity voice, cosmetics library with 3D preview. | Server-specific join flow not verified. | [MED] [Flathub listing](https://flathub.org/pt/apps/net.labymod.LabyMod) |
| Feather Client | Bundles Sodium, Lithium and FerriteCore, has a mod toggle section. | Sources are mostly fan download sites. No explicit performance profile feature found. | [LOW] [skinmc](https://skinmc.net/project/featherclnt), [9minecraft](https://www.9minecraft.net/?p=359964) |
| Hypixel and Wynncraft launchers | Not found. I found no dedicated launcher from either, so the claim that they have one is unverified. | n/a | Searched "Wynncraft launcher OR Hypixel launcher". |

Main community add-ons that matter for a custom launcher:
- AutoModpack: server-driven modpack sync mod. LGPL-3.0-or-later, Fabric, Forge, NeoForge, Quilt, "1.21.x" listed, updated about 5 weeks before 2026-12-02. Files are indexed by hash. The page does not say whether changed files only are transferred. [HIGH-MED] [Modrinth](https://modrinth.com/mod/automodpack)
- Friends and join mods: NetherLink (friends UI, presence, WebRTC join), CinderLink (client-only presence and one-click join), LAN+ (Discord Rich Presence, 1.20.1 Forge only per its FAQ). Licences and maintenance not verified. [MED] [search result set](https://modrinth.com/project/lTKVfTw0), [CinderLink](https://www.curseforge.com/minecraft/mc-mods/cinderlink), [NetherLink](https://www.curseforge.com/minecraft/mc-mods/netherlink-nli)
- mclo.gs (Aternos) is a log sharing site with an API at api.mclo.gs. The page does not describe what analysis it performs. [MED] [mclo.gs](https://mclo.gs/)

### 1.2 Non-Minecraft launchers: what is pleasant and what is hated

Only the following was verified. Riot Client, Battle.net internals, Steam Deck UI, osu!lazer, FFXIV launcher and Warframe launcher were not researched in depth. Statements about them in section 2 are inference [LOW].

- Epic admitted its launcher is clunky and slow. In October 2026 it previewed a redesigned launcher that is faster, less cluttered, can show Steam-installed games and runs on Linux. [HIGH-MED] [PC Gamer](https://www.pcgamer.com/software/platforms/epic-says-i-can-change-baby-i-promise-as-it-returns-for-its-now-annual-tradition-of-admitting-its-launcher-sucks), [Engadget, 2026-10-14](https://engadget.com/2286721/epic-thinks-youll-love-its-new-vibe-coded-game-launcher/)
- Launcher fatigue: many separate clients, pushed news and store content nobody asked for. [MED] [PC Gamer on launcher bloat](https://pcgamer.com/2022-saw-launcher-bloat-turn-from-a-minor-annoyance-into-a-genuine-problem) [STALE - 2022]
- Battle.net: forum complaint about unwanted news. Anecdotal. [LOW] [Steam forum](https://steamcommunity.com/discussions/forum/0/2254559285360228870)
- Steam is the reference for a loved launcher in a 2024 roundup. Heroic and Playnite are praised only anecdotally. [MED] [Yahoo/PCWorld roundup](https://malaysia.news.yahoo.com/pc-gamings-many-launchers-reviewed-163207893.html)

Takeaway pattern: players hate slow start, forced news, extra logins and bloat. They like one-click play, a clear single state (updating, ready, playing) and honest progress.

### 1.3 Tech findings

Electron vs Tauri:
- Size claims vary by test and by blog. Tech Insider reports about 3.2 MB for Tauri hello world against about 85 MB for Electron. Better Stack reports 57 MB against 323 MB. Treat all as indicative. [LOW-MED] [Tech Insider](https://tech-insider.org/tauri-vs-electron-2026/), [Better Stack](https://betterstack.com/community/guides/scaling-nodejs/tauri-vs-electron-vs-deno-vs-electrobun/)
- Tauri updater: signature mandatory and cannot be disabled. The Tauri signature is separate from OS code signing. The page does not mention delta updates. On Windows the app exits when install starts. Static JSON endpoints must list valid signatures for every platform. Losing the private key means existing installs cannot be updated. [HIGH] [Tauri updater docs](https://v2.tauri.app/plugin/updater/)
- Electron signing: macOS autoUpdater and safeStorage depend on code signing. Unsigned apps run on Windows and macOS only after manual steps and show warnings. Windows standard certificates no longer remove warnings, and EV or cloud signing is needed. Azure Artifact Signing is called the cheapest Windows option but is limited to certain countries. No prices were given. [HIGH] [Electron docs](https://www.electronjs.org/docs/latest/tutorial/code-signing)
- electron-builder: macOS auto-update requires signing. On Windows, electron-updater works with the NSIS target, not Squirrel.Windows. [HIGH] [electron.build](https://www.electron.build/v26/docs/features/auto-update)
- Whether electron-updater refuses an unsigned Windows update or only warns: Not found. Test on a VM before beta.
- Delta updates: Deno docs state Electron and Tauri ship full builds. A blog claim of a 2 MB Tauri delta is uncorroborated. [MED] [Deno docs](https://docs.deno.com/runtime/desktop/comparison.md)
- Prices of Apple Developer Program and certificates: Not found in sources fetched. Searched Electron docs. Not needed with no signing for beta.
- Mod files and Minecraft assets should not go through the app updater anyway. Keep the launcher shell small and sync packs with a hash manifest.

JVM bundling:
- Minecraft 1.20.5 and later need Java 21. [MED] [Archlinux wiki result](https://wiki.archlinux.org/title/Minecraft)
- Prism reportedly downloads Temurin from Adoptium on demand. GDLauncher uses Azul Zulu. Modrinth downloads managed JREs on demand. These are third-party descriptions, not official docs. [LOW-MED] [tech-insider](https://tech-insider.org/prism-launcher-setup-2026/), [GDLauncher guide](https://gdlauncher.com/de/guides/manage-java-versions), [Modrinth issue](https://github.com/modrinth/code/issues/663)
- A Modrinth bug report says its default JRE broke mods that need instrumentation. Use a full JDK/JRE distribution, not a jlinked minimal runtime, if any mod uses agents. [LOW] [Modrinth theseus issue 1192](https://www.github.com/modrinth/theseus/issues/1192)
- JVM flags: Aikar flags are mostly merged into modern JVM defaults. Generational ZGC needs `-XX:+ZGenerational` on Java 21. One community report saw lower client FPS with ZGC on a laptop. Client recommendation in community guides is G1GC or Shenandoah. All benchmark sources here are community blogs. [LOW-MED] [Mukul1127 benchmarks](https://github.com/Mukul1127/Minecraft-Performance-Flags-Benchmarks), [mineguard](https://mineguard.pro/en/blog/zgc-vs-g1gc-minecraft-java-21-benchmark)
- No launcher doing automatic GPU/RAM based performance profiles was found. Searched "automatic hardware detection recommended settings". This looks like open space.

### 1.4 Presence, join and sync building blocks
- Modrinth's friends and shared instances prove players accept this model, but it is Modrinth-account based. [HIGH] changelog above.
- Discord bridge mods on NeoForge 1.21.1 exist with whitelist by Discord role and verification: DiscordBridge, NexusBridge, Simple Discord Chat Bridge. Nothing found linking Keycloak/OIDC. [MED] [DiscordBridge](https://www.curseforge.com/minecraft/mc-mods/discordbridge), [NexusBridge](https://modrinth.com/mod/nexusbridge)

## 2. Idea ratings (feature list)

Arffornia already has Microsoft login, mod sync, crash reports to Discord and a website with profiles and achievements, so most ideas are about reusing the website account.

| Feature | Impact | Effort | Risk | Originality | Note |
|---|---|---|---|---|---|
| Server status, queue, player count on home screen | 4 | 1 | 1 | 2 | Cheap through Velocity. |
| News and patch notes rendered natively, dismissible | 4 | 2 | 1 | 2 | Avoid forced popups, the main hated pattern. |
| One-click Play with a single state machine | 5 | 2 | 1 | 2 | Table stakes. |
| Friends presence and Join friend | 5 | 4 | 3 | 4 | Reuse Keycloak and FTB Teams. Needs presence service. |
| Screenshot gallery synced to website profile | 4 | 3 | 2 | 3 | Opt-in, moderation needed. |
| Automatic performance profile per PC | 5 | 3 | 3 | 5 | No known competitor. Detect RAM, GPU, pick heap, GC, shader on or off. |
| Crash auto-diagnosis with suggested fix | 5 | 3 | 2 | 4 | Rules on known stack signatures. You already upload crashes. |
| Pre-download and hash-based sync of the next version | 4 | 3 | 2 | 3 | Hash manifest, not full pack. |
| Offline mode with last-known-good pack | 3 | 2 | 2 | 2 | Microsoft auth still needed for online servers. |
| Mod list transparency page | 3 | 1 | 1 | 3 | Trust signal for closed beta. |
| Achievements and stage progress in launcher | 4 | 2 | 1 | 4 | Reads web API. |
| Onboarding first launch wizard | 4 | 2 | 1 | 3 | RAM check, account link, controls. |
| Animated scenes or background music from art direction | 3 | 2 | 1 | 3 | Mute by default, honour reduced motion. |
| Accessibility (scale, contrast, keyboard) | 3 | 2 | 1 | 2 | Cheap if done from start. |
| Parental-friendly mode (chat off, playtime) | 2 | 3 | 2 | 3 | Only if minors appear. |
| Live events banner | 3 | 1 | 1 | 3 | Driven by the website. |

## 3. Ideas for Arffornia

1. **PC-aware performance profiles.** On first launch, detect RAM, CPU cores, GPU vendor and driver, and pick heap size, garbage collector, render distance and whether to enable the shader pack. Store the profile, let the user override, and report the average FPS bucket back so the heuristic improves. Keep the rules table in the repo and tune it with beta data. Inspiration: Feather bundling performance mods, community JVM flag guides. Impact 5, effort 3, risk 3, originality 5. Risk: bad heuristics on exotic hardware, so keep a visible "reset to safe".

2. **Crash doctor.** The launcher already sends crash reports to Discord. Add a local matcher over the crash report and latest.log for known signatures (out of memory, wrong Java, GPU driver, shader failure, mod conflict) and show a one-line fix with a button (raise heap, disable shaders, re-verify files). Fall back to uploading via mclo.gs-style link. Inspiration: mclo.gs. Impact 5, effort 3, risk 2, originality 4.

3. **Friends and Join from the launcher and website.** Presence from the Velocity proxy keyed by Keycloak identity, shown in the launcher and on the website profile. Join friend launches the game straight into the server. Modrinth's 2026 friends and server list sync shows the pattern works. Honour block and privacy settings from the start. Impact 5, effort 4, risk 3, originality 4.

4. **Profile-linked screenshot gallery.** The launcher watches the screenshots folder, offers a one-click upload, and the website profile shows them on the player page. Add a report button and size limits. Inspiration: LabyMod 3D screenshots. Impact 4, effort 3, risk 2, originality 3.

5. **Progress card in the launcher.** Show current global stage, milestone chain progress, badges and daily key status on the home screen so the launcher becomes the dashboard for the progression mod, not just a play button. Inspiration: Steam and Battle.net profile tiles. Impact 4, effort 2, risk 1, originality 4.

6. **Quiet news and patch notes.** Render the website news in a feed, mark unread, never block Play. Epic and Battle.net complaints about forced news are the anti-pattern. Impact 4, effort 2, risk 1, originality 2.

7. **Hash-manifest sync with background pre-download.** Download the next pack version while the player is in game and swap at next launch. Evaluate AutoModpack on the server side before writing your own. Inspiration: AutoModpack hash indexing. Impact 4, effort 3, risk 2, originality 3.

8. **Mod transparency page.** List every mod with licence, source link and what it does, generated from the pack manifest. Useful for trust at closed beta. Impact 3, effort 1, risk 1, originality 3.

9. **First launch onboarding.** Account link, RAM check, language, controls and a short "what is Arffornia" in the art direction. Impact 4, effort 2, risk 1, originality 3.

10. **Stay on Electron for now.** Electron plus electron-updater with NSIS works with the existing Vue stack. A Tauri rewrite buys size, not features, and Tauri also has no delta updates. Revisit only if install size becomes a complaint. For no-signing beta, expect SmartScreen and Gatekeeper warnings and write a one-page install guide. Impact 3, effort 1, risk 2, originality 1.

## 4. Not verified
- Riot Client, Battle.net, Steam Deck UI, osu!lazer, FFXIV, Warframe launcher UX: no sources fetched.
- Hypixel or Wynncraft dedicated launchers: not found.
- Badlion, Lunar cosmetics store, emotes, friends: not found beyond the acquisition.
- Whether electron-updater applies unsigned updates on Windows.
- Code signing prices (Apple, EV, Azure Artifact Signing): not found.
- Licences and maintenance state of NetherLink and CinderLink.
- Accurate Tauri and Electron benchmark numbers: sources are blogs with differing test conditions.

## Sources (accessed 2026-12-02)
- https://modrinth.com/news/changelog
- https://docs.modrinth.com/contributing/theseus/
- https://github.com/modrinth/code/issues/663
- https://www.github.com/modrinth/theseus/issues/1192
- https://github.com/FTBTeam/FTB-App
- https://modrinth.com/mod/automodpack
- https://www.curseforge.com/minecraft/mc-mods/cinderlink
- https://www.curseforge.com/minecraft/mc-mods/netherlink-nli
- https://modrinth.com/project/lTKVfTw0
- https://mclo.gs/
- https://champbop.com/minecraft/best-minecraft-mod-launcher/
- https://space-node.net/blog/prism-launcher-vs-curseforge-launcher-2026
- https://gdlauncher.com/vs
- https://gdlauncher.com/de/guides/manage-java-versions
- https://tech-insider.org/prism-launcher-setup-2026/
- https://www.lunarclient.com/news/lunar-client-2025-year-in-review
- https://flathub.org/pt/apps/net.labymod.LabyMod
- https://skinmc.net/project/featherclnt
- https://www.9minecraft.net/?p=359964
- https://www.pcgamer.com/software/platforms/epic-says-i-can-change-baby-i-promise-as-it-returns-for-its-now-annual-tradition-of-admitting-its-launcher-sucks
- https://engadget.com/2286721/epic-thinks-youll-love-its-new-vibe-coded-game-launcher/
- https://pcgamer.com/2022-saw-launcher-bloat-turn-from-a-minor-annoyance-into-a-genuine-problem
- https://steamcommunity.com/discussions/forum/0/2254559285360228870
- https://malaysia.news.yahoo.com/pc-gamings-many-launchers-reviewed-163207893.html
- https://tech-insider.org/tauri-vs-electron-2026/
- https://betterstack.com/community/guides/scaling-nodejs/tauri-vs-electron-vs-deno-vs-electrobun/
- https://docs.deno.com/runtime/desktop/comparison.md
- https://v2.tauri.app/plugin/updater/
- https://www.electronjs.org/docs/latest/tutorial/code-signing
- https://www.electron.build/v26/docs/features/auto-update
- https://github.com/Mukul1127/Minecraft-Performance-Flags-Benchmarks
- https://mineguard.pro/en/blog/zgc-vs-g1gc-minecraft-java-21-benchmark
- https://wiki.archlinux.org/title/Minecraft
- https://www.curseforge.com/minecraft/mc-mods/discordbridge
- https://modrinth.com/mod/nexusbridge
