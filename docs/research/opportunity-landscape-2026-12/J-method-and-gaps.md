# Chapter J: Method, and gap filling

Research date: 2026-12-02. Confidence tags: [HIGH] primary source seen, [MED] secondary, [LOW] my background knowledge, no source retrieved this session.
Tooling note: minecraft.net, medium.com, freshfields.com and invenglobal.com did not resolve in WebFetch, archive.org was blocked. Most findings come from WebSearch summaries.

---

## 1. Frameworks, what each is good for

| Tool | What it is | Use for a 1-person project | Source |
|---|---|---|---|
| MDA (Hunicke, LeBlanc, Zubek, 2004) | Mechanics produce Dynamics produce Aesthetics. Designers build mechanics, players feel aesthetics. Paper lists eight aesthetic categories (sensation, fantasy, narrative, challenge, fellowship, discovery, expression, submission) and notes competition. | Write each idea as "mechanic, expected dynamic, intended feeling". Reject ideas where you cannot name the dynamic. | [HIGH] https://users.cs.northwestern.edu/~hunicke/MDA.pdf (search result, I did not open the PDF, listing of categories is from the summary) |
| Quantic Foundry model | 12 motivations: Destruction, Excitement, Competition, Community, Challenge, Strategy, Completion, Power, Fantasy, Story, Design, Discovery. Six pairs, three clusters, derived by factor analysis of survey data from hundreds of thousands of gamers (sources quote anywhere from 140,000 to 2 million, so the sample size is inconsistent). | Tag each feature with the 2 motivations it serves. Arffornia is heavy on Strategy, Design, Completion, Challenge. Weak on Story, Community: where the gaps are. Minecraft-specific profile not retrieved. | [HIGH] https://quanticfoundry.com/ |
| Bartle types | Achievers, Explorers, Socialisers, Killers (1996). | Rough sanity check only. Older and coarser than Quantic Foundry. | [LOW] not retrieved |
| Jobs-to-be-done | "When I ___, I want to ___, so I can ___". | Rewrite each backlog item as a job statement. If the job is unclear the feature is probably decoration. | [LOW] not retrieved |
| Kano model | Features are must-be, performance, attractive, indifferent, reverse. Survey with a functional and a dysfunctional question per feature. A source suggests 50 to 80 respondents. Delighters become baseline over time. Numbers do not explain why. | Use a 5-question Kano mini-survey in Discord, but only once you have more than about 20 respondents. Before that, use interviews. | [MED] https://www.surveymonkey.com/learn/market-research/kano-model-prioritize-features, https://handbook.gitlab.com/handbook/product/ux/ux-research/kano-model |
| RICE and ICE | Reach, Impact, Confidence, Effort. ICE drops Reach. | Search did not return sources. Use ICE (reach is roughly everyone on a small server) plus a maintenance-cost column. | [LOW] not retrieved |
| Rule of cool vs maintenance cost | No source. | Score "cool" and "carry cost per month" separately. | [LOW] |

---

## 2. Practical process for one person plus AI agents

Weekly loop, about half a day of human time.

1. Capture. One backlog file, one line per idea in the form "Job: when ___, I want ___. Mechanic: ___. Feeling: ___. Motivations: two of the 12". Agents may expand but not add unvetted items.
2. Source from three streams only.
   - Players: one 15 minute interview per week once players exist, and a pinned Discord thread "what annoyed you today". Telemetry (where do people stop after stage N) is in the mod already.
   - Competitors: a 1-page teardown per competitor system (this chapter I file is a template). Agent task: fill a fixed template (mechanic, source, translation risk).
   - Internal sprint: one two-day "jam" per quarter, build the ugliest playable version of one idea.
3. Filter in two passes.
   - Pass 1, agent: ICE score plus "carry cost" (monthly hours to keep it alive, balance data, localisation). Kill anything with carry cost above the owner's weekly budget unless impact is 5.
   - Pass 2, human: gut check against the owner's rules (graph generator rules, no fallback implementations, single milestone path).
