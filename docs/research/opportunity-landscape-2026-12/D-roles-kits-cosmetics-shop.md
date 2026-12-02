# Chapter D: Roles, permissions, kits, cosmetics, shop

Research date: 2026-12-02. Confidence tags: [HIGH] primary source, [MED] secondary, [LOW] inferred or unverified.
Scores are 1-5. Impact: higher is better. Effort and risk: higher is worse. Originality: higher is rarer.

## 1. Findings

### 1.1 Ranks, permissions, staff tooling
- LuckPerms web editor: sessions are started by a command on the server and can be scoped to all groups, selected groups, selected users, or users with a given permission. Contexts can be edited there. [HIGH] [web editor wiki](https://deploy-preview-465--luckperms.netlify.app/wiki/Web-Editor)
- LuckPerms action log: a third-party GUI plugin states its edits show up in `/lp log`. I did not verify this in the official wiki, and the official LuckPerms Tracks page fetch returned no content. Tracks and contexts behaviour is from general knowledge [LOW]. [MED] [LuckpermsGUI](https://modrinth.com/mod/luckpermsgui)
- Rank structure advice from community sources: keep donor tiers to about 3, more than 5 looks like overpriced micro-tiers. Every paid rank should have a free way to earn it. Staff ranks are kept apart from purchasable ones. All forum-level sources. [LOW-MED] [Sponge forum](https://forums.spongepowered.org/t/some-questions-about-server-donation-ranks/6336), [Hypixel ranks explainer](https://sportskeeda.com/minecraft/ranks-minecraft-hypixel-server-explained), [RetroMC](https://wiki.retromc.org/Ranks)
- Web-managed roles (website to LuckPerms, Keycloak roles to groups) were not found as an off-the-shelf pattern. Searched "web-managed roles". LuckPerms has a REST/API and a messaging service, but that is from general knowledge [LOW].

### 1.2 Moderation
- LibertyBans and LiteBans both run on Velocity. LibertyBans on 1.19+ needs SignedVelocity for mutes to work. Appeals, web dashboard and Discord webhooks exist in third-party plugins such as FluxBans, mbans and PhantomBans, with import from LiteBans, AdvancedBan and LibertyBans. Those are vendor claims. Keycloak-aware appeals: Not found. [MED] [LibertyBans](https://github.com/a248/libertybans), [FluxBans](https://modrinth.com/plugin/fluxbans), [mbans](https://modrinth.com/plugin/mbans)
- Discord integration on NeoForge 1.21.1: DiscordBridge (webhook, whitelist from Discord role, /verify), NexusBridge (chat sync, ban/mute, verification, LuckPerms and MariaDB, UUID to Discord ID table), Simple Discord Chat Bridge. [MED] [DiscordBridge](https://www.curseforge.com/minecraft/mc-mods/discordbridge), [NexusBridge](https://modrinth.com/mod/nexusbridge), [Simple Discord Chat Bridge](https://modrinth.com/mod/simple-discord-chat-bridge)
- Proxy-level punishments cover all backend servers, which suits Velocity, but modded backends need the proxy plugin to see forge/neoforge chat events. Not verified.

### 1.3 Anti-grief and rollback on NeoForge 1.21
- FTB Chunks: config moved to FTB Library system. FTB Ranks and LuckPerms integration needs FTB XMod Compat since 1902.4.0. A 1.20.1 report shows `ftbchunks.max_force_loaded` can be overridden by FTB Ranks. Exact 1.21.1 permission keys: Not found, check the generated config. [MED] [CurseForge file page](https://www.curseforge.com/minecraft/mc-mods/ftb-chunks-forge/files/8265333), [issue 1297](https://github.com/FTBTeam/FTB-Mods-Issues/issues/1297)
- BuyClaimChunks Continued: extra claim slots purchased with items, works with FTB Chunks 2101.1.20 and later. [MED] search result, [SG-XClaims](https://www.curseforge.com/minecraft/mc-mods/sg-xclaims) is a related add-on.
- Ledger: Fabric and Quilt only, so it is not an option for NeoForge. It does offer inspection and rollback by moderators with filters. [HIGH] [Ledger on Modrinth](https://modrinth.com/mod/ledger)
- CoreProtectNeo: NeoForge 21.1 or later, Minecraft 1.21.1 to 1.21.11. Logs block place and break, interactions, container slots and player inventory changes, SQLite storage, `/co i` inspector, admin rollback of blocks, areas, inventories. About 10.5K downloads, last updated about four months before 2026-12-02, licence All Rights Reserved. No permission plugin integration mentioned (admin only, OP level 2 for near). [HIGH] [CoreProtectNeo](https://modrinth.com/mod/coreprotectneo)
- Alternatives found by search only: CervLogger, EvoProtect, NeoProtect, Logbook (reviewed rollback, does not restore inventories, block entities or storage networks), GriefLogger with GLRA addon. Not checked individually. [LOW] [CervLogger](https://modrinth.com/mod/cervlogger), [EvoProtect](https://www.modpackindex.com/mod/122993/evoprotect), [Logbook](https://www.curseforge.com/minecraft/mc-mods/logbook), [GLRA](https://modrinth.com/mod/glra)
- Prism (the NeoForge logger, not the launcher): not found. Searched.
- Rollback in a modded pack has limits. Machines, storage networks and chunk-loaded automation hold state that block rollbacks cannot restore (Logbook states this). A rollback tool should be paired with regular world backups. [MED]

### 1.4 Kits
- FTB Essentials NeoForge 1.21.1: kit permission nodes can be granted to normal players. Latest listed build 2101.1.9 uploaded 2026-02-11. Cooldown or one-time kit support: Not found. [MED] [FTB Essentials file](https://www.curseforge.com/minecraft/mc-mods/ftb-essentials/files/7608733)
- NeoEssentials NeoForge 1.21.1: kits with a cooldown set at creation, usage tracking. v1.0.2.2 dated 2025-11-10 [STALE if no newer build, over 12 months not yet]. [MED] [NeoEssentials](https://modrinth.com/mod/neoessentials)
- How good servers avoid devaluing progression with kits: no source found. Design principles below are reasoning [LOW].

### 1.5 Cosmetics
- Mojang commercial usage guidelines (update dated April 2020, so stale as a news item but they are the current text unless revised): purchases must not give a competitive gameplay advantage or degrade other players' experience. The requirement that sales cover operating costs was removed. Mojang may judge any monetisation against its brand and withdraw permissions without notice. The fetch of the primary page timed out twice, so the full text and the exact definition of competitive advantage were not read. [MED] [Mojang article](https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated), [EULA](https://minecraft.net/eula), [Sportskeeda summary](https://www.sportskeeda.com/esports/minecraft-commercial-usage-guidelines-updated). Check the live page before launching a real money shop.
- Figura: client mod, NeoForge 1.21.x builds listed. Avatars are uploaded and downloaded through Mojang login, offline-mode servers cannot use it. Official licence is non-commercial. An Ely.by variant exists for Fabric only. [MED] [Figura GitHub](https://github.com/FiguraMC/Figura), [CurseForge](https://curseforge.com/minecraft/mc-mods/figura)
- Emotecraft: loaders include NeoForge, listed for 1.21.1 and 1.21.4 to 1.21.11, client and server. Without the mod, players can connect to vanilla servers but the mod is inactive. [HIGH] [Emotecraft on Modrinth](https://modrinth.com/mod/emotecraft)
- Customizable Player Models: NeoForge 1.21.1 listed. Models are stored in the skin or a GitHub Gist. Server requirement not stated. [MED] [CPM](https://www.curseforge.com/minecraft/mc-mods/custom-player-models)
- CosmeticsLite: NeoForge 1.21.1 pets, hats and capes, server-side SavedData in later releases. Piscosmetics: custom cosmetics in Accessories slots. Creator Capes: server owners can add capes without a resource pack. Custom Capes: client-only, other players need the mod. Maintenance and licences not checked. [LOW-MED] [CosmeticsLite](https://www.curseforge.com/minecraft/mc-mods/cosmeticslite-neoforge-1-21-1), [Piscosmetics](https://modrinth.com/mod/piscosmetics), [Creator Capes](https://www.curseforge.com/minecraft/mc-mods/creatorcapes), [Custom Capes](https://www.curseforge.com/minecraft/mc-mods/custom-capes)
- Cosmetica (NeoForge 1.21.1 build 2.0.x exists) is a cosmetics service mod. Not studied. [LOW] [Cosmetica](https://modrinth.com/mod/cosmetica/version/2.0.0-1.21.1-neoforged)
- Hat, pet and trail cosmetics fit naturally as pack-shipped custom items and Accessories slots because everyone has the same pack, which avoids the "other players must have the mod" problem. Inference [LOW].

### 1.6 Shop and economy
- Tebex: acts as merchant of record, handles VAT in the EU and chargebacks per its own marketing. Minecraft plugin delivers on next login. Webhooks must be configured and validated. Read the Creator Agreement for the real terms. All vendor material. [MED] [Tebex VAT docs](https://docs.tebex.io/creators/tebex-checkout/vat/information-for-accountants), [setup](https://docs.tebex.io/store/initial-setup), [store protection](https://www.tebex.io/store-protection)
- Tebex fees: Not found in what I fetched. Searched.
- In-game currency and market mods on NeoForge 1.21.1: Lightman's Currency with Shoppers addon (NPC buyers), Create: Auction House (spur currency, needs Modern GUI client mod), Numismatics Treasury (banking, shops, global auction), Universal Shop (shop and `/ah`). Support status of each not verified. [LOW-MED] [Lightman's Currency](https://modrinth.com/mod/lightmans-currency), [Create: Auction House](https://www.curseforge.com/minecraft/mc-mods/create-auction-house), [Numismatics Treasury](https://www.curseforge.com/minecraft/mc-mods/numismatics-treasury), [Universal Shop](https://www.curseforge.com/minecraft/mc-mods/universal-shop/files/8251232)
- Inflation: sources agree faucets must be paired with sinks. Sinks named: transaction and land taxes, repair costs, warp fees, auction listing fees, cosmetics. Admin shops with unlimited funds are a main source of inflation. Servers often reset as last resort. Sources are SEO blogs. An arXiv paper reports a tax did not noticeably change trade volume and an item sink raised luxury prices, game not identified from the snippet. [LOW-MED] [mc-mod.net inflation](https://www.mc-mod.net/how-inflation-happens-in-minecraft-server-economies/), [taxation](https://www.mc-mod.net/creating-economy-balancing-taxation-systems/), [arXiv 2210.07970](https://arxiv.org/pdf/2210.07970.pdf)

## 2. Ideas for Arffornia

1. **Roles as a single source of truth in Keycloak.** Keycloak realm roles (player, supporter, helper, moderator, admin) sync to LuckPerms groups on join through a small Velocity or backend hook, and to Discord roles. Staff promotions happen once on the website with an audit trail, and LuckPerms contexts handle per-server differences. The `/lp log` and Keycloak admin events together form the audit log. No existing plugin was found for this, so it is custom work. Impact 4, effort 3, risk 2, originality 4.

2. **Moderation hub on the website.** Proxy plugin (LibertyBans or LiteBans) plus a website view for sanctions history per player, a report form with screenshot attachment, appeals that open from the profile with a staff queue, and Discord webhook notices. Inspiration: FluxBans and mbans features, built on your own accounts instead. Impact 4, effort 4, risk 2, originality 3.

3. **Rollback stack: CoreProtectNeo plus nightly backups.** Start with CoreProtectNeo for block and container rollbacks and keep the Kubernetes volume snapshots for what it cannot restore (automation state). Pair with FTB Chunks claim limits driven by stage or rank. Check licence (All Rights Reserved) and the 10.5K user base for maturity before relying on it. Impact 4, effort 2, risk 3, originality 2.

4. **Progression-linked claim slots.** Claim and force-load limits grow with milestones, not money, using FTB Ranks or FTB XMod Compat permissions. Buying slots with items (BuyClaimChunks idea) is an optional sink. This ties anti-grief tooling to the core progression loop. Impact 4, effort 3, risk 2, originality 4. Verify the 1.21.1 permission keys first.

5. **Kits that respect the stage graph.** One-time starter kit, then a daily or weekly kit whose contents are gated by the player's current global stage and that only contain items from already unlocked stages. A kit can accelerate access to a known tier but never skip a milestone. Daily keys on the website already exist, so kit claims can be a crate reward rather than a separate system. NeoEssentials supports cooldowns, FTB Essentials supports permission-gated kits. Impact 4, effort 2, risk 2, originality 3. The anti-devaluation rules here are my design reasoning, not a sourced practice.

6. **Cosmetics shipped in the pack, sold on the website.** Capes, hats, pets, trails and emotes are items or Accessories slots in the common pack, unlocked by an entitlement stored in the account. Everyone sees them without installing extra mods, the shop sells only visual items, and Mojang's no-competitive-advantage rule is respected. Pair with Emotecraft for emotes and CPM or CosmeticsLite for models after checking server requirements. Impact 5, effort 4, risk 2, originality 3.

7. **Achievement-earned cosmetics.** Every sold cosmetic also has an earnable twin (badge, podium rank, milestone). That follows the community rule that every paid rank needs a free route and keeps the website's badge system central. Impact 4, effort 2, risk 1, originality 3.

8. **Two currencies with a clear boundary.** In-game currency for gameplay items and cosmetics, real money only for cosmetics and cosmetic crates. No real-money conversion into in-game currency. Tebex handles EU VAT and chargebacks as merchant of record per its marketing. Confirm fees and terms before choosing. Avoid paid random crates until Mojang's live guidelines are read in full. Impact 4, effort 3, risk 4, originality 2.

9. **Economy with planned sinks and a dashboard.** No infinite admin shop buy-back. Set sinks from day one: listing fee and tax on the auction, claim upkeep, repair and warp costs, cosmetic purchases. Export money supply and per-source faucet counts to Grafana so inflation is visible, since homelab Kubernetes already exists. Pick one market mod (Numismatics Treasury, Lightman's Currency or Universal Shop) after a test. Impact 4, effort 3, risk 3, originality 4.

10. **Sold-out-free supporter tier.** At most three supporter tiers, cosmetic only, with the staff ladder fully separate from anything purchasable. Matches community guidance in the sources above. Impact 3, effort 1, risk 1, originality 1.

## 3. Not verified
- Primary Mojang guidelines text and exact definition of competitive advantage (fetch timed out twice).
- LuckPerms official documentation on tracks, contexts and action log (fetch returned nothing).
- FTB Chunks 1.21.1 claim permission keys and numeric config names.
- Kit cooldown or one-time features in FTB Essentials.
- Tebex fee percentages and Creator Agreement details.
- Whether LibertyBans and LiteBans see NeoForge chat events and whether any of the appeal plugins fit a modded stack.
- Maintenance status of CosmeticsLite, Piscosmetics, Creator Capes, Cosmetica, Lightman's Currency NeoForge build.
- Any NeoForge "Prism" logger, how top servers like Hypixel or Wynncraft structure staff tooling, kit anti-devaluation practices.

## Sources (accessed 2026-12-02)
- https://deploy-preview-465--luckperms.netlify.app/wiki/Web-Editor
- https://modrinth.com/mod/luckpermsgui
- https://forums.spongepowered.org/t/some-questions-about-server-donation-ranks/6336
- https://sportskeeda.com/minecraft/ranks-minecraft-hypixel-server-explained
- https://wiki.retromc.org/Ranks
- https://github.com/a248/libertybans
- https://modrinth.com/plugin/fluxbans
- https://modrinth.com/plugin/mbans
- https://www.curseforge.com/minecraft/mc-mods/discordbridge
- https://modrinth.com/mod/nexusbridge
- https://modrinth.com/mod/simple-discord-chat-bridge
- https://www.curseforge.com/minecraft/mc-mods/ftb-chunks-forge/files/8265333
- https://github.com/FTBTeam/FTB-Mods-Issues/issues/1297
- https://www.curseforge.com/minecraft/mc-mods/sg-xclaims
- https://modrinth.com/mod/ledger
- https://modrinth.com/mod/coreprotectneo
- https://modrinth.com/mod/cervlogger
- https://www.modpackindex.com/mod/122993/evoprotect
- https://www.curseforge.com/minecraft/mc-mods/logbook
- https://modrinth.com/mod/glra
- https://www.curseforge.com/minecraft/mc-mods/ftb-essentials/files/7608733
- https://modrinth.com/mod/neoessentials
- https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated
- https://minecraft.net/eula
- https://www.sportskeeda.com/esports/minecraft-commercial-usage-guidelines-updated
- https://github.com/FiguraMC/Figura
- https://curseforge.com/minecraft/mc-mods/figura
- https://modrinth.com/mod/emotecraft
- https://www.curseforge.com/minecraft/mc-mods/custom-player-models
- https://www.curseforge.com/minecraft/mc-mods/cosmeticslite-neoforge-1-21-1
- https://modrinth.com/mod/piscosmetics
- https://www.curseforge.com/minecraft/mc-mods/creatorcapes
- https://www.curseforge.com/minecraft/mc-mods/custom-capes
- https://modrinth.com/mod/cosmetica/version/2.0.0-1.21.1-neoforged
- https://docs.tebex.io/creators/tebex-checkout/vat/information-for-accountants
- https://docs.tebex.io/store/initial-setup
- https://www.tebex.io/store-protection
- https://modrinth.com/mod/lightmans-currency
- https://www.curseforge.com/minecraft/mc-mods/create-auction-house
- https://www.curseforge.com/minecraft/mc-mods/numismatics-treasury
- https://www.curseforge.com/minecraft/mc-mods/universal-shop/files/8251232
- https://www.mc-mod.net/how-inflation-happens-in-minecraft-server-economies/
- https://www.mc-mod.net/creating-economy-balancing-taxation-systems/
- https://arxiv.org/pdf/2210.07970.pdf
