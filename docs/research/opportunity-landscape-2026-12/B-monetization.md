# Chapter B: Respectful monetization

Research date: 2026-12-02. Tags: [HIGH] primary, [MED] secondary, [LOW] inferred or unverified. This is research, not legal advice. French and EU consumer law (withdrawal right on digital goods, VAT, association or micro-enterprise status, loot box rules) was not researched: Not found / not verified.

## 1. Hard constraints: Mojang texts

### 1.1 What was fetched
- Minecraft Usage Guidelines page, fetched live 2026-12-02 (page footer reads 2026). https://www.minecraft.net/en-us/usage-guidelines [HIGH]
- Minecraft EULA, fetched live 2026-12-02. https://www.minecraft.net/en-us/eula [HIGH]
- Mojang announcement "Commercial usage guidelines updated", published 4/17/20 [STALE - 2020-04-17, but it explains the intent of the current rule]. https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated [HIGH]

The page I fetched does not contain a separate written definition of "competitive gameplay advantage", although the 2020 announcement says the update "provides a clear definition". The only operative wording is in the bullet below. This is a gap: ask Mojang or interpret conservatively.

### 1.2 Verbatim: Servers and hosting section (Usage Guidelines)
> "You may host a server for Minecraft. You may even charge for access to the server as long as you follow the guidelines in this section. By 'server,' we mean a single connecting address or IP number."

Access to your server:
> "Must only be granted to users who have a genuine paid-for version of Minecraft"
> "Can't be limited to or controlled, directly or indirectly, by a player owning or having access to out-of-game content, products, or services"

You may make money by:
> "Charging for access to your server, provided that: The cost to access the server is the same for everyone; Everyone who pays to access the server has access to all the mods you chose to enable on your server (except in the case of mods and other admin tool reserved for server administrators); Own or control the server and continue to do so for the whole time that you charge for access to it"
> "Asking for donations, so long as you don't offer the donor something that only they can use However, you may offer all players server wide rewards if donation goals are met."
> "Selling entitlements that affect gameplay provided they don't ruin other players' experience or give a competitive advantage in the game"
> "Selling cosmetics, except for capes or anything that attempts to visually act like the feature of a Minecraft player cape"
> "Providing in-game display and video advertising that: Doesn't hurt gameplay or give some players any competitive advantage..."
> "Selling and using in-game virtual currencies as long as they: Have no real-world value and can't be cashed out, used, transferred across other servers, or converted into any other real-world currency; Don't give the impression that the in-game currency is from or affiliated with Mojang; Don't look like or have a name like Minecoins or any other virtual currency"

Regardless of how you monetize, you may only do so if:
> "All servers, entitlements, and advertising are suitable for audiences of all ages (for example, gambling, pornography, violence, terrorism, explicit lyrics, or other unsafe/mature content) and they don't harm the Minecraft brand"
> "You make it clear that you are responsible for all end user data privacy and protection requirements"
> "You don't hide or alter any of the dialogs or prompts that are part of Minecraft (this includes the End User License Agreement (EULA)...)"
> "You provide any user who gives you real-world currency an online payment and purchase history for purchases made with that currency"
> "You provide information to users on all the content and pricing applicable to your server before a person joins, signs up, or signs in"
> "You require any social influencers ... promoting your server to disclose their relationship with you and follow the guidelines published by the U.S. Federal Trade Commission"
> "We reserve the right to decide if the way you are monetizing your server is consistent with our brand. In short, don't do evil things to players and you should be fine."

Essential guidelines also require a disclaimer: "NOT AN OFFICIAL MINECRAFT [PRODUCT/SERVICE/EVENT/etc.]. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT" and that you state who is responsible and "Whom to contact about the product, service, or any related purchases and the contact method (chat and forum links are not acceptable methods)".

### 1.3 Verbatim: mods and modded versions
Usage Guidelines: you may distribute a mod if "You distribute the mod only and not a modded version of Minecraft", "The mod doesn't create a play-to-earn function where players earn real-world or out-of-game currency or in-game currency that can be cashed out for real-world currency", and "The mod cannot be used to directly or indirectly verify whether a player owns or has access to out-of-game content, products, or services that affect in-game features and functions" (NFT example given).

EULA: "You may not distribute any Modded Versions of our game or software" and "Do not distribute or make commercial use of anything we've made without our permission." The Usage Guidelines are "extra permissions" that "we reserve the right to change ... or withdraw ... at any time without notice." [HIGH]