4. Prototype for fun, not for scope. Greybox with commands and test world, 2 hours maximum. Question to answer is "does a playtester smile within 10 minutes". Throw it away if not.
5. Playtest protocol (cheap). Silent observation of 3 players, no hints, record where they stop talking or stall. Five-question exit: what did you do, what confused you, what would you tell a friend, what did you skip, what would make you return tomorrow. Group results into one batch for the owner, as the owner prefers batch validations.
6. Ship behind a flag, measure one number per feature (participation rate, return rate next week), kill or keep after 3 weeks.
7. Kano check once a quarter with a Discord poll of the top 8 features, to find must-be items that are missing (most onboarding issues will show up here).

Agent roles that fit: scout (competitor template), analyst (ICE and carry-cost table), tester (script the scenarios), writer (changelog and Discord posts). Keep the human on the pass 2 filter and playtest watching.

---

## 3. Gap filling A: launcher UX patterns to borrow

Evidence found is thin. Honest status per item.

| Launcher | What I found | Borrowable pattern | Confidence |
|---|---|---|---|
| Riot Client | Support FAQ: launching from a desktop shortcut opens straight into the chosen game, one click to play. Includes patch notes, game news, and updates in the client. | One-click launch to the chosen profile, patch notes shown on the launch screen before play. | [HIGH] https://support.riotgames.com/en-us/riot/client/riot-client-faq |
| Steam client | Downloads page redesigned (beta 2021, then released): drag and drop queue reordering, total progress display, tooltips for content type. Commenters wanted an "Update everything" button. | Queue with reorder, one total progress bar, a single "update all" for mod lists. | [MED] https://www.pcgamer.com/steam-client-beta-overhauls-downloads-page-and-storage-management-looks-great |
| Steam Deck Verified | Checklist: default controller config must reach all content, no non-controller glyphs, controller text entry, readable text at 30 cm, minimum 9 px with 12 px recommended. Launchers that need touch are failures. | Treat as an accessibility checklist for the launcher UI (large text, keyboard and controller navigation). | [HIGH] https://partner.steamgames.com/doc/steamdeck/compat |
| Steamworks guidance | Required functionality should be in the game client, not a launcher the user must navigate first. | Keep the launcher thin. Skip it for single-click start. | [HIGH] https://partner.steamgames.com/doc/steamdeck/recommendations |
| Battle.net | Only Steam Deck workaround guides found. Forum calls the launcher the biggest Deck problem. | Cautionary: launchers that need desktop mode alienate handheld players. | [MED] |
| osu!lazer | Install docs say it uses Velopack for background auto-update, checks on startup. An AUR note says some 2024.1115.x AppImage releases were pulled for auto-updater issues. In-game updater UX itself not documented in results. | Background download, apply on next start. Beware updater bugs, keep rollback. | [MED] https://mintlify.com/ppy/osu/installation |
| FFXIV, Warframe | Nothing retrieved. | None claimed. | Not found |

Suggested concrete picks for a modpack launcher: one-click launch into a profile, patch notes on the front page, queue with total progress, background updates with rollback, text size and controller navigation per the Deck checklist.

---

## 4. Gap filling B: selling things on a Minecraft server (legal and commercial)

### 4.1 Mojang usage guidelines
- Official page https://www.minecraft.net/en-us/usage-guidelines could not be fetched (DNS failure, archive.org blocked). I could NOT read the current full text. Treat everything below as secondary and verify manually.
- Mojang's announcement "Commercial usage guidelines updated" (search shows the article is roughly six and a half years old, i.e. around 2020, [STALE]) says the focus is that whatever servers sell must not be designed to give a competitive gameplay advantage or make another player's experience worse. It provides a definition of competitive gameplay advantage which I did not retrieve. It removed the older rule that purchases should target operating costs ("It's okay with us if you want to run a business, within the rules"). Mojang reserves the right to judge whether monetisation fits its brand, and paid influencer relationships must be disclosed. [HIGH for the announcement snippets] https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated
- PC Gamer summary: criteria relaxed, but selling non-cosmetic game features is expressly forbidden. [MED] https://www.pcgamer.com/au/why-minecrafts-new-eula-is-good-for-the-community/
- Loot boxes: several third-party guides say the guidelines do not name loot boxes or crate keys. One says paid random rewards are close to gambling, which the guidelines mark as unsuitable for all ages. Others say loot boxes with gameplay advantages are forbidden. These are interpretations, not Mojang text. [LOW] https://www.gameserverkings.com/knowledge-base/minecraft/monetising-your-server/
- Practical reading: cosmetic only, deterministic, no gameplay effect. For Arffornia, stage skips, Arffornia items, faster machines, or crate keys that yield advantages would fail the test. Daily free crate keys are fine. Note that the mod is a NeoForge modpack with a custom mod, so the commercial guidelines apply as for any server, but the exact modpack and mod-content question was not checked.

