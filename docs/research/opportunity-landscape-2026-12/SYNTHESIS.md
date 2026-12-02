# Arffornia opportunity landscape: synthesis

Date: 2026-12-02. Inputs: chapters A to J in this folder.
Data confidence: **desk-research-only**, plus one repo audit (chapter H). No lab measurement, no player data, no interviews.

## 0. Evidence quality, read first

- Most external claims come from search-result summaries, not full pages. Reddit was unreachable (403). No retention numbers for modded servers exist in any chapter. Treat every "players love X" as a hypothesis.
- The Mojang Usage Guidelines page was fetched live and quoted verbatim by chapter B only. Chapters D, F and J failed to fetch it and relied on the 2020 announcement. B's quotes are the best evidence we have, and still need a human re-read before any sale.
- Large-game evidence such as Helldivers, Hypixel, FFXIV or EVE comes from populations 1,000 to 100,000 times larger than a closed beta. Any mechanic that depends on crowd size gets a confidence haircut below.
- Correction to chapter H: the infra repo enabled the new progression viewer in production on 2026-11-30. H assumed the legacy `/stages` page was still the production default. This is **to verify**: the env value in the deployed pod, and whether any API client still calls the legacy routes.
- Contradictions found across files:
  - Chapter D idea 6 proposes selling capes. Mojang text in B excludes "capes or anything that attempts to visually act like" a cape. Capes are out.
  - Chapter I-1 adds Space Elevator deliveries toward a weekly directive. The owner's rule is that milestones complete only through Elevator delivery on a selected milestone. Directive deliveries must be a separate target type that can never complete a milestone.
  - Chapter E-5 proposes a BlueMap pipeline. Chapter H shows a `bluemap-web` overlay already exists in infra, state unknown.
  - Pumpkin RAM figures conflict by 10x across sources. Hypixel mayor details conflict between wikis. Craftoria quest counts conflict three ways.

## Chapter summaries

### A. State of the art of servers and modpacks
- Top complaints about big packs are quest bloat, duplicated quests and stale guides. Sources: ATM10 and Craftoria user reviews, https://moddex.gg/modpack/all-the-mods-10/reviews/760 [MED].
- The GTNH operator model runs parallel servers by pace with no forced wipes. A few veterans hogging resources forced whitelist lockdowns. https://stonelegion.com/?p=416 [MED, 2025].
- Hypixel admitted shipping an incomplete patch. Lesson: never ship half a stage. GamesRadar 2025 [MED].
- Retention drivers with some evidence: parallel loops and cosmetic collection (MCC Island), community votes (Hypixel mayors), shared deadlines with consequence (Helldivers Major Orders), endgame rotation (Wynncraft).
- Churn drivers: FOMO seasons (Destiny critics), economy inflation (SkyBlock host blogs), downtime.
- Origin Realms' arcade was reportedly closed for breaching the EULA [LOW]. Mojang enforces monetization rules.
- Gap: no modded-server retention data, and no Reddit sentiment.