### 1.4 Reading for Arffornia
- Allowed: cosmetics (not capes), donations with server-wide goal unlocks, in-game virtual currency with no cash-out, advertising that does not give advantage, and gameplay entitlements only if no competitive advantage and no harm to others.
- Trap 1: the donation clause says donors may not get something only they can use. A "donor tier with perks" is therefore safest structured as a cosmetic purchase, not a donation reward [LOW, my reading].
- Trap 2: the "out-of-game content" clause. Cosmetics unlocked on the website are fine as server purchases, but gating gameplay on external content (a Patreon role, a Discord role checked in game to unlock features) is the pattern Mojang calls out. Supporter badges purely cosmetic are lower risk [LOW, my reading].
- Trap 3: gambling. Paid randomized crates are the main exposure. Sportskeeda and The Nerd Stash reported in 2023 that loot crates are now regarded as gambling for servers [STALE - 2023, MED]. A Mojang feedback post titled "Remove Lootbox Purchases Mechanics from Featured Servers" exists, only its title was seen [LOW]. https://feedback.minecraft.net/hc/en-us/community/posts/46414112563981-Remove-Lootbox-Purchases-Mechanics-from-Featured-Servers. Advice: earn-only keys, never sell randomized rewards.
- Trap 4: if you charge for access, price must be the same for all and everyone must get all enabled mods. A paid "early access" tier conflicts unless it is the same for all.
- Trap 5: the custom Electron launcher must not redistribute a modified client. Shipping mods only (downloaded from the packs) is the permitted model; shipping a patched Minecraft client is not.

## 2. Mod and platform rules for modded servers

| Item | Finding | Confidence |
|---|---|---|
| Create | Code MIT. `src/main/resources/assets/` All Rights Reserved. Do not reuse Create art in paid cosmetics | HIGH, https://github.com/Creators-of-Create/Create (LICENSE.md) |
| Botania | "Non-Monetary Clause": may not charge for or restrict the distribution behind a paywall, but "Charging for ingame goods such as mod items or cosmetic features on a server does not count as distribution and falls purely under the Mojang Terms of Service" | HIGH, https://github.com/VazkiiMods/Botania (LICENSE.txt) |
| Mekanism | MIT | HIGH (GitHub API license field) https://github.com/mekanism/Mekanism |
| Applied Energistics 2 | LGPL-3 with additional permissions, assets may carry other terms | MED https://github.com/AppliedEnergistics/Applied-Energistics-2 |
| FTB Quests, FTB Teams | No license file in repo root, README only | HIGH on fact. Ask FTB before bundling or forking |
| Modrinth Rewards | Ad revenue split 75% creators and 25% Modrinth, page last modified Feb 20, 2025. Modpack downloads count equally with project downloads [STALE - 2025-02-20]. An older announcement stated modpacks split 80% to dependencies and 20% to the pack author (2022, STALE) and a September 2024 post reduced the earlier 90/10 figure | HIGH/MED. https://modrinth.com/legal/cmp-info and https://modrinth.com/news/article/becoming-sustainable |
| Modrinth pack inclusion | Permission to include a mod comes from the author or the mod's page; pack author is responsible for license compliance | MED https://modrinth.com/news/article/modpack-changes |
| CurseForge Servers (beta) | Announced 2026-09-08. 20% of net income goes through Rewards to the modpack and the mods inside it, automatic from day one. Tiers Iron, Gold, Diamond, prices not in text. Creator backlash 2026-09-17: the 20% is shared across all mods in a 200 to 300 mod pack, existing partner-host deals (about 20% in some, per one creator) may be bypassed, no opt-out yet | HIGH for announcement, MED for the backlash article. https://blog.curseforge.com/the-easiest-way-to-play-modded-minecraft-with-your-friends-curseforge-servers-are-here/ and https://gaminghq.eu/2026/09/17/curseforge-servers-minecraft-modpack-creator-backlash/ |
| CurseForge hosting affiliate | 65% of first month's hosting revenue as reward points per server bought through your link [LOW, search summary, not opened] | LOW |

Practical consequence: a modded server that sells only original cosmetics and takes donations does not distribute mods for money, so it is compatible with Botania's explicit carve-out and MIT mods. The risk is selling anything that embeds a third party's art or model (All Rights Reserved assets). Pixelmon and Cobblemon licence terms on monetization: Not found.