### 4.2 Tebex fees
- Platform fee: 5 percent standard, 15 percent for FiveM. Docs page has no date. [HIGH] https://docs.tebex.io/creators/pricing-overview/tebex-fees-and-billing-overview/tebex-platform-fee-explained
- Separate from payment gateway fees, for example PayPal via Tebex 2.49 percent + 0.40 USD (against 3.49 percent + 0.49 standard), per a search summary of the docs. Creator Codes add 1 percent, currency conversion on withdrawal 2 percent. Plus plan 12.49 GBP per month, search summary only. [MED] https://docs.tebex.io/creators/pricing-overview/tebex-fees-and-billing-overview
- Docs are not fully consistent between pages, so check the current pricing page before budgeting.

### 4.3 EU rules
- CPC Network "Key Principles on in-game virtual currencies", 21 March 2025. Soft law, not binding. Covers currencies bought with real money. Principle 1: clear real-world price display. Principle 7: respect vulnerabilities, parental controls to prevent unauthorised purchases, careful review of communications to minors. Same day, CPC opened action against Star Stable over pressure techniques such as time-limited offers aimed at children. [MED] https://www.reedsmith.com/articles/qas-on-the-eu-consumer-protection-authorities-joint-guidance-paper/
- Digital Fairness Act: Commission proposal presented in November 2026 (sources say 10 or 11 November). It is a proposal, not law, and needs Parliament and Council. Reported content: ban on paid loot boxes for under-18s, ban on pay-to-win and pay-to-progress mechanics for minors (one outlet says the published text differs from the leaked draft on this point), real-money price shown for virtual-currency purchases, paid virtual currency disabled by default for products aimed at minors and unlockable with parental approval, adults can switch off addictive features, fines up to 6 percent of global turnover. "Aimed at minors" assessed on objective signs, PEGI rating may count. Free loot boxes appear unaffected. Industry groups call it unworkable. [MED] https://www.pocketgamer.biz/leaked-eu-proposal-targets-loot-boxes-and-addictive-game-design, https://godisageek.com/2026/11/eu-loot-box-pay-to-win-ban-minors/, https://www.pinsentmasons.com/out-law/analysis/digital-fairness-act-proposal-puts-video-game-monetisation-models-in-focus
- Micro-enterprise exemption: Not found. Do not assume one exists. Searched: "micro enterprises exemption game developers Digital Fairness Act".
- Interaction with Mojang: the DFA direction (no pay-to-win for minors, no paid random rewards for minors) is consistent with Mojang's cosmetic-only line, so cosmetic deterministic sales are the common safe zone.

### 4.4 French law points
- Right of withdrawal for digital content: the exception in article L221-28, 13 of the Code de la consommation applies to digital content not on a physical medium when performance has begun after the consumer's prior express agreement and express waiver of the withdrawal right, with confirmation on a durable medium. Without that prior agreement the consumer can withdraw within 14 days from the contract, without indemnity. Sources: FVD slides (2021), parliamentary written answer 7944. I could not read Legifrance (404 on the article ID I tried). A search hit mentions ordonnance 2026-2 of 5 January 2026 for contracts in progress at 19 June 2026, so the article may have been amended: verify on Legifrance. [MED] https://www.fvd.fr/files/2021/04/PPT-FVD-CEJ-080421.pdf
- Implementation implication: a checkbox "I request immediate delivery and waive my right of withdrawal" plus an email confirmation at checkout. Tebex handling of this was not checked.
- Loot boxes in France: not legally a gambling game as long as the content cannot be resold for real money (article via jeu.video, Assemblee nationale answers). [MED] https://jeu.video/article/loot-boxes-skins-et-hasard-ou-passe-la-frontiere-avec-les-jeux-d-argent
- JONUM: Law 2024-449 (SREN, 21 May 2024) created a three-year experimental regime for "games with monetisable digital objects" overseen by the ANJ. Definition: online game where a player who makes a financial outlay can obtain monetisable digital objects through a chance mechanism, where objects carry rights that may be transferred. Implementing decree 2026-60 of 4 February 2026. Operators need a prior declaration to ANJ. Status after the experiment unknown. Relevance: paid random items that players can trade or sell could trigger it. Keep paid items non-transferable and not random. [MED] https://anj.fr/launch-jonum-regulatory-framework-trial, https://www.dreyfus.fr/en/2026/06/29/what-is-the-legal-status-of-games-involving-monetisable-digital-objects-jonum/
- Parental consent and minors: nothing retrieved. From background knowledge, UNVERIFIED: French GDPR digital consent age is 15, and contracts by minors can be annulled. Check CNIL and a lawyer before collecting accounts or payments from under-15s.
- Brazil and PEGI: one French article says loot box games need PEGI 16 from June 2026. Unverified, single secondary source. https://tech-insider.org/fr/loot-boxes-pegi-16-2026/