### B. Respectful monetization
- Verbatim Mojang text, fetched live (https://www.minecraft.net/en-us/usage-guidelines) [HIGH]. Allowed: cosmetics except capes, donations with **server-wide** goal rewards, virtual currency with no cash-out, and gameplay entitlements only if they give no competitive advantage.
- Mandatory if you sell anything: purchase history, all pricing shown before join, the "NOT AN OFFICIAL MINECRAFT" disclaimer, a non-chat contact method, influencer disclosure, and all-ages content.
- Trap: donors may not get "something that only they can use". Supporter perks must be sold as cosmetics, not given as donation rewards.
- Mod licences: Botania explicitly carves out server cosmetics. Create assets are All Rights Reserved. FTB Quests has no licence file.
- CurseForge Servers launched on 2026-09-08 with a 20% rewards share and drew creator backlash. https://blog.curseforge.com/the-easiest-way-to-play-modded-minecraft-with-your-friends-curseforge-servers-are-here/ [HIGH].
- Fees: Tebex takes 5% plus about 2.49% gateway. Revenue numbers for small servers are vendor-blog guesses of $50 to $200 a month at 20 to 50 peak players [LOW].

### C. Launchers
- Modrinth App shipped friends, shared instances and "Jump In" in 2026. Friends-and-join is no longer original, but players now expect it. https://modrinth.com/news/changelog [HIGH].
- No launcher was found that builds automatic performance profiles from the PC's hardware. That is open space, but absence of evidence is not proof of demand.
- Hated launcher patterns: forced news, slow start, extra logins (Epic admitted its own launcher is bad, 2026). Liked: one-click play, honest progress.
- Tauri gives a smaller binary and no feature gain. Its updater keys are unforgiving. Staying on Electron is the sane call. https://v2.tauri.app/plugin/updater/ [HIGH].
- Unsigned Windows builds get SmartScreen warnings. Whether electron-updater applies unsigned updates is unverified, so test it on a VM.
- AutoModpack indexes files by hash. Whether it transfers only the delta is unverified.

### D. Roles, kits, cosmetics, shop
- No off-the-shelf link from Keycloak to LuckPerms or Discord was found. That would be custom work.
- CoreProtectNeo exists for NeoForge 1.21.1 with rollback. It is All Rights Reserved and has about 10.5K downloads. https://modrinth.com/mod/coreprotectneo [HIGH]. Block rollback cannot restore machine or storage-network state, so world backups stay mandatory.
- Ledger is Fabric-only. Kit cooldowns exist in NeoEssentials. FTB Essentials kit behaviour is unverified.
- Cosmetics shipped in the common pack avoid the "other player needs the mod" problem [LOW, inference].
- Economy evidence comes from SEO blogs plus one arXiv paper. Pair every faucet with a sink.

### E. Tech labs
- No alternative server (Pumpkin, FerrumC, Minestom, Valence) can ever host NeoForge mods. FerrumC is unmaintained. https://github.com/Pumpkin-MC/Pumpkin [HIGH].
- The biggest unknown for any lobby, limbo or tutorial backend is whether a fully modded NeoForge client survives a configuration phase on a non-modded backend.
- mc-router does Kubernetes scale-to-zero with wake-hold. Cold start of a 200-mod pack is unmeasured anywhere. https://github.com/itzg/mc-router [HIGH].
- GC benchmark: a single run on Paper, not modded, shows generational ZGC p99 under 1 ms versus G1 p99 145 ms. ZGC costs 10 to 20% more memory [MED].
- No prior art for an AOT cache, CRaC or CRIU on a modded server. Any result is publishable.
- BlueMap has NeoForge builds and a CLI renderer that can work from a world copy.

### F. Minecraft as a service
- No panel is Kubernetes-native. No operator handles NeoForge with per-tenant progression.
- At 10 to 12 Gi per instance on 16 GiB workers, a private-instance product is one instance per worker. CurseForge Servers already sells the one-click workflow.
- The AE2 non-commercial wording and the ATM licences make a paid offer depend on a full mod licence audit.
- Verdict: no paid product. At most an invite-only friends-instance lab.

### G. Homelab ops
- A JVM pod is OOMKilled on total RSS, not on heap. Sizing guide: limit equals heap plus metaspace plus stacks plus direct memory, times 1.25, which is about 10 to 12 Gi for an 8 GB heap [MED].
- Kubernetes 1.34 swap does not help Guaranteed pods. In-place resize is GA in 1.35 but does not change `-Xmx`.
- No NeoForge-native Prometheus exporter was confirmed. Spark is the data source.
- The default kubelet eviction threshold is likely too low for 16 GiB nodes [LOW, from memory].
- The November 2026 worker death has not been explained with evidence yet.
- Multi-region failover is not worth it. Offsite restic plus a measured restore RTO gives most of the value.

### H. Legacy and rework, repo audit, high confidence on facts
- The Space Elevator, the only milestone path, is the oldest block: 2025-08 kernel, PNG GUI, an HTTP DTO inside the block entity. CrafterScreen is a second GUI generation.
- The legacy Stages stack is large: a 905-line controller, 2007-line JS and about 25 API routes. It may now be retirable given the 2026-11-30 viewer switch.
- Shop money is a `float` with a 500 starting grant and no income path. It is a dead-end currency on top of the new typed rewards.
- 15 KubeJS scripts and about 300 datapack JSONs from 2025-08 fight the generated graph. They are duplicated in the launcher and server trees.
- The launcher has about 120 hard-coded hex colours, no tokens and almost no renderer tests. `tokens.css` is copied byte for byte in Website and Keycloak.
- The audit's own suggested order: tests and tokens, then Stages, then Elevator, then launcher front-end. The money decision waits for the owner.

### I. Bold gameplay and community
- Helldivers Major Orders: if 100% participate, orders always win, so targets need tuning to the active population [MED].
- FFXIV Ishgard's public per-server progress page plus a permanent world change is the proven megaproject pattern [HIGH that it exists].
- In Foxhole, logistics players went on strike in 2025-26. The supply-chain role needs tooling and recognition [MED].
- EVE: about 50% of wars come from 5 groups, and targeted corps do not recover. Do not ship open PvP to a small server [MED, stale].
- r/place research (arXiv 2408.13236): cooperation rises under competition, and alliances form across time zones [HIGH].
- Small-server design rules, which are I's own synthesis: never require simultaneity, scale targets to active players, keep a human face in onboarding, publish uptime.
- Discord vendor data claims +34% D28 retention for linked players in games generally [MED, not Minecraft].

### J. Method and gaps
- Tools: MDA for "mechanic, dynamic, feeling", Quantic Foundry for motivations, ICE plus a carry-cost column, and a Kano poll only after 20 or more respondents.
- Legal gap fill:
  - The EU Digital Fairness Act was proposed in November 2026. It is not law. It would ban paid loot boxes and pay-to-win for minors, require real-money prices, and allow fines up to 6% of turnover. No micro-enterprise exemption was found.
  - French withdrawal-right waiver, art. L221-28 13°: it needs prior express consent, a waiver and confirmation on a durable medium. Possible amendment by ordonnance 2026-2, verify on Legifrance.
  - JONUM: paid random items that can be transferred may fall under the ANJ regime.
- Launcher patterns to copy: Riot one-click into a profile, the Steam Deck readability checklist, and background updates with rollback (osu!lazer pulled builds over updater bugs).

---

## 1. Idea catalogue

Scores are 1 to 5. **I** is impact. **E** is effort, higher is heavier. **R** is risk, higher is riskier. **O** is originality.

Scores were reconciled across files. Where scouts disagreed, I took the more conservative number and lowered impact when the mechanic depends on crowd size. **U** marks ideas that rest on an unverified claim, with the claim named. **X** marks the don't-do list in section 3.

| ID | Idea | Ch | Pitch | Sources | I | E | R | O | Flags |
|---|---|---|---|---|---|---|---|---|---|
| A01 | Weekly Orbital Directive | A, I | Weekly authored global delivery goal on the Elevator. The target scales to 7-day active players, success gives a buff, failure gives a story beat | A2, I-1. https://helldivers.wiki.gg/wiki/Major_Orders | 5 | 3 | 2 | 4 | U: small-server efficacy. Must never complete milestones |
| A02 | Server Council vote | A, I | Weekly vote between 3 server-wide modifiers with perk and cost, last winner excluded, 3 elected seats per epoch | A1, I-5, I-15. https://hypixelskyblock.minecraft.wiki/w/Mayor_Elections | 3 | 3 | 2 | 3 | U: mayor details conflict. Thin with fewer than 20 voters |
| A03 | Founders Monument | A, B | In-world monument plus a site page with closed-beta names, frozen after beta | A3, B3. Engadget EVE monument 2014 | 3 | 1 | 1 | 3 | |
| A04 | Pace lanes | A | Relaxed and hardcore copies of the pack, profile carried across | A4. https://stonelegion.com/?p=416 | 3 | 5 | 3 | 2 | X: 10 to 12 Gi per world |
| A05 | Milestone hygiene rules | A | One milestone per concept, no duplicate completions, every milestone links the wiki | A5. moddex ATM10 reviews | 4 | 2 | 1 | 2 | Overlaps graph generator rules and docs#69 |
| A06 | Factory of the Month and Museum | A, I | Monthly contest on looks and measured throughput. Winners are rebuilt in a museum hall | A6, I-9. https://satisfactory.wiki.gg/wiki/FICSMAS | 3 | 2 | 1 | 3 | |
| A07 | Low-FOMO daily bucket | A | The daily streak becomes a weekly accumulating bucket, old rewards stay earnable | A7. MCC Island Daily Meter | 3 | 2 | 1 | 2 | |
| A08 | Style level | A | Badges feed a cosmetic-only collection level | A8. https://support.mccisland.net Style Level | 3 | 3 | 2 | 3 | |
| A09 | Team throughput podium | A, I | Per-team delivery podium normalised by team size, next to the global bar | A9, I-4. https://arxiv.org/html/2408.13236v2 | 4 | 3 | 2 | 3 | |
| A10 | Public read API and Discord bot | A, I | Open API for progress, profiles and directive. Slash commands, milestone feed, link badge | A10, I s4. https://docs.discord.com/developers/platform/account-linking | 3 | 2 | 1 | 2 | U: +34% D28 is vendor data, not MC |
| A11 | Endgame rotation | A | Each epoch adds and retires one challenge chain | A11. GamesRadar Wynncraft 2024 | 3 | 4 | 3 | 3 | Premature, nobody at endgame yet |
| A12 | Mirror Field canvas | A, I | The heliostat field becomes a shared pixel display with a locked palette and weekly archive | A12, I-12. https://arxiv.org/html/2408.13236v2 | 3 | 4 | 4 | 5 | Moderation load |
| A13 | Sink-first economy and money dashboard | A, D | Any market ships sinks first plus Grafana money-supply metrics | A13, D9. https://arxiv.org/pdf/2210.07970.pdf | 3 | 3 | 3 | 3 | Evidence is SEO blogs |
| I01 | The Tether megaproject | I | Multi-phase server megaproject that visibly changes the sky and opens content | I-2. https://na.finalfantasyxiv.com/lodestone/ishgardian_restoration/builders_progress_report | 5 | 5 | 3 | 3 | |
| I02 | Epochs | I | Permanent world. 8 to 10 week epochs reset only boards and epoch cosmetics. Hall of Fame archive | I-3. GamesRadar Foxhole | 3 | 2 | 2 | 2 | |
| I03 | Telegraphed stress events | I | Solar flare or supply storm hits throughput only, mitigated by a Resilience research line | I-6 | 4 | 4 | 4 | 3 | U: no sourced design |
| I04 | Charters and contract board | I | Team specialty charter with a small bonus, escrow contract board for inter-team trade | I-7 | 4 | 4 | 3 | 4 | U: EVE details. Needs 3+ active teams and a currency |
| I05 | Haulers | I | Freight manifests and a leaderboard crediting transported value | I-8. https://www.nme.com/features/how-a-logistics-strike-in-foxhole-created-a-war-like-no-other-3163884 | 3 | 4 | 3 | 3 | |
| I06 | Mission Control site | I | Live Elevator bar, directive countdown, team throughput, map, timelapse, streamer JSON | I-10 | 4 | 3 | 1 | 2 | |
| I07 | Spectator director mode | I | Limited spectator cams, whitelisted viewer-triggered effects | I-11 | 2 | 4 | 2 | 3 | U: Twitch Plays lessons |
| I08 | Shift handover | I | A guardian team softens events for offline teams | I-13 | 2 | 3 | 2 | 4 | Depends on I03 |
| I09 | ARG lore layer | I | 4-week lore arc across site, Discord and tutorial | I-14 | 3 | 3 | 2 | 4 | U: no sources at all |
| I10 | Sabotage league | I | Opt-in raids between teams | I-16. PC Gamer EVE wars | 2 | 4 | 5 | 3 | X |
| I11 | Calm mode | I, C | Chat filter on, no PvP, no purchase prompts, playtime info for young players | I s5, C table | 3 | 2 | 1 | 2 | |
| I12 | First-hour success path | I | First Elevator delivery in hour 1, named human face, optional veteran buddy | I s3, s5. TechRadar Liquid Web survey | 5 | 2 | 1 | 2 | U: retention claims are blogs |
| B01 | Cost ledger and community goals | B | Public monthly cost page, donations, server-wide unlocks at goals | B1. https://www.minecraft.net/en-us/usage-guidelines | 3 | 2 | 1 | 3 | |
| B02 | Original cosmetic store | B, D | Arffornia-original cosmetics shipped in the pack, entitlement on the account, sold on the site through a merchant of record, at most 3 tiers, no capes | B2, D6, D10. https://docs.tebex.io/creators/tebex-checkout/vat/information-for-accountants | 4 | 4 | 2 | 3 | Legal checks pending, section 4 |
| B03 | Earnable twin rule | D | Every sold cosmetic has an earnable equivalent | D7. Sponge forum donor thread | 4 | 2 | 1 | 3 | |
| B04 | Low-FOMO season pass | B | Free track plus cosmetic premium track with catch-up | B4. https://mccisland.wiki/Battle_Pass | 3 | 4 | 3 | 2 | Not before content cadence exists |
| B05 | Hosting affiliate | B | Refer private-server seekers to a host with a creator code | B5. https://www.bisecthosting.com/partners.php | 2 | 2 | 2 | 1 | Pack is not public |
| B06 | Creator code program | B | Streamers get a code with a revenue share and a cosmetic for users | B6 | 2 | 3 | 3 | 2 | Needs B02 first |
| B07 | Earn-only crates and published odds | B, J | Keys are never sold, drop odds are public | B7. https://www.pocketgamer.biz/leaked-eu-proposal-targets-loot-boxes-and-addictive-game-design | 3 | 1 | 1 | 2 | |
| B08 | Public pack on Modrinth for rewards | B | Publish the pack to earn ad rewards | B8. https://modrinth.com/legal/cmp-info | 1 | 3 | 3 | 1 | Not now |
| B09 | Checkout compliance kit | B, J | Purchase history, pre-join pricing page, disclaimer, contact email, withdrawal waiver with durable confirmation, age statement | B s1.2, J s4.4. https://www.fvd.fr/files/2021/04/PPT-FVD-CEJ-080421.pdf | 3 | 2 | 1 | 1 | Prerequisite to any sale |
| B10 | Paid private Arffornia servers | F | Rent pack instances | F s2 | 2 | 5 | 5 | 2 | X |
| B11 | Pay-for-advantage family | B | Paid keys, queue skip, boosts, paid early access, Patreon or Discord-gated features | B s1.4 | - | - | 5 | - | X |
| C01 | PC-aware performance profiles | C | Detect RAM, GPU and cores, then pick heap, GC, render distance and shaders. Report the FPS bucket back | C1 | 4 | 3 | 3 | 5 | U: no prior art, heuristics untested |
| C02 | Crash doctor | C | Local signature matcher on crash logs with a one-click fix | C2. https://mclo.gs/ | 4 | 3 | 2 | 4 | |
| C03 | Friends presence and Join | C | Presence from Velocity keyed by Keycloak identity, join friend from the launcher | C3. https://modrinth.com/news/changelog | 4 | 4 | 3 | 3 | Privacy for minors |
| C04 | Screenshot gallery to profile | C | One-click upload to the site profile with a report button | C4 | 3 | 3 | 2 | 3 | Moderation |
| C05 | Progress card in launcher | C | Stage, milestone, badges and key status on the home screen | C5 | 3 | 2 | 1 | 3 | |
| C06 | Quiet news, live status, event banner | C | Dismissible feed that never blocks Play, Velocity player count | C6 | 3 | 1 | 1 | 2 | |
| C07 | Background pre-download | C | Download the next pack version in game, swap at next launch | C7. https://modrinth.com/mod/automodpack | 3 | 3 | 2 | 3 | U: AutoModpack delta |
| C08 | Mod transparency page and licence audit | C, F | Script classifies every mod licence and generates a public mod list page | C8, F3. https://allthemods.github.io/alltheguides/about/license/ | 3 | 2 | 1 | 3 | |
| C09 | First-launch onboarding wizard | C, J | RAM check, account link, language, a short "what is Arffornia" | C9. https://support.riotgames.com/en-us/riot/client/riot-client-faq | 4 | 2 | 1 | 3 | |
| C10 | Tauri rewrite | C | Rewrite the launcher shell in Tauri | C10. https://v2.tauri.app/plugin/updater/ | 1 | 4 | 3 | 1 | X |
| D01 | Keycloak roles as source of truth | D | Realm roles sync to LuckPerms groups and Discord roles on join | D1 | 3 | 3 | 2 | 4 | Custom work |
| D02 | Moderation hub on site | D | Proxy bans, report form, appeals from the profile, Discord webhook | D2. https://github.com/a248/libertybans | 3 | 4 | 2 | 3 | U: NeoForge chat seen by the proxy |
| D03 | Rollback stack | D | CoreProtectNeo for blocks and containers, snapshots for machine state | D3. https://modrinth.com/mod/coreprotectneo | 4 | 2 | 3 | 2 | ARR licence, small user base |
| D04 | Progression-linked claim slots | D | Claim and force-load limits grow with milestones | D4 | 3 | 3 | 2 | 4 | U: 1.21.1 permission keys |
| D05 | Stage-gated kits | D | Starter kit plus periodic kits from unlocked stages only | D5. https://modrinth.com/mod/neoessentials | 3 | 2 | 2 | 3 | Anti-devaluation rules unsourced |
| E01 | Sleeping staging server | E | Staging pack at 0 replicas behind mc-router, measured cold start | E1. https://github.com/itzg/mc-router | 4 | 2 | 2 | 3 | |
| E02 | JVM GC matrix lab | E | G1, gen-ZGC and Shenandoah on the real pack, JDK 21 vs 25 | E2. https://mineguard.pro/en/blog/zgc-vs-g1gc-minecraft-java-21-benchmark | 3 | 3 | 2 | 2 | |
| E03 | Startup lab: AOT cache, CRaC, CRIU | E | Try JDK 25 AOT cache, a CRaC checkpoint and a CRIU container checkpoint on a modded server | E3, E7. https://openjdk.org/jeps/483 | 2 | 4 | 4 | 5 | No prior art |
| E04 | Limbo front door | E | Tiny limbo backend parks players during restarts | E4. https://github.com/Nan1t/NanoLimbo | 3 | 3 | 4 | 3 | U: modded handshake. Kill early if it fails |
| E05 | BlueMap offline render | E, I | Render from a world snapshot in a separate pod, static tiles on the site | E5. https://modrinth.com/mod/bluemap/version/5.3-neoforge | 3 | 2 | 1 | 2 | bluemap-web may already exist. U: modded blocks |
| E06 | Backup chain and restore game day | E, G | save-off, snapshot, offsite restic, scheduled restore with bot login | E6, G3. https://www.github.com/nicolaschan/minecraft-backup | 5 | 2 | 1 | 2 | |
| E07 | Pumpkin hub and Wasm plugin | E | Non-modded hub plus one Wasm plugin | E8. https://github.com/Pumpkin-MC/Pumpkin | 1 | 3 | 4 | 4 | Only if E04 passes |
| E08 | AI guide NPC | E | Rate-limited LLM answers progression questions from mod data | E9. https://modrinth.com/plugin/villagergpt | 2 | 3 | 3 | 3 | Minors and prompt injection |
| F01 | Arffornia instance operator in Go | F | `ArfforniaInstance` CRD to StatefulSet, PVC, router annotation, site webhook | F1. https://github.com/jeremylvln/shulker | 2 | 4 | 3 | 4 | Lab only |
| F02 | Friends instance pilot | F | Two invite-only sleeping instances, progression mirrored to the site | F2 | 2 | 3 | 3 | 4 | RAM on 16 GiB workers |
| F03 | Adopt a panel or Agones | F | Pelican or Agones in the cluster | F4, F5. https://agones.dev/site/docs/advanced/scheduling-and-autoscaling/ | 1 | 4 | 2 | 2 | X |
| G01 | Memory budget lab | G | Reproduce the worker death, then tune reserves, eviction and PriorityClass and write the limit formula | G1. https://oneuptime.com/blog/post/2026-02-09-container-memory-overhead-java-kubernetes/view | 5 | 2 | 2 | 2 | |
| G02 | Spark exporter, SLOs, public status | G, I | Spark to Prometheus, synthetic login probe, burn-rate alerts, public uptime and lag page | G2, I s3. https://modrinth.com/mod/spark | 4 | 3 | 2 | 3 | U: no NeoForge exporter confirmed |
| G03 | Node-kill chaos drill | G | Kill the game node, measure reschedule and rejoin | G4. Chaos Mesh docs | 3 | 3 | 3 | 3 | |
| G04 | One Talos worker | G | Compare against NixOS workers | G5 | 2 | 4 | 3 | 3 | Owner's stack is NixOS |
| G05 | Power and cost measurement | G, B | Smart plug or RAPL, EUR per month, feeds B01 | G6 | 3 | 2 | 1 | 3 | |
| G06 | Multi-region failover ADR | G | Write why not, with RTO evidence | G7 | 1 | 1 | 1 | 1 | X for the build, keep the ADR |
| H01 | Retire legacy Stages stack | H | Delete StagesController, stages.js and about 25 routes. `/stages` becomes a permanent redirect | H C1 | 4 | 2 | 2 | 1 | Correction: viewer on in prod since 2026-11-30, verify |
| H02 | Space Elevator and Crafter onto the machine framework | H | Multiblock Elevator, tokenised GUI, requirement list, state from ProgressionModel | H C2 | 5 | 4 | 3 | 2 | |
| H03 | Launcher front-end rework #89 | H | Page-by-page redo on shared tokens, SVG icons, component tests | H C3 | 4 | 4 | 2 | 2 | Needs owner audit marks |
| H04 | Mod API client and admin command cleanup | H | Split the 380-line ArfforniaApiService, delete commands superseded by the web editor | H C4 | 3 | 3 | 2 | 1 | After H01 |
| H05 | Money decision | H, D | Remove the float shop currency for beta or rebuild it on a ledger | H C5, D8 | 3 | 2 | 3 | 1 | Owner decision, docs#33 |
| H06 | Website domain consolidation #81 | H | Auth and Profile controllers, FormRequests, drop thin repositories | H C6 | 2 | 4 | 3 | 1 | After H01 |
| H07 | Kill or port the KubeJS legacy | H | Inventory 15 scripts and about 300 JSONs, port to the recipe pack or delete | H C7 | 4 | 4 | 4 | 1 | Blocks parts of docs#69 |
| H08 | Provisioning dedupe #25 | H | `config/shared` plus per-kind overlays | H C8 | 3 | 3 | 2 | 1 | After H07 |
| H09 | Launcher renderer test net | H | Component tests before H03, dep-cruiser baseline at zero | H C9 | 3 | 3 | 1 | 1 | |
| H10 | Shared design tokens | H | One generated tokens file for CSS and Java, drift-linted | H C10 | 3 | 2 | 1 | 2 | |
| H11 | Repo hygiene and file splits | H | Committed SQLite, `bestSallers` typo, plain JS leftovers, split ArfTitleScreen, achievements as data | H C11, C14 | 2 | 2 | 1 | 1 | Safe agent task |
| H12 | Nexus libraries and CurseForge supply chain | H | Official CurseForge API or Modrinth-only, exact pins, fold the small repos | H C12 | 3 | 3 | 2 | 1 | #18 is the urgent part |
| H13 | infra: separate Arffornia from homelab apps | H | Prune the arcane and nexus overlays, move plex and friends out | H C13 | 2 | 2 | 3 | 1 | |
| J01 | Stage completeness gate | A, J | A stage ships only when complete on staging, with a roadmap page | A14 | 3 | 1 | 1 | 1 | |

Totals: 82 entries. 8 are don't-do (X): A04, I10, B10, B11, C10, F03, G06, plus the X-listed reasons in section 3.

---

## 2. Persona review

### Personas
- **a. Hardcore tech veteran, GTNH.** Wants depth, legible tiers and no hand-holding. Hates chores and fake difficulty.
- **b. Modded newcomer.** Never played modded. Churns in the first hour if lost or crashing.
- **c. Builder and decorator.** Plays for looks and expression. Indifferent to throughput races.
- **d. Parent of a 13-year-old.** Cares about safety, money pressure, chat and time.
- **e. Small streamer.** Needs visible moments, overlays and stability on stream.
- **f. Owner as solo operator.** Weighs carry cost, ops load and fun to build. Weighted x2 in the score.

### Reactions, top 30 candidates

| ID | a. Veteran | b. Newcomer | c. Builder | d. Parent | e. Streamer | f. Owner |
|---|---|---|---|---|---|---|
| A01 Directive | + real throughput target | + small delivery still counts | 0 | 0 | + countdown is content | 0 weekly authoring cost |
| A03 Monument | 0 | 0 | + a build to admire | 0 | + shout-out moment | + one afternoon |
| A07 Daily bucket | - dailies are chores | + no lost streak | 0 | + no streak pressure | 0 | + small change to existing streak |
| A09 Team podium | + race on numbers | 0 normalised, still bottom | - not my game | 0 | + leaderboard drama | 0 needs telemetry |
| A10 API and bot | + build own tools | 0 | 0 | 0 optional link | + overlay data | + cheap Go service |
| A06 Factory contest | + efficiency recognised | + see what good looks like | + core loop for me | 0 | + judging stream | 0 monthly judging |
| A02 Council vote | 0 fears balance swings | 0 | 0 | 0 | + election drama | - each modifier is code and balance |
| I01 Tether | + long goal | + visible wow | + sky changes | 0 | + huge stream moment | + fun, but big |
| I04 Charters | + specialisation and trade | - too complex early | 0 | 0 | 0 | - needs currency, escrow, balance |
| I06 Mission Control | + data | 0 | + map and timelapse | 0 | + overlay | + reuses web and BlueMap |
| I12 First hour | 0 if skippable | + early win | 0 | + named human face | + clean first stream | + tutorial already planned |
| I11 Calm mode | 0 | 0 | 0 | + chat filter, no prompts | 0 | 0 config and filter upkeep |
| A12 Mirror Field | - gimmick | + easy to join | + pixel art | - offensive image risk | + r/place energy | 0 fun but moderation |
| B01 Ledger and goals | 0 | 0 | + goals unlock decor sets | + transparency | 0 | + cheap, honest |
| B02 Cosmetic store | 0 if no P2W | 0 | + expression | - purchase pressure on kids | 0 | - assets, VAT, legal |
| B07 Earn-only crates | 0 | + free rewards | 0 | + no gambling | 0 | + policy plus a page |
| C01 PC profiles | 0 will override | + just works | + shaders where it can | + runs on the kid's laptop | + stable FPS | 0 heuristic upkeep |
| C02 Crash doctor | 0 | + fix without Discord | 0 | + no tech support call | + less downtime | + fewer support pings |
| C03 Friends and join | 0 | + play with a friend | + visit builds | - presence of a minor visible | + viewers join | - presence service, privacy |
| C05 Progress card | + dashboard | + know what's next | 0 | 0 | 0 | + reads existing API |
| C09 Onboarding wizard | 0 skip button | + guided | 0 | + clear setup | 0 | + cheap |
| C08 Mod list and audit | + wants the mod list | 0 | 0 | + knows what is installed | + credits mods on stream | + settles commercial questions |
| D03 Rollback | 0 | 0 | + builds protected | + grief undone | 0 | + fast recovery |
| E05 BlueMap | 0 | + orientation | + show off builds | 0 | + map shots | + zero MSPT cost |
| E06 Backup drill | + no-wipe promise backed | 0 | + builds safe | 0 | 0 | + sleeps at night |
| G01 Memory lab | + no lag or crash | 0 | 0 | 0 | + no crash on stream | + known incident |
| H01 Stages retire | 0 | 0 | 0 | 0 | 0 | + smaller attack surface |
| H02 Elevator rework | + proper machine | + first thing is clear | + looks good | 0 | + first impression | + core of the mod, fun |
| I03 Stress events | + rewards redundancy | - punishing | - disrupts builds | 0 | + drama | - balance, offline griefing |
| G02 SLO and status | + lag transparency | 0 | 0 | 0 | 0 | + alert quality |

### Tensions that moved the ranking
- **B02 store** falls out of the top 10. The parent and the owner both push back. It only comes back after B09, C08 and a lawyer.
- **C03 friends and join** is deferred. It is the only feature where a minor's presence is broadcast. Ship it later with privacy off by default.
- **A02 council** drops. Each modifier is mod code plus balancing, and a vote among 15 people is theatre. Revisit at 50+ weekly actives.
- **A09 team podium** comes after A01. The builder and the newcomer dislike being ranked, so the cooperative bar ships first.
- **A12 and I03** survive only as bold bets with mitigations: a locked palette for A12, and opt-in per team for I03.
- **A07** is kept despite the veteran's dislike. The rework removes pressure and adds no chores.

---

## 3. Ranking

### Formula

`Score = I x P x C x Rf x Of / E`

| Term | Meaning |
|---|---|
| I | Impact, 1 to 5 |
| E | Effort, 1 to 5 |
| P | Persona support, `1 + (a+b+c+d+e+2f)/14`, with each reaction +1, 0 or -1. Range 0.5 to 1.5. Ideas without a persona review use P = 1 + 2f/14 |
| C | Confidence: 0.9 repo-audited or primary text, 0.7 secondary, 0.6 low evidence, 0.5 resting on an unverified core claim |
| Rf | Risk factor, `1 - 0.1 x (R-1)`. R5 gives 0.6 |
| Of | Originality bonus, `1 + 0.05 x (O-3)`. Range plus or minus 10% |

Scores for the reviewed set:

| ID | I | P | C | R | O | E | Score |
|---|---|---|---|---|---|---|---|
| B07 | 3 | 1.29 | 0.8 | 1 | 2 | 1 | 2.94 |
| A03 | 3 | 1.29 | 0.7 | 1 | 3 | 1 | 2.71 |
| E06 | 5 | 1.29 | 0.8 | 1 | 2 | 2 | 2.45 |
| I12 | 5 | 1.36 | 0.7 | 1 | 2 | 2 | 2.26 |
| G01 | 5 | 1.29 | 0.8 | 2 | 2 | 2 | 2.21 |
| C08 | 3 | 1.36 | 0.9 | 1 | 3 | 2 | 1.84 |
| C09 | 4 | 1.29 | 0.7 | 1 | 3 | 2 | 1.81 |
| B01 | 3 | 1.29 | 0.9 | 1 | 3 | 2 | 1.74 |
| C02 | 4 | 1.36 | 0.8 | 2 | 4 | 3 | 1.37 |
| C05 | 3 | 1.29 | 0.7 | 1 | 3 | 2 | 1.35 |
| A01 | 5 | 1.21 | 0.7 | 2 | 4 | 3 | 1.33 |
| A10 | 3 | 1.29 | 0.7 | 1 | 2 | 2 | 1.29 |
| H02 | 5 | 1.43 | 0.9 | 3 | 2 | 4 | 1.22 |
| A07 | 3 | 1.21 | 0.7 | 1 | 2 | 2 | 1.21 |
| I06 | 4 | 1.36 | 0.7 | 1 | 2 | 3 | 1.21 |
| D03 | 4 | 1.29 | 0.6 | 3 | 2 | 2 | 1.18 |
| A06 | 3 | 1.29 | 0.6 | 1 | 3 | 2 | 1.16 |
| E05 | 3 | 1.36 | 0.6 | 1 | 2 | 2 | 1.16 |
| H01 | 4 | 1.14 | 0.6 | 2 | 1 | 2 | 1.11 |
| G02 | 4 | 1.21 | 0.7 | 2 | 3 | 3 | 1.02 |
| I11 | 3 | 1.07 | 0.6 | 1 | 2 | 2 | 0.91 |
| A09 | 4 | 1.07 | 0.7 | 2 | 3 | 3 | 0.90 |
| C01 | 4 | 1.29 | 0.5 | 3 | 5 | 3 | 0.76 |
| I01 | 5 | 1.43 | 0.6 | 3 | 3 | 5 | 0.69 |
| C03 | 4 | 1.00 | 0.7 | 3 | 3 | 4 | 0.56 |
| B02 | 4 | 0.86 | 0.7 | 2 | 3 | 4 | 0.54 |
| A02 | 3 | 0.93 | 0.6 | 2 | 3 | 3 | 0.50 |
| I04 | 4 | 0.86 | 0.5 | 3 | 4 | 4 | 0.36 |
| A12 | 3 | 1.07 | 0.5 | 4 | 5 | 4 | 0.31 |
| I03 | 4 | 0.86 | 0.5 | 4 | 3 | 4 | 0.30 |

The formula rewards cheap, safe work. That is right for a closed beta and wrong for bold bets, which get their own list and lens below.

### Top 10: do next

| # | ID | Why now | Beta timing |
|---|---|---|---|
| 1 | I12 First-hour success path | The highest-impact player lever. It depends on the H02 Elevator and the tutorial, docs#99 | Before beta |
| 2 | E06 Backup chain and restore game day | The no-wipe promise is worthless without a timed restore | Before beta |
| 3 | G01 Memory budget lab | A worker already died of RAM pressure. Downtime is the only quantified churn driver | Before beta |
| 4 | B07 Earn-only crates and published odds | One policy line plus a page. Closes the biggest legal and trust exposure | Before beta |
| 5 | A03 Founders Monument | Cheap, emotional, and only possible at beta | During beta |
| 6 | C09 First-launch wizard | The newcomer's first contact. Cheap | Before beta |
| 7 | C08 Mod list page and licence audit | Trust signal, and it settles whether any commercial offer is possible | Before beta |
| 8 | B01 Cost ledger and community goals | The only monetization that needs no lawyer for donations. G05 feeds it | During beta |
| 9 | C02 Crash doctor | Turns the crash uploads that already exist into self-service fixes | During beta |
| 10 | A01 Weekly Orbital Directive | Picked over C05, score 1.35, on impact and showcase value. It is the most "Arffornia" idea in the set | After the first stage is stable |

### Top 5: dream and bold bets
Ranked on impact x originality, with the score shown for honesty.

| # | ID | Bet | Score | Condition to start |
|---|---|---|---|---|
| 1 | I01 The Tether | The server builds the sky. A permanent world change per phase | 0.69 | A01 has run for 4 weeks with real participation |
| 2 | C01 PC-aware profiles | No known launcher does this | 0.76 | Beta FPS telemetry exists to tune the rules |
| 3 | I04 Charters and contract board | Trade forces strangers to talk | 0.36 | 3+ active teams, and H05 money decided |
| 4 | A12 Mirror Field | r/place on a megastructure, visible from the site | 0.31 | Locked palette, report button, moderation on |
| 5 | I03 Telegraphed stress events | Factories that must be resilient | 0.30 | Opt-in per team, throughput-only, never block damage |

### Top 5: labs for fun and learning
Ranked on learning value and reuse in production.

| # | ID | Lab | Why |
|---|---|---|---|
| 1 | E01 | Sleeping staging with measured cold start | Frees 10+ Gi. The cold-start number feeds E04, F02 and the restart SLO |
| 2 | G02 | Spark exporter, SLOs, public status page | No NeoForge exporter exists. A public page is a trust asset |
| 3 | E03 | AOT cache, CRaC, CRIU on a modded server | No prior art. Publishable either way |
| 4 | E02 | GC matrix on the real pack | Turns blog numbers into Arffornia numbers |
| 5 | F01 and F02 | Go operator and friends-instance pilot | Platform learning, a Go project, and sleep mechanics reused by staging |

### Top 5: reworks

| # | ID | Rework | Score | Note |
|---|---|---|---|---|
| 1 | H02 | Space Elevator and Crafter onto the machine framework | 1.22 | First thing every player touches. Gametests exist |
| 2 | H01 | Retire the Stages stack | 1.11 | Step 1 is verifying the 2026-11-30 viewer switch and legacy route traffic. Then delete |
| 3 | H05 | Money decision: remove the float shop currency for beta | 1.41 | Recommended option (b). Rewards already flow through crates and achievements. Single-implementation rule |
| 4 | H10, H09, H03 | Tokens, then renderer tests, then launcher front-end | 1.46 for H10 | Order matters. H03 alone scores lower |
| 5 | H07 | Kill or port the KubeJS legacy | 0.61 | Low score from high risk, but it blocks docs#69. Schedule early with inventory first |

### Don't do

| Idea | Reason |
|---|---|
| B10 Paid private Arffornia servers | 10 to 12 Gi per tenant on 16 GiB workers. The AE2 non-commercial clause and the ATM licences are unaudited. Mojang text on third-party rental is unread. CurseForge Servers already owns this workflow |
| Selling crate keys or any paid random reward | The Mojang all-ages clause names gambling. The DFA proposal bans paid loot boxes for minors. JONUM applies if items are transferable |
| Paid queue skip, paid early access, boosts, stage skips | Competitive advantage. Access must cost the same for everyone with all mods |
| Patreon or Discord-role gated features | The Mojang out-of-game content clause |
| Capes or cape-lookalike cosmetics | Excluded verbatim in the guidelines. Chapter D suggested them, ignore that |
| Donor-only perks | The donation clause forbids "something that only they can use". Sell cosmetics instead |
| Virtual premium currency | DFA real-price rules and CPC principle 1. Price in euros directly |
| I10 Sabotage league | EVE data says targeted groups never recover. Fatal at small scale |
| A04 Pace lanes now | Doubles RAM. Revisit with players and a second large node |
| Alternative server or proxy replacement for the game server | Cannot load NeoForge, per chapter E |
| C10 Tauri rewrite | Size gain only, no delta updates, key-loss risk |
| F03 Panel or Agones adoption | Duplicates the scheduler. Built for match servers |
| Multi-region failover | Single-writer world. Write the G06 ADR instead |
| Not now: B04 season pass, B08 Modrinth release, B05 and B06 affiliates, E08 AI NPC, A11 endgame rotation | No content cadence, no public pack, no players at endgame, and minors in chat for the AI NPC |

---

## 4. Monetization

### Recommended model: transparent supporter model, in two phases
1. **Beta, now.**
   - B01 public cost ledger with donations that unlock **server-wide** goals only, for example a decor block set or a themed event.
   - A03 Founders recognition, which is free.
   - B07 earn-only crates with published odds.
   - Nothing for sale.
2. **After legal checks, 6 months or more.**
   - A small catalogue of Arffornia-original, deterministic cosmetics shipped in the pack, never capes (B02).
   - Each sold item has an earnable twin (B03).
   - Sold through a merchant of record, with the B09 compliance kit, priced in euros, no time-limited offers.

### Legal caveats

| Area | Status |
|---|---|
| Mojang guidelines | Verbatim text was fetched by chapter B, but chapters D, F and J could not fetch it. No written definition of "competitive gameplay advantage" was found. Mojang can change or withdraw permissions without notice. Mandatory items: purchase history, prices before join, the "NOT AN OFFICIAL MINECRAFT" disclaimer, a non-chat contact, influencer disclosure, all-ages content |
| Donor recognition | Whether a Hall of Fame name counts as "something only they can use" is a grey zone. Ask |
| EU Digital Fairness Act | Proposal of November 2026, not law. Reported: ban on paid loot boxes and pay-to-progress for minors, real-money prices, paid currency off by default for minors, fines up to 6% of turnover. No micro-enterprise exemption found. The CPC 2025 principles are already soft law, and the Star Stable action targeted time-limited offers to children |
| French withdrawal right | Art. L221-28 13°: immediate delivery needs prior express consent, an express waiver and confirmation on a durable medium. Otherwise 14 days to withdraw. Possibly amended by ordonnance 2026-2. Legifrance was unread |
| Minors | French GDPR digital consent age 15 is unverified background. This already applies to **account creation** in Keycloak, not just payments. Contracts by minors can be annulled |
| JONUM, Law 2024-449 | Covers paid random items with transferable rights. Keep paid items non-random and non-transferable |
| Mod licences | Never put mod art in sold cosmetics. Create assets are ARR. AE2 has a non-commercial pack clause |
| Tax and VAT | Not researched. Tebex claims merchant-of-record VAT handling, which is vendor material |

### Verify with a human or a lawyer before any sale
1. Re-read the live Mojang Usage Guidelines in full. Email Mojang on two points: pack-shipped cosmetics sold on a modded server, and donor recognition.
2. Legal vehicle to receive money: association loi 1901 or micro-entreprise. Tax and VAT obligations, and whether a merchant of record removes them.
3. Current text of L221-28 and how Tebex, or any checkout, captures the waiver and the durable confirmation.
4. Minors: age statement, parental consent for purchases, and CNIL rules for under-15 accounts, including today's accounts.
5. DFA progress in Parliament and Council. Re-check at the 6-month review.
6. The C08 licence audit result, and Tebex Creator Agreement terms and real fees.
7. Wording of donation goals, so they do not read as paywalled content.

---

## 5. Method: recurring idea sourcing for one person plus agents

Weekly, half a day of owner time, batched per the owner's preference:
1. **Capture.** One backlog line per idea: "Job: when ___, I want ___. Mechanic. Expected dynamic. Feeling. Two Quantic Foundry motivations." Agents may expand lines but never add unvetted ideas. Current gaps to target are Story and Community.
2. **Three streams only.**
   - Players: a weekly 15-minute interview, a pinned "what annoyed you today" thread, and stall points from the mod's telemetry.
   - Competitors: a monthly scout run on a fixed template of mechanic, source, translation risk and confidence tag.
   - Internal: a quarterly two-day jam.
   - Add one manual Reddit pass. Agents cannot reach it.
3. **Filter in two passes.** The agent does ICE plus carry cost in hours per month. Kill an idea whose carry cost exceeds the weekly budget unless I = 5. The owner then checks it against his own rules: single path, no fallbacks, graph rules, no P2W.
4. **Greybox.** At most 2 hours, with commands and a test world. Ask one question: does a playtester smile within 10 minutes.
5. **Playtest.** Silently observe 3 players. Five exit questions. Results go to the owner in one batch.
6. **Ship behind a flag** with one metric, either participation or next-week return. Keep or kill after 3 weeks.
7. **Quarterly.** Run a Kano poll on the top 8 features once there are 20+ respondents. Re-run this synthesis with updated scores.

---

## 6. Draft GitHub issues, label `idea`, docs repo

### Top 10

**1. idea: First-hour success path, first Elevator delivery within 60 minutes**
Design the first hour so a new player completes one Space Elevator delivery on a selected milestone within 60 minutes, with a named human greeting and an optional veteran buddy.
Depends on the Elevator rework and the docs#99 tutorial. Metric: share of new players with one delivery in their first session.
Source: SYNTHESIS I12, chapter I s3 and s5.

**2. idea: Backup chain with scheduled restore game day**
Run save-off, flush, snapshot and offsite restic, plus a CronJob that restores into a scratch namespace, boots the pack, logs a bot in and fails loudly.
Record RTO and RPO each run. This backs the no-wipe promise before beta.
Source: SYNTHESIS E06, chapters E6 and G3.

**3. idea: Memory budget lab, explain the November worker death**
Reproduce RAM pressure on a test worker with the real pack at Guaranteed QoS and NMT on. Record whether the kernel OOM killer or kubelet eviction fires first.
Output: a limit formula for the pack, plus kubeReserved, systemReserved, eviction and PriorityClass settings in infra.
Source: SYNTHESIS G01, chapter G s1.

**4. idea: Earn-only crates policy and public drop odds**
Write down that crate keys and randomized rewards are never sold, and publish the drop odds of every crate on the site.
Keeps us clear of the Mojang all-ages gambling clause, the DFA proposal and JONUM.
Source: SYNTHESIS B07, chapters B and J.

**5. idea: Founders Monument for closed-beta players**
An in-world monument and a site page listing every closed-beta player, frozen when the beta ends. Later, "Founders of epoch N" plaques.
Recognition only, no gameplay effect.
Source: SYNTHESIS A03, chapter A, EVE monument precedent.

**6. idea: Launcher first-launch onboarding wizard**
On first launch: RAM check, account link, language choice and a 3-screen "what is Arffornia" in the Direction 6 style, all skippable.
Follows Riot one-click and the Steam Deck readability checklist.
Source: SYNTHESIS C09, chapters C and J.

**7. idea: Mod licence audit script and public mod list page**
Script the pack modlist against the Modrinth and CurseForge APIs and classify licences as permissive, ARR, non-commercial or unknown. Generate the public mod list page from it.
Answers whether any commercial offer is possible, and covers launcher attribution.
Source: SYNTHESIS C08, chapters C8 and F3.

**8. idea: Public cost ledger with server-wide donation goals**
A page showing monthly costs (power, domain, backups) and donations. Reaching a goal unlocks content for every player, never donor-only perks.
Fed by power measurement (G05). Explicitly allowed by the Mojang donation clause.
Source: SYNTHESIS B01, chapter B.

**9. idea: Crash doctor in the launcher**
Match crash reports and latest.log against known signatures: OOM, wrong Java, GPU driver, shaders, mod conflict. Show a one-line fix with a button.
Fall back to the existing Discord upload. Metric: crashes resolved without a support ping.
Source: SYNTHESIS C02, chapter C.

**10. idea: Weekly Orbital Directive, a community delivery goal**
A weekly authored goal on the Elevator as a separate target type that never completes milestones. The target scales to 7-day active players.
Success gives a server-wide buff and failure gives a story beat. Progress bar on the site and in game.
Source: SYNTHESIS A01, chapters A2 and I-1.

### Bold bets

**11. idea: The Tether, a server megaproject that changes the sky**
A multi-phase community build, such as a cable and orbital ring, where each completed phase permanently changes the shared world and opens content.
Public per-team progress page, Ishgard style. Start only after the Directive proves participation.
Source: SYNTHESIS I01, chapter I-2.

**12. idea: PC-aware performance profiles in the launcher**
Detect RAM, cores and GPU, then choose heap, GC, render distance and shaders. Report anonymous FPS buckets back to tune the rules, with a visible "reset to safe" option.
No known launcher does this. Needs beta telemetry first.
Source: SYNTHESIS C01, chapter C1.

**13. idea: Team charters and an inter-team contract board**
Each team picks a specialty with a small bonus. Elevator costs need several domains, so teams trade through an escrow contract board on the site and in game.
Blocked on the money decision (H05) and 3+ active teams.
Source: SYNTHESIS I04, chapter I-7.

**14. idea: Mirror Field, the heliostat pixel canvas**
The heliostat field doubles as a shared pixel display with a locked palette, team zones, a weekly archive and live view on the site.
Needs the report button and moderation before launch.
Source: SYNTHESIS A12, chapters A12 and I-12.

**15. idea: Telegraphed stress events, opt-in per team**
Announced solar flares or supply storms that cut throughput only, never destroy blocks. Mitigated by a Resilience research line.
Opt-in per team so newcomers and builders are not punished.
Source: SYNTHESIS I03, chapter I-6.

### Labs

**16. lab: Sleeping staging server with measured cold start**
Staging pack StatefulSet at 0 replicas behind mc-router with wake-hold and an asleep MOTD. Measure first-packet-to-joinable for the full pack, RAM freed, and wake storms from scanners.
Source: SYNTHESIS E01, chapter E1.

**17. lab: Spark-based MSPT exporter, SLOs and a public status page**
Expose Spark stats to Prometheus and add a synthetic login probe. SLOs: 99% login success and 95% of minutes with p99 MSPT under 50 ms, with burn-rate alerts.
Publish uptime and lag on the site.
Source: SYNTHESIS G02, chapter G2.

**18. lab: AOT cache, CRaC and CRIU on a modded NeoForge server**
Try the JDK 25 AOT cache, a CRaC checkpoint on Zulu and a CRIU container checkpoint. Document where class transformation and sockets break.
No prior art. Write it up either way.
Source: SYNTHESIS E03, chapters E3 and E7.

**19. lab: GC matrix on the real pack**
G1, generational ZGC and Shenandoah, JDK 21 vs 25, FerriteCore and ModernFix on or off, using scripted bots.
Measure p99 MSPT, GC pause p99, RSS vs heap and startup. Check ZGC's extra memory against the pod budget.
Source: SYNTHESIS E02, chapter E2.

**20. lab: Arffornia instance operator and friends-instance pilot**
A small Go controller with an `ArfforniaInstance` CRD that generates the StatefulSet, PVC, mc-router annotation and site webhook. Pilot two invite-only sleeping instances for a month.
Not a product. No paid offer.
Source: SYNTHESIS F01 and F02, chapter F.

### Reworks

**21. rework: Space Elevator and Crafter onto the machine framework**
Elevator as a multiblock with a tokenised MachineScreen-style GUI, a requirement list with progress, a client-side delivery effect, and state from ProgressionModel instead of a cached HTTP DTO.
Merge CrafterScreen into MachineScreen. Existing gametests guard it.
Source: SYNTHESIS H02, chapter H C2.

**22. rework: Verify the viewer switch, then delete the legacy Stages stack**
Confirm the production value of PROGRESSION_VIEWER and check access logs for legacy `/api` stage routes. Then delete StagesController, stages.js, stages.css, StagesService and StagesRepository.
`/stages` becomes a permanent redirect.
Source: SYNTHESIS H01, chapter H C1, correction of 2026-11-30.

**23. rework: Remove the float shop currency for beta**
Drop `users.money`, the 500 starting grant and the legacy shop pages. Rewards stay on crates, achievements and the daily bucket.
Revisit an integer, ledgered currency only if contracts (I04) are approved. Needs owner sign-off on docs#33.
Source: SYNTHESIS H05, chapter H C5.

**24. rework: Shared tokens, then launcher renderer tests, then front-end (#89)**
Generate one tokens file for Website, Keycloak, Launcher and the mod's Java constants. Add component tests for Home, Settings, Shaders and Podium.
Then redo the launcher pages with before and after screenshots.
Source: SYNTHESIS H10, H09 and H03, chapter H.

**25. rework: Inventory and retire the KubeJS legacy layer**
List what each of the 15 scripts and about 300 datapack JSONs do. Port the needed ones to the recipe pack and delete the rest.
The generated graph (docs#69) becomes the only source of recipe gating. Proven-completable check before merge.
Source: SYNTHESIS H07, chapter H C7.