## 3. Models seen in practice

| Model | Evidence | Perceived fairness |
|---|---|---|
| Tebex store | Standard platform fee 5% (15% for FiveM), gateway 2.49% for PayPal and cards, creator codes add 1% [MED, docs.tebex.io, Minecraft rate not stated] https://docs.tebex.io/creators/pricing-overview/tebex-fees-and-billing-overview/tebex-platform-fee-explained | Neutral tool |
| Cosmetics and ranks | Hosting blog argues cosmetic monetization is the fair line [LOW, vendor] https://ggservers.com/blog/are-minecraft-servers-too-focused-on-monetization-now/. Minecraft's own feedback forum has a request for a partner program banning pay-to-win while allowing cosmetics [MED] https://feedback.minecraft.net/hc/en-us/community/posts/44447643181325-Minecraft-Partner-Program-for-Servers | Fair |
| Supporter ranks with convenience | Wynncraft ranks include loaned ability points, queue priority and extra slots [MED] https://wynncraft.wiki.gg/wiki/Rank. MCC Island ranks give remote queueing and Fusion Forge slots [MED] https://support.mccisland.net/Ranks-and-how-to-get-them-d9756a08708e43708358cd1c7fe2424d | Mixed, convenience creep is the slippery slope |
| Battle pass | MCC Island premium pass bought with Gems or on web store, with extra exclusive items on web store [MED fan wiki] https://mccisland.wiki/Battle_Pass. Critics tie seasonal passes to FOMO and burnout in Destiny 2 [MED] https://pcgamer.com/for-many-destiny-2-players-season-of-the-plunder-was-a-season-of-burnout-and-its-only-going-to-get-worse | Fair if rewards stay earnable and no XP is sold |
| Donations | Allowed with server-wide goal unlocks. Some servers publish income and expenses by hand (Google Doc), split costs 65 percent owner and 35 percent community in one modded network, or promise to cover any shortfall [LOW, donation pages] https://draconia-store.tebex.io/ | Fair, best with transparency |
| Hall of Fame instead of perks | A Sponge forum thread: one server ran 3 years with no donor perks, relying on a Hall of Fame [LOW, old] https://forums.spongepowered.org/t/some-questions-about-server-donation-ranks/6336 | Fair |
| Anarchy server ranks | 6b6t says ranks mostly give cosmetics and it is not profit-making; voting is the free alternative [LOW] https://blog.6b6t.org/the-only-way-to-get-prime-rank/ | Fair |
| Hosting affiliate and partner programs | BisectHosting partner program, WiseHosting, CreeperHost, Nodecraft Support-A-Creator (buyers enter a creator code for a first-month discount), Wabbanode 15% self-serve, SurvivalServers 10% (15% creator tier with free server), ScalaCube 50% of each sale, BoxToPlay with FR/EN/ES banners [MED, vendor pages, not verified current] https://www.bisecthosting.com/partners.php and https://nodecraft.com/blog/company-updates/announcing-nodecrafts-support-a-creator-program and https://scalacube.com/blog/company/earn-money-through-minecraft-server-hosting-affiliate-sales and https://www.boxtoplay.com/en-cl/partners | Fair if disclosed |
| Minecraft Marketplace | Widely reported 70/30 split, closed partner program, not published officially [LOW] https://www.minecraft.net/en-us/partner | Not applicable to Java servers |
| Paid priority queue | Used by 2b2t [LOW] https://blog.6b6t.org/2b2t-queue/ | Contested and grey for EULA |
| Paid randomized crates | Gambling risk per 2023 coverage [STALE - 2023, MED] | Predatory by default |

Community sentiment caveat: the Reddit threads that would best measure sentiment could not be accessed. The consistent pattern in what could be read is that pay-to-win and exclusive donor power are the objection, cosmetics are the accepted line, and a Mojang statement on "don't do evil things to players" frames the rest.

## 4. Rough economics