### 4.5 Recommendation
Sell only deterministic cosmetics, never gameplay items. No paid random items at all. Keep daily keys free. Ship the withdrawal-waiver checkbox. Show real-money prices. Gate purchases behind a clear age statement. Re-check when the DFA moves through Parliament. Ask a lawyer before launching any sale to an audience that includes minors.

---

## Sources (accessed 2026-12-02, mostly search summaries)

- https://users.cs.northwestern.edu/~hunicke/MDA.pdf
- https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/
- https://quanticfoundry.com/
- https://quanticfoundry.com/2015/07/20/how-we-developed-the-gamer-motivation-profile-v2/
- https://www.surveymonkey.com/learn/market-research/kano-model-prioritize-features
- https://handbook.gitlab.com/handbook/product/ux/ux-research/kano-model
- https://support.riotgames.com/en-us/riot/client/riot-client-faq
- https://www.pcgamer.com/steam-client-beta-overhauls-downloads-page-and-storage-management-looks-great
- https://partner.steamgames.com/doc/steamdeck/compat
- https://partner.steamgames.com/doc/steamdeck/recommendations
- https://mintlify.com/ppy/osu/installation
- https://aur.archlinux.org/packages/osu-lazer-bin
- https://pimylifeup.com/steam-deck-battle-net-client/
- https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated (via search snippet only)
- https://www.pcgamer.com/au/why-minecrafts-new-eula-is-good-for-the-community/
- https://www.gameserverkings.com/knowledge-base/minecraft/monetising-your-server/
- https://space-node.net/blog/minecraft-eula-monetization-rules-2026
- https://docs.tebex.io/creators/pricing-overview/tebex-fees-and-billing-overview/tebex-platform-fee-explained
- https://docs.tebex.io/creators/pricing-overview/tebex-fees-and-billing-overview
- https://www.reedsmith.com/articles/qas-on-the-eu-consumer-protection-authorities-joint-guidance-paper/
- https://www.twobirds.com/en/insights/2025/global/regulatory-spotlight-virtual-currency-vs-consumer-law-part-2
- https://www.pocketgamer.biz/leaked-eu-proposal-targets-loot-boxes-and-addictive-game-design
- https://godisageek.com/2026/11/eu-loot-box-pay-to-win-ban-minors/
- https://www.pinsentmasons.com/out-law/analysis/digital-fairness-act-proposal-puts-video-game-monetisation-models-in-focus
- https://www.gamedeveloper.com/business/european-union-proposes-digital-fairness-act-which-could-have-major-effects-on-game-development
- https://www.fvd.fr/files/2021/04/PPT-FVD-CEJ-080421.pdf
- https://questions.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE7944.pdf
- https://jeu.video/article/loot-boxes-skins-et-hasard-ou-passe-la-frontiere-avec-les-jeux-d-argent
- https://anj.fr/launch-jonum-regulatory-framework-trial
- https://www.dreyfus.fr/en/2026/06/29/what-is-the-legal-status-of-games-involving-monetisable-digital-objects-jonum/
- https://tech-insider.org/fr/loot-boxes-pegi-16-2026/
- Failed fetches: minecraft.net usage-guidelines, web.archive.org, legifrance L221-28 (404), freshfields, invenglobal, medium.