All numbers below are vendor or blog estimates, not audited data. [LOW]
- Small hobby servers: $0 to $50 per month; 20 to 50 peak players: $50 to $200 per month against $10 to $30 hosting. 100 to 300 peak players: $500 to $2,000 per month, another source says $200 to $1,000. Large networks: $5,000 to $50,000+. https://www.namehero.com/gaming-blog/how-to-monetize-your-minecraft-server-with-tebex/ and https://mineguard.pro/en/blog/how-to-monetize-minecraft-server
- Costs: managed hosting $5 to $200+ per month; a dedicated box for a complex modded project $55 to $200 per month per one server's GoFundMe; DDoS protection $10 to $30; premium plugins $5 to $30 each; custom development $50 to $500+. https://www.gofundme.com/f/high-caliber-server-hosting
- Platform take: Tebex 5% plus gateway 2.49%; Patreon 10% standard for new creators after 2025-08-04, plus processing; Ko-fi 0% on tips and 5% on memberships and shop on the free tier, Gold $12 per month removes the fee [MED, secondary summaries, Patreon page itself returned 403] https://support.patreon.com/hc/en-us/articles/36426991446797 and https://more.ko-fi.com/patreon-alternative
- Large-scale reference: Hypixel is the outlier, with 38.7M unique players [STALE - 2025-07-29]. It is not a model for a 50-player server.
- For a homelab-hosted project the hard costs are electricity, bandwidth, domain and backups, so a transparent "monthly cost" page can be tiny, which is itself a trust asset. Real figures: Not found, need Arffornia's own bill.
- What makes players support (evidence is thin): cosmetics that show effort or identity, a transparent ledger, shared goals that unlock for everyone, no gameplay power, and recognition (Hall of Fame). [LOW]
- Not found: audited revenue of any small or medium modded server, and Reddit threads with real numbers.

## Ideas for Arffornia (monetization designs)

Scores 1 to 5. Impact, Effort (5 = heavy), Risk (5 = risky), Originality.

1. **Cost Ledger and Community Goals.** A public page showing monthly costs (power, domain, backups, dev tools) and donation income. When a goal is met every player gets a server-wide unlock such as a new cosmetic event, a new decorative block set, or a themed season. No donor-only items. EULA: explicitly allowed by the "server wide rewards if donation goals are met" clause. Pros: trust, zero P2W risk, almost free to build. Cons: unlocks must be content that was going to be built anyway or goals feel like paywalling content. Impact 3, Effort 2, Risk 1, Originality 3.
2. **Original cosmetic store.** A Tebex or custom website store selling only Arffornia-original cosmetics: armor skins via resource pack, trails, pets, chat badges, machine skins for assembly-chain blocks, profile frames on the website. EULA: permitted ("Selling cosmetics, except capes"), no Minecraft cape lookalikes, no reuse of All Rights Reserved mod assets, purchase history required, pricing visible before joining. Pros: the standard fair model, machine skins fit the factory theme. Cons: asset production burden, and the resource pack must stay lightweight. Impact 4, Effort 4, Risk 2, Originality 3.
3. **Founder and Supporter recognition.** A permanent monument and badge for beta players and early supporters, website profile flair and podium frames, no gameplay content. EULA: purely cosmetic and recognition, safest tier. Pros: costs nearly nothing, strong identity value. Cons: limited revenue. Combine with #1. Impact 3, Effort 1, Risk 1, Originality 3.
4. **Low-FOMO Season Pass.** Free track plus a premium cosmetic track fed by achievements and daily activity, with rewards from past seasons obtainable later via a catch-up track. Never sell XP, skips or production boosts. EULA: cosmetic only is permitted. A pass that sells progression skips is "entitlements that affect gameplay" and likely a competitive advantage. Pros: predictable recurring revenue, matches the achievements system. Cons: season content cadence is a constant cost, FOMO criticism if poorly designed. Impact 4, Effort 4, Risk 3, Originality 2.
5. **Hosting partnership for private pack servers.** Publish the pack and server files and refer friends who want a private instance to a hosting partner with an affiliate or creator code (BisectHosting, Nodecraft, BoxToPlay with French marketing material). Disclose the relationship. EULA: no sale of Minecraft items. Influencer and partner disclosures per FTC are required for those promoting the server. Pros: aligned with players' needs, revenue scales with pack popularity. Cons: only matters once the pack is public, mod licence compliance for redistribution, and hosting terms change. Impact 3, Effort 2, Risk 2, Originality 2.
6. **Creator code program.** Streamers and YouTubers get a code, and players using it get a small cosmetic and the creator a share of store revenue, as Nodecraft does for hosting. Mandatory disclosure of the relationship. Pros: grows a small server cheaply. Cons: an extra 1% Tebex fee on creator codes per docs, admin overhead, and brand risk. Impact 3, Effort 3, Risk 3, Originality 2.
7. **Earn-only crates with cosmetic prizes.** Keep crates and daily keys free-to-earn only, never sell keys or randomised items, and publish drop odds. Optionally sell individual cosmetics directly instead of in crates. EULA: removes the gambling exposure that Mojang names in the "all ages" clause. Pros: avoids the most predatory pattern and legal grey areas. Cons: lower revenue than keys. Impact 2, Effort 1, Risk 1, Originality 2.
8. **Pack public release with Modrinth or CurseForge rewards.** Publish the pack on Modrinth to earn from ad rewards (75/25 split as of Feb 2025). EULA: not applicable to server sales, but you must hold permission for every mod and comply with each licence, and ARR mods may forbid inclusion without permission. Pros: passive and aligned with distribution. Cons: very small revenue for a niche pack, heavy permission audit, and the custom launcher splits your audience. Impact 1, Effort 3, Risk 3, Originality 1.

Rejected for Arffornia: paid access or paid early access (must be same price for all and all mods accessible), paid queue skip (access entitlement in a grey zone), sold production boosts or chain speedups (competitive advantage), paid randomized keys, and any Patreon or Discord role gating gameplay (out-of-game content clause).

## Sources (accessed 2026-12-02)

- https://www.minecraft.net/en-us/usage-guidelines
- https://www.minecraft.net/en-us/eula
- https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated
- https://feedback.minecraft.net/hc/en-us/community/posts/46414112563981-Remove-Lootbox-Purchases-Mechanics-from-Featured-Servers (search result title only; direct fetch failed)
- https://feedback.minecraft.net/hc/en-us/community/posts/44447643181325-Minecraft-Partner-Program-for-Servers (search result only)
- https://www.minecraft.net/en-us/partner (search result only)
- https://github.com/Creators-of-Create/Create
- https://github.com/VazkiiMods/Botania
- https://github.com/mekanism/Mekanism
- https://github.com/AppliedEnergistics/Applied-Energistics-2
- https://github.com/FTBTeam/FTB-Quests
- https://modrinth.com/legal/cmp-info
- https://modrinth.com/news/article/becoming-sustainable (search result only)
- https://modrinth.com/news/article/modpack-changes (search result only)
- https://blog.curseforge.com/the-easiest-way-to-play-modded-minecraft-with-your-friends-curseforge-servers-are-here/
- https://gaminghq.eu/2026/09/17/curseforge-servers-minecraft-modpack-creator-backlash/
- https://docs.tebex.io/creators/pricing-overview/tebex-fees-and-billing-overview/tebex-platform-fee-explained
- https://support.patreon.com/hc/en-us/articles/36426991446797 (403, search summary only)
- https://more.ko-fi.com/patreon-alternative (search result only)
- https://ggservers.com/blog/are-minecraft-servers-too-focused-on-monetization-now/
- https://forums.spongepowered.org/t/some-questions-about-server-donation-ranks/6336
- https://blog.6b6t.org/the-only-way-to-get-prime-rank/
- https://blog.6b6t.org/2b2t-queue/
- https://draconia-store.tebex.io/
- https://www.gofundme.com/f/high-caliber-server-hosting
- https://www.namehero.com/gaming-blog/how-to-monetize-your-minecraft-server-with-tebex/
- https://mineguard.pro/en/blog/how-to-monetize-minecraft-server
- https://www.bisecthosting.com/partners.php
- https://nodecraft.com/blog/company-updates/announcing-nodecrafts-support-a-creator-program
- https://scalacube.com/blog/company/earn-money-through-minecraft-server-hosting-affiliate-sales
- https://www.boxtoplay.com/en-cl/partners
- https://wynncraft.wiki.gg/wiki/Rank
- https://support.mccisland.net/Ranks-and-how-to-get-them-d9756a08708e43708358cd1c7fe2424d
- https://mccisland.wiki/Battle_Pass
- https://pcgamer.com/for-many-destiny-2-players-season-of-the-plunder-was-a-season-of-burnout-and-its-only-going-to-get-worse
- https://sportskeeda.com/minecraft/which-minecraft-servers-will-affected-eula-changes (2023, search result only)
- https://thenerdstash.com/?p=446625 (2023, search result only)
