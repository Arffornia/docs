# 030 · Daily orders and live events

| | |
|---|---|
| **Status** | Accepted. Decisions D1 to D6 decided by Brian on 2026-12-16 (all recommendations), [decision log](../decisions/log.md) |
| **Milestone** | M3 · Gameplay foundations (orders); events are under Later in the [roadmap](../roadmap.md), except the quick wins, which run on merged systems now |
| **Repos** | Arffornia_Website (orders generator, events table, scheduler, admin, pages), Arffornia_Mods (order runtime, event runtime, admin commands, zones), Arffornia_Playtest (rehearsal), docs (event reviews) |
| **Related** | Initiative rewards and engagement [#33](https://github.com/Arffornia/docs/issues/33) · [027](027-player-paths-kits-cosmetic-economy.md) (paths, XP, Arffs, quests) · [024](024-achievements-and-badges.md) (trigger engine, seasonal and event badges, `event_result`) · [023](023-tutorials.md) (trigger format) · [020](020-crates-and-keys.md) (keys) · [017](017-progression-model/spec.md) (stages) · [008](008-economy-and-rewards.md) (faucet metrics) · ideas [#116](https://github.com/Arffornia/docs/issues/116) Orbital Directive, [#121](https://github.com/Arffornia/docs/issues/121) stress events, [#178](https://github.com/Arffornia/docs/issues/178) Rival Consortium, [#179](https://github.com/Arffornia/docs/issues/179) black-box reports, [#111](https://github.com/Arffornia/docs/issues/111) Founders Monument · Website [#279](https://github.com/Arffornia/Arffornia_Website/pull/279) (`content:check`, content facts, draft generator) |

!!! note "Changes proposed by [033](033-server-life.md)"
    The Orbital contract would replace the Orbital Directive (idea 9, work item 17). Daily orders and team contracts would wait until after the private demo.

## Summary

Brian, 2026-12-16: "We need daily quests too. With lots of events we can run, and real pipelines to get
varied, incredible events. Crazy ideas welcome, but plan lots of things and start with quick wins."

This spec adds three things on top of 027 and 024:

1. **Daily orders** (*Ordres du jour*). Three small personal quests a day, generated from the pack and the
   team's current stage, for the active path. Missed days still count, up to a week. They give path XP
   and Arffs, and they close the level 5 gap of 027.
2. **A typed event catalogue** of 33 ideas scored impact, effort and risk, with **8 quick wins** that run on
   systems already merged.
3. **An event pipeline**, from idea to post-mortem, with the same rule as content: events are data, checked
   by `content:check` in CI, rehearsed on the playtest slot, and switched off by one command.

## Principles

| # | Principle | Source |
|---|---|---|
| P1 | Chill server for friend groups. Events are co-op or server-wide. Contests are judged by vote and pay cosmetics only | 027 P1 |
| P2 | **Never mandatory.** No milestone, stage, kit or keystone depends on an order or an event. Skipping all of them costs only cosmetics and time | Brian, 2026-12-08 (paths) |
| P3 | **Never gated content.** An order or event goal only names what the player's team can already obtain | 027 `check-content` |
| P4 | **No FOMO on progress.** Missed orders are saved for a week. Team contracts have no deadline. Only cosmetic badges are dated, and next year's edition can be earned (024 D6) | Research appendix |
| P5 | Events never complete milestones. Milestones complete only in the Space Elevator | ADR-0017 |
| P6 | Rewards flow through the reward ledger (`pending_rewards`), each with an idempotency key | 027 P7 |
| P7 | Events are data, checked in CI, never at boot. A bad entry is skipped and logged | 027 P8 |
| P8 | AI writes at authoring time, reviewed before it ships. No live AI talking to players in the first season (D6) | 027 legal, innovation note risks |
| P9 | Brian spends at most **one hour per event**: approve the spec, pick a date. Everything else is the pipeline | Root CLAUDE.md |

## Goals and non-goals

**Goals**

- A player who logs in for one hour always has a small goal that fits their path and stage.
- Every path reaches level 5 in a few weeks of play without new hand-written quests.
- Running an event is a data file plus a rehearsal, not a code change.
- A first event can run in the closed beta with what is merged today.

**Non-goals**

- A battle pass or a paid track. Nothing in this spec is sold (ADR 0018).
- Leaderboards on resources, speed or wealth.
- FTB Quests or another quest mod (023, `kits-quests.md` decision 1).
- Live LLM chat with players (D6).

## Part 1. Daily orders

### What a player gets

| Rule | Value | Why |
|---|---|---|
| New orders per day | **3**, at the streak's day boundary (`rewards.streak.timezone`, Europe/Paris) | Genshin's 4 commissions are the upper bound of "not a chore"; one hour of play fits 3 small tasks |
| Mix | 2 from the **active path**, 1 **open order** from a mod a member of the team has already used (crafted or placed one of its items) | The open order nudges toward the team's other mods (Brian's multi-mod vision) without dropping a stranger into an unknown mod. With no path picked, all 3 are open |
| Saved orders | Missed days still count: unplayed orders are saved **up to 21 (one week)**. The screen shows "Today: 3 · Saved: +6", never a fill bar | Warframe "Recovered" acts, Genshin stored Encounter Points. A weekend away or a week of 4 sessions costs nothing |
| Generated when | When the player first opens the board or logs in after the boundary, not at midnight | The order matches the team's stage on the day it is played |
| Size | 5 to 15 minutes of normal play for that path. Never a hoarding count | Hoarding quests are the most-skipped kind (progression SOTA) |
| Reroll | 1 a day, unused rerolls kept up to 3 ("Rerolls left: 2") | Escape hatch for an order the player dislikes |
| Abandon | Free. The slot comes back the next day as a fresh draw that excludes the abandoned template | Stardew Help Wanted: no penalty; not an unlimited reroll |
| Elite order | From team stage 6, the player may swap one path order for an **elite order**: 30 to 45 minutes, 90 XP, 45 Arffs. One chat line when the team reaches stage 6 | Depth for strong players without more daily tasks |
| After level 5 | Order XP on a level 5 path becomes **mastery stars** (1 per 300 XP), shown beside the title. Cosmetic only | Orders keep a meaning after the last level |
| Streak | **None.** No bonus for consecutive days | Streaks are the FOMO lever; the login streak of 020 already exists |
| Reward | **30 path XP + 20 Arffs** per order. A path order pays the path it was generated for; an open order pays the active path | See pacing |
| Badge ladder | 024 ladder "Order Runner · Coursier des ordres": 10, 50, 150, 500 orders, web trigger `order_completed` | Long-term goal without a deadline |

### Pacing and the level 5 gap

From Website#279 (published quests plus the 100 XP tour): Workshop 2,950, Grower 2,650, Frontier 2,900,
Arcane 3,100, against 3,000 for level 5.

| Player | Orders a week | Path XP a week from orders | Gap closed (350 XP worst case) |
|---|---|---|---|
| Casual, 1 h a day, 4 days a week | 12 to 21 (saved orders) | 360 to 630 | 4 days to a week |
| Regular, 1 h a day, every day | 21 (3 a day) | 630 | under 4 days |
| Orders only, no path quests | 21 | 630 | level 5 in about 5 weeks |

Orders alone reach level 5 in about 5 weeks at 3 a day, which matches 027's "several weeks". The 3,000
threshold stays. Orders do not replace path quests: a path quest gives 25 to 400 XP, an order 30.

**Arffs.** Standard orders give 420 a week at most (60 a day), about 13 % of the regular player's 450 a
day (027). With one elite order a day (stage 6 and up) and a Bronze contract, the most is about 655 a
week, about 21 %. Watched with 008's faucet metric; the values are in `config/orders.php`.

### Team contract (weekly)

| Rule | Value |
|---|---|
| What | One goal per FTB team (*Contrat d'équipe*), sized in play time: **about 2 hours for the team** at Bronze. Varied kinds: build a working machine, produce at the team's stage, craft or place at the team's stage; visiting structures and market deliveries come once `structure_entered` and `market_delivered` exist |
| Tiers | **Bronze** 1x (XP and Arffs), **Silver** 3x and **Gold** 8x (a team banner pattern and a cosmetic token: cosmetic only). After Gold, a team star for every further 4x, shown on the team page, cosmetic only and uncapped |
| Scaling | Target from the team's stage (content facts) and its members, snapshotted when the contract opens: kicking members later does not shrink it |
| Deadline | **None.** When Bronze is done the next one is offered the next Monday; Silver and Gold stay open until then. At most one open |
| Who is paid | Members at the opening who added at least 5 % of Bronze: 100 path XP to the path active when they contributed, and 60 Arffs. Key `contract:<team>:<n>:<tier>:<user>` |
| Who chooses | The team admin can swap it once per week |

A solo player is a team of one (FTB Teams party) and gets contracts sized for one.

### Generation

Deterministic, on the website, reusing the content facts and draft generator of Website#279.

```mermaid
flowchart LR
    T["Order templates<br/>resources/orders/templates.json"] --> G[OrderGenerator]
    F["Content facts<br/>items, obtainable stage"] --> G
    P["paths.json<br/>mods per path"] --> G
    S["Team stage<br/>progression API"] --> G
    H["Player's last 14 days<br/>of orders"] --> G
    G --> O["daily_orders rows<br/>criteria in 023 format"]
    O --> M["Mod: TriggerBus<br/>+ Criteria"]
    M -->|outbox, idempotent| W["POST .../orders/{id}/complete"]
```

| Step | Rule |
|---|---|
| Seed | `sha256(date, player uuid, slot, reroll)`. Replay also needs the player's 14-day history and the content facts version, both stored on the order row |
| Template | A curated list. Each has a trigger, a target selector (by path mods, tag, item class), a count formula and a size |
| Target | Earliest stage of the item at or below the **team's current stage**. Website#279's `progression.json` already maps each gated item to its earliest stage (`unlocks`); ungated items count as stage 1. Work item 8 adds the stage reached through gated ingredients, recipe depth and mobs. Gated targets carry the `team_has` condition by construction |
| Count | From recipe depth and the template's size, rounded to a stack-friendly number |
| No repeats | Weighted draw that excludes the targets of the player's last 14 days |
| Path scope | Path orders use only that path's `mods` (027 P9); open orders use any mod but never a denylisted one |

Templates per kind:

| Kind | Trigger | Example (EN · FR) |
|---|---|---|
| Craft | `item_crafted` | "Craft 16 andesite alloy" · « Fabrique 16 alliages d'andésite » |
| Produce | `machine_output`, **Arffornia machines only**: it is fired by the Arffornia machine framework (`RecipeProcessor`), never by Create, Mekanism or AE2. Needs a new `item` argument (today the event carries only `machine`). It fires for every online teammate, so a Produce order counts the team's machines while the player is online | "Make 8 blister steel ingots in the Smelter" · « Fabrique 8 lingots d'acier poule dans la Fonderie » |
| Cook | `item_crafted` of one meal (whether the cooking pot output fires `ItemCraftedEvent` is unverified) | "Cook 4 beef stews" · « Cuisine 4 ragoûts de bœuf » |
| Hunt | `entity_killed` of mobs from a per-stage list in the content facts (per-team biome history is not stored) | "Defeat 5 Blazes" · « Bats 5 Blazes » |
| Explore | `biomes_explored` against a baseline stored on the order (**new**: the trigger carries the absolute Adventuring Time count), `structure_entered` (planned in 027) | "Visit 2 biomes you have never seen" · « Visite 2 biomes jamais vus » |
| Deliver | `market_delivered` (new, 027) | "Bring 64 carrots to the market bin" · « Apporte 64 carottes au bac du marché » |
| Place | `place_block` with `distinct_positions: true` | "Place 4 source jars" · « Pose 4 jarres de source » |

Production in pack machines (Create, Mekanism, AE2) cannot be counted today. Counting it needs a hook per
mod; that is outside this spec and unverified.

**Criteria extensions needed** (Mods, before the orders runtime). `TriggerArgs` matches exact strings
and `min_` values and skips arrays. Orders need: an `item` field on `machine_output`, a stored baseline
for `biomes_explored`, any-of lists or tags, and a contract counter that counts a `machine_output` once per
team (today `TriggerBus.fireForProgression` fires it for every online member).

`item_obtained` counters are never used: drop-and-pickup loops count. `place_block` and `break_block` need
`distinct_positions` (024 anti-abuse).

### Anti-abuse

| Risk | Rule |
|---|---|
| Alts farming orders | Orders need a linked Minecraft account and 10 minutes played that day, counted by the mod (the login Arffs endpoint has no such check today) |
| Forged completions | Only the game server role posts completions. XP and Arffs come from the stored order row, not the caller |
| Saved-order bursts | A returning player may finish many saved orders at once. Orders are not game unlocks, so 024's 20-per-minute pause does not apply; an alert fires above 30 order completions per player per hour |
| Double grant | Idempotency key `order:<order id>`; `UNIQUE (user, date, slot, reroll)` on `daily_orders` |
| Tutorial plot, creative, spectator | Ignored (024) |
| Path hopping for open orders | A path order is tied to the path it was generated for and pays XP to that path, even after a switch. An open order pays XP to the path active at completion; with no path picked, its XP waits (not in the tour bank `path_xp_banked`, which would log it as tutorial XP and skip the tour grant): the order row stays `done` with `path` null, and the first pick credits every such row to the new path with the same key `order:<order id>`, so a replay credits nothing twice |
| AFK machines | Allowed: automation is the game. The order count is the limit. `machine_output` orders name the output item, never "any item", so a cheap loop does not count |
| Autocrafters | `item_crafted` fires only for crafts by the player (NeoForge `ItemCraftedEvent`): Create mechanical crafters and AE2 do not count, and no order asks for them |

### Data and API

| Piece | Detail |
|---|---|
| `daily_orders` | `id`, `user_id`, `path` nullable, `date`, `slot`, `reroll`, `template`, `document` JSON (023 criteria), `xp`, `arffs`, `status` (`open`, `done`, `abandoned`), `completed_at` |
| `team_contracts` | `id`, `team_id`, `week`, `document`, `target`, `progress`, `status`; `team_contract_contributions` (`contract_id`, `user_id`, `amount`) |
| `GET /api/players/{uuid}/orders` | game server, owner. Generates due orders, returns open ones and the saved count |
| `POST /api/players/{uuid}/orders/{id}/complete` | game server. Idempotent |
| `POST /api/players/{uuid}/orders/{id}/reroll`, `/abandon` | game server, owner |
| `POST /api/teams/{id}/contract/progress` | game server, batched every 60 s from the mod |
| Mod | Orders are quests with `source: order`, built on 027 item 7 but with a **per-player** cache (027 caches one catalogue), offline behaviour and `TriggerBus.listens()` indexing. Outbox on the `AchievementOutbox` pattern |
| `path_xp_events.source` | gains `order` and `contract` |
| `config/orders.php` | per-day count, saved cap, XP, Arffs, reroll cap, contract rewards, `enabled` |

## Part 2. Event catalogue

### Types

| Type | Shape | Scope | Typical length |
|---|---|---|---|
| `community_goal` | Server-wide counter with global tiers (Elite Dangerous style, no percentile bands). One team adds at most 40 % of a tier; the top tier needs 3 different teams (or every active team if fewer) | server | 1 to 2 weeks |
| `raid` | Boss fight at a built arena, open on demand to any group during the event week; scheduled sessions are social nights. Normal mode with a loaner kit; Heroic mode with own gear, boss health scaled to the party | group | a week |
| `contest` | Players submit; vote on the website; cosmetics only | player or team | 1 to 2 weeks |
| `hunt` | Find hidden things from clues | player or team | 3 days to 2 weeks |
| `cross_mod` | Make one event item through a chain of several mods | team | 1 to 2 weeks |
| `world` | Something happens in the world (meteor, comet, aurora) | server | 1 to 7 days |
| `market` | Economy weekend: market list, multipliers, stalls | server | 2 to 3 days |
| `story` | Narrative arc across weeks, written at authoring time | server | a season |
| `seasonal` | Dated event: Halloween, winter, anniversary, or a one-off night such as Launch Night | server | one evening to 3 weeks |

### Ideas, scored

Scale 1 to 5. **I** impact on players, **E** effort (1 = days, 5 = a month), **R** risk (lag, grief,
economy, moderation). **QW** = quick win, about a week with what is merged.

| # | Idea | Type | What happens | I | E | R | QW |
|---|---|---|---|---|---|---|---|
| 1 | **Winter Lights 2026** · *Lumières d'hiver* | seasonal | Light your base: place 20 lanterns (`distinct_positions`; plain lanterns only, since criteria match exact ids), craft a cake, place 10 plain candles. Seasonal achievements with `available` (website data, no mod release), a dated badge, no key (D3). Station decor built by hand. A hat comes in a later edition, once cosmetics render | 3 | 1 | 1 | QW |
| 2 | **Station treasure hunt** · *Chasse au trésor de la Station* | hunt | 12 hidden chests around spawn, FR/EN riddles, decor and fireworks inside (no keys: they would bypass the ledger and the key budget), a badge at 12. Each chest sits on a block no player can obtain (reinforced deepslate): the achievement is `interact_block` on a Lootr chest with `block_nearby` (`below: true, radius: 1`) and `distinct_positions`, so other chests do not count and every finder gets the loot | 3 | 1 | 1 | QW |
| 3 | **Build contest** · *Concours de construction* | contest | A theme, two weeks, entries in the player's own claim, screenshot on the website, Discord poll, `event_result` badges | 4 | 2 | 2 | QW |
| 4 | **Boss Night** · *Nuit du boss* | raid | **v0 (QW):** two hosted evenings against an early Twilight boss (Naga, Lich) with own gear; an admin enters participants with `event_result`. **v1:** an arena built with `mc-zone-build`, open all week to any group. Normal mode with a loaner kit (a new `ArenaLoan` attachment reusing `SavedInventory`, keep-inventory in the arena), Heroic mode with own gear and scaled health, threshold badges ("no deaths", "under 10 minutes"), never a ranking | 4 | 2 | 3 | QW (v0) |
| 5 | **Founders Monument** · *Monument des fondateurs* | story | Statues of closed-beta players at spawn and a site page, frozen at the end of the beta (#111) | 3 | 1 | 1 | QW |
| 6 | **Launch Night** · *Nuit des lancements* | seasonal | Teams that want to deliver to their Elevator in a 2-hour session on two evenings; fireworks at the Station; two `milestone_delivered` achievements, one window each, each with its own dated badge. Optional: nobody should hold deliveries for it (P2) | 3 | 1 | 1 | QW |
| 7 | **Double Arffs weekend** · *Week-end double Arffs* | market | Market and order Arffs x2 inside a window from config. Login Arffs stay x1. Waits until the mod earns Arffs at all: today nothing in the mod calls `wallet/earn` | 2 | 1 | 2 | |
| 8 | **Pack quiz night** · *Quiz du pack* | story | A Discord quiz, questions drafted by AI from the recipe dump, checked by a human; prizes by admin grant | 2 | 1 | 1 | QW |
| 9 | **Orbital Directive** · *Directive orbitale* | community_goal | Weekly server goal delivered on a Directive pad, a target type that never completes milestones; scales to 7-day actives; global tiers unlock Station decor (#116) | 5 | 3 | 2 | |
| 10 | **Feed the Station** · *Nourrir la Station* | community_goal | Server-wide market-bin target; each tier dresses the Station market | 3 | 2 | 1 | |
| 11 | **Orbital Ring megaproject** · *L'Anneau orbital* | community_goal | A multi-week decorative ring above spawn; each tier places a segment with zone tools, signed with the names of the teams that built it. Strong teams build segments; any team can light them with stage 1 deliveries | 5 | 4 | 2 | |
| 12 | **Siege of the Station** · *Siège de la Station* | raid | Mob waves on a fenced event zone; players defend with pack turrets | 4 | 4 | 3 | |
| 13 | **Contraption parade** · *Parade des machines* | contest | Create trains and contraptions on a server rail loop, one evening, vote | 4 | 3 | 3 | |
| 14 | **Cook-off** · *Concours de cuisine* | contest | Plate a Farmer's Delight dish on a display; vote; Grower spotlight | 3 | 2 | 1 | |
| 15 | **Photo safari** · *Safari photo* | contest | Screenshots per biome category. v0 in a moderated Discord thread, participants entered with `event_result`; v1 uploaded to the website | 3 | 1 | 2 | QW (v0) |
| 16 | **Factory Olympics** · *Olympiades de l'usine* | contest | Throughput per team on a set chain, measured by the mod's counters. Medals per threshold, no ranking | 3 | 4 | 3 | |
| 17 | **Lost Expedition caches** · *Caches de l'expédition perdue* | hunt | AI writes riddle maps to real generated structures; Lootr chests with an expedition log | 4 | 3 | 2 | |
| 18 | **Ghost Signal** · *Signal fantôme* | hunt | CC:Tweaked terminals at spawn receive coded transmissions each night. The chain is solved with in-game computers and ends at coordinates, then in orbit with a Stellaris rocket | 5 | 3 | 2 | |
| 19 | **Three-mod relay** · *Relais des trois mods* | cross_mod | An event cosmetic item that needs Create crushing, then Mekanism enriching, then Ars imbuing; event recipes only | 4 | 3 | 2 | |
| 20 | **Mod Spotlight week** · *Semaine à l'affiche* | cross_mod | The least-used mod (telemetry) gets themed open orders, a news post and a short guide | 3 | 1 | 1 | |
| 21 | **Discovery Week** · *Semaine des découvertes* | cross_mod | First to find an alternative multi-mod recipe gets their name on it (innovation idea 1) | 5 | 4 | 3 | |
| 22 | **Recipe riddles** · *Énigmes de recettes* | cross_mod | A daily riddle describes an item from JEI data; craft it for a badge step | 3 | 2 | 1 | |
| 23 | **Meteor shower** · *Pluie de météores* | world | Meteors land in the wild, never in claims. The core is analysed through a cross-mod chain into decor and a cosmetic. Ore is never a progression shortcut | 5 | 3 | 3 | |
| 24 | **Comet intercept** · *Interception de la comète* | world | A comet crosses the sky for a week. Ground teams build tracking dishes; rocket teams can dock at the orbital sample station only once enough dishes are online. Strong teams need the others | 5 | 4 | 3 | |
| 25 | **Aurora nights** · *Nuits d'aurore* | world | A client sky effect for a week; Arcane open orders themed on it | 3 | 3 | 1 | |
| 26 | **Solar flare** · *Éruption solaire* | world | Opt-in per team, throughput only, telegraphed a day ahead (#121) | 4 | 4 | 4 | |
| 27 | **Market Day** · *Jour de marché* | market | Market list grows to 15 goods; cosmetic stalls at spawn; one day | 3 | 2 | 2 | |
| 28 | **Living Market** · *Marché vivant* | market | The Station buys what the server lacks, from production counters; a weekly broker bulletin written by AI | 4 | 3 | 2 | |
| 29 | **Rival Consortium season** · *Saison du Consortium rival* | story | A simulated AI company races the server on the board; daily dispatches; contracts (#178) | 4 | 3 | 2 | |
| 30 | **Golden Wrench awards** · *Clés d'or* | story | A monthly vote on the funniest black-box accident report (#179) | 3 | 3 | 2 | |
| 31 | **Team chronicles finale** · *Chroniques d'équipe* | story | End of season: one illustrated book per team, from facts only; members can veto | 3 | 3 | 2 | |
| 32 | **Time capsule** · *Capsule temporelle* | seasonal | Players leave a short message, moderated, opened next season | 2 | 1 | 2 | |
| 33 | **AI dungeon weekend** · *Donjon du week-end* | raid | An LLM designs a dungeon as zone data (rooms, loot, mobs), linted, built with zone tools in an event dimension, playtested by a bot before the weekend | 5 | 5 | 4 | |

### Quick wins

Each one runs on merged systems, with no mod release: seasonal achievements with `available` (website
catalogue, honoured by `AchievementDef.inWindow` and `UnlockService`, retired automatically), the
`event_result` admin page and API (`/admin/achievements/events`), the reward ledger, crates and keys
(020), admin wallet and XP grants (027), news on the website and in the launcher. Discord posts are made by
hand until the webhook job exists. Mod-side work (zones, `in_zone`, loaner kit) moves an idea out of this list.

| QW | Event | Needs | Days | First date |
|---|---|---|---|---|
| 1 | Winter Lights 2026 | 3 seasonal achievements (window with an offset, `+01:00`), decor by hand, news FR/EN. Go/no-go on 19 December | 2 | 20 December to 4 January |
| 2 | Station treasure hunt | 12 chests on marker blocks, riddles, decor loot, one achievement | 3 | January |
| 3 | Build contest | Theme, news, Discord thread for entries, `event_result` (exists) for participants and podium. The podium uses a new contest achievement with a badge and a title only: the admin page defaults the winner to `arffornia:champion`, which pays a legendary key, against EV13 | 2 | January |
| 4 | Boss Night v0 | Two hosted evenings, Twilight boss, `event_result` for participants | 1 | January |
| 5 | Founders Monument | Statues placed by hand and a page; list of beta accounts | 2 | End of beta |
| 6 | Launch Night | two `milestone_delivered` achievements, one 2-hour window each, fireworks by hand | 1 | Once 3 teams have an Elevator |
| 7 | Photo safari v0 | Discord thread, categories, `event_result` | 1 | February |
| 8 | Pack quiz night | Questions drafted from the recipe dump, admin grants | 1 | Any evening |

None of these events gives a crate key (EV6, D3).

### Top crazy ideas

Only a modded server with an AI-assisted pipeline can run these:

1. **Ghost Signal (18).** A mystery played with real in-game computers. The AI writes the puzzle chain
   offline; a solver script proves every step is solvable before launch.
2. **Comet intercept (24).** One event that uses space travel, Create and server-wide cooperation, with a role
   for teams at every stage.
3. **Meteor shower (23).** A world event whose loot needs three mods to analyse: it teaches the cross-mod
   chains the progression is built on.
4. **Living Market (28).** The economy reacts to what the server actually builds, with a broker who writes
   about it.
5. **AI dungeon weekend (33).** Content generated, checked and bot-tested in one pipeline, then gone. The
   hardest, and the best proof of the pipeline.

## Part 3. The event pipeline

```mermaid
flowchart LR
    idea["1 Idea<br/>backlog, scored"] --> spec["2 Event file<br/>template"]
    spec --> gen["3 Content<br/>goals, rewards, zone,<br/>lore, news (AI drafts)"]
    gen --> check["4 content:check<br/>event rules"]
    check --> rehearse["5 Rehearsal<br/>playtest slot, GameTest"]
    rehearse --> brian["6 Brian<br/>approve + date"]
    brian --> sched["7 Schedule and<br/>announce"]
    sched --> live["8 Live ops<br/>admin, kill switch"]
    live --> review["9 Metrics and<br/>review"]
    review --> idea
```

### 1. Idea

The catalogue above is the start. New ideas are GitHub issues on docs with the label `idea` and the I/E/R
score. The review of each event (step 9) updates the scores of related ideas.

### 2. Event file

One folder per event in the Website repo: `resources/events/<key>/`.

```json
{
  "key": "winter_lights_2026",
  "type": "seasonal",
  "version": 1,
  "status": "draft",
  "name": {"en": "Winter Lights", "fr": "Lumières d'hiver"},
  "pitch": {"en": "Light up your base and the Station.", "fr": "Illumine ta base et la Station."},
  "window": {"from": "2026-12-20T18:00:00+01:00", "until": "2027-01-04T23:59:00+01:00"},
  "goals": [
    {"key": "lanterns", "scope": "player",
     "criteria": {"trigger": "place_block", "block": "minecraft:lantern", "count": 20, "distinct_positions": true}},
    {"key": "station_lights", "scope": "server", "target": {"per_active_player": 10},
     "team_cap": 0.4, "min_teams": 3,
     "criteria": {"trigger": "place_block", "block": "minecraft:candle", "distinct_positions": true}}
  ],
  "tiers": [
    {"goal": "station_lights", "at": 0.5, "rewards": [{"type": "currency", "amount": 200}]},
    {"goal": "station_lights", "at": 1.0, "rewards": [{"type": "cosmetic", "key": "arffornia:title/winter_lights_2026"}]}
  ],
  "achievements": ["arffornia:winter_lights_2026"],
  "announce": {"news": true, "discord": true, "launcher": true, "in_game": true, "lead_days": 5},
  "kill_switch": "events.winter_lights_2026",
  "metrics": ["participants", "goal_completion", "arffs_granted"]
}
```

Goals use the 023/024 criteria format, so the mod's `TriggerBus` and `Criteria` evaluate them. Rewards use
the `RewardCatalog` format; a cosmetic must exist in the catalogue with `event_only` (EV7). `zone` is
optional. Text lives in `lore.en.md` and `lore.fr.md` next to the file.

### 3. Content generation

| Piece | How | AI role | Checked by |
|---|---|---|---|
| Goals | Templates of Part 1 at event scale, from content facts | none | `content:check` |
| Rewards | Picked from the cosmetic catalogue, badges, Arffs and path XP (no crate keys, D3); one new `event_only` cosmetic at most | none | `content:check` budgets |
| New cosmetic | `cosmetic-pet` skill, wardrobe lint | draft model | `ux-evaluator` |
| Zone (arena, plaza, hunt) | `mc-zone-build`, saved as a zone manifest in Arffornia_Mods | layout ideas | screenshots to `ux-evaluator` |
| Lore, riddles, news | Claude drafts FR and EN | writes | `i18n-sync`, a persona evaluator, Brian reads the news only |
| Puzzle chains (hunts, Ghost Signal) | AI drafts steps as data | writes | a solver script proves each step can be solved from what is in game |
| News image | Image lab (batch, when the PC is on) | renders | art rules, `ux-evaluator` |

### 4. Static checks (`content:check`, event rules)

The rules extend `app/Content/ContentLint` of Website#279. Errors block the merge of the event file.

| Rule | Fails when |
|---|---|
| EV1 Schema | `resources/schemas/event.schema.json` (new) |
| EV2 Triggers known | A goal uses a trigger, argument or condition not in `trigger-registry.json` |
| EV3 Not gated | A goal target's earliest stage is above 1 without a per-stage variant. A server event must be playable by a team at stage 1. **Stretch tiers** (`"stretch": true`) may need a higher stage; they pay cosmetics or badges only and are exempt from EV8 |
| EV4 Reachable for all stages | A `scope: server` goal has no way for a stage 1 team to add to it |
| EV5 Never a milestone | A goal or reward completes a milestone, or names a keystone (P5) |
| EV6 Economy bounds | Per player per event: Arffs above 1,500, path XP above 600, any crate key (D3), or a reward item gated above stage 1 |
| EV7 Cosmetics | A cosmetic reward is missing from the catalogue, or is not `event_only` while being event-exclusive |
| EV8 Effort | The player goal costs more than an evening, by recipe depth x count (024: "less than an evening"). Needs recipe depth in the content facts (not in Website#279); until then a manual review line on the Brian card |
| EV9 Loops | Counters on `place_block`, `break_block` without `distinct_positions`, or on `item_obtained` |
| EV10 Window | Window under 48 hours, unless the event has at least 2 sessions (raids, Launch Night) or `"short": true` for one-evening or one-day social events (Market Day, quiz night); two events with `"major": true` overlapping |
| EV11 Texts | Name, pitch, lore or news missing in `en` or `fr` |
| EV12 Kill switch and keys | No `kill_switch`; reward idempotency keys not derivable (`event:<key>:<goal>:<tier>:<user>`) |
| EV13 Competition | A `contest` with a reward other than cosmetics or badges, or any ranking on resources or speed (P1). Threshold badges ("under 10 minutes") are allowed |
| EV14 Team share | A `scope: server` goal without a per-team cap (default 40 % of a tier) or a top tier without a minimum number of teams |

### 5. Staging rehearsal

| Step | Tool | Pass when |
|---|---|---|
| Unit | Mods GameTest with the in-memory backend: load the event file, fire each goal's trigger, check one grant per tier | All goals complete exactly once |
| Time-compressed run | `playtest up` the event on the playtest slot with `window` shrunk to one hour | Start, tiers, end and retirement happen on time; announcements show |
| Bot | GameTest fake players now; the Playtest `agent/` probe once it is wired | Each goal completes from a fresh stage 1 player |
| Zone | `mc-zone-build` screenshots, TPS sample with 5 fake players | `ux-evaluator` says where the player goes next; TPS stays above 18 |
| Rewards | `pending_rewards` rows on staging | Counts match the tiers; idempotent on replay |

Staging sleeps from 03:00 to 07:00: rehearsals run outside those hours.

### 6. Brian

One card on the status page: pitch, dates, rewards, screenshots, rehearsal result. He says yes and picks a
date, or no.

### 7. Scheduling and announcement

| Channel | What | How |
|---|---|---|
| Website | `/events` calendar with an ICS feed; one page per event with live progress and tiers | `events` table, status `draft`, `scheduled`, `live`, `ended`, `reviewed`, `cancelled`; `events:tick` every minute in `routes/console.php` |
| Launcher | News card and the event banner (research C06) | Existing launcher news resource |
| Discord | Announcement at `lead_days`, start, last day, results | A generic `PostToDiscord` job, from the `PostCrashReportToDiscord` pattern, channel webhook in sops |
| In game | One chat line at start; a boss bar countdown in raid zones; the Event board at the Station | Mod polls `GET /api/events/live` every 60 s |

### 8. Live ops

| Tool | Detail |
|---|---|
| `/arffornia event list`, `status <key>` | Live events, goal progress, players in the zone |
| `/arffornia event pause <key>`, `resume <key>` | Goals stop counting, no grants, announcement in chat |
| `/arffornia event end <key>` | Ends now, pays reached tiers |
| `/arffornia event kill` | **Kill switch.** All events stop at once in the mod, without the website, and the kill is saved so it survives a restart. The website flag `events.enabled` is a database setting (no redeploy); while off, the website refuses grants with `source = event`, so the outbox drains to nothing |
| Achievement-based events | The quick wins run on seasonal achievements, outside the event runtime: they stop by retiring the achievement from the admin page |
| `/arffornia event grant <player> <tier>` | Manual grant with a reason, logged (027 "Admin mistakes") |
| Website admin page | Same actions, plus `event_result` entry and grant revoke (ledger reason `event_revoke`) |
| Alerts | Grafana alert if grants per minute exceed 10 x the rehearsal rate, or TPS under 15 in an event zone |

The mod keeps the last event file on disk, so a website outage does not stop a running event; it stops
granting until the outbox drains.

### 9. Metrics and review

| Metric | Source |
|---|---|
| Participants, completion per goal, per stage | Website, `event_participations` |
| Arffs, XP and keys granted | Ledgers, filter `source = event` |
| Return rate: players active in the 7 days after vs before | Website |
| TPS and errors during the event | Prometheus (`arffornia_event_*` counters in the mod) |
| Comments | Discord thread, one question: "What would you change?" |

Two days after the end, an agent drafts `docs/events/reviews/<key>.md` (what happened, numbers, what to
keep, what to change) with the `postmortem` skill's layout, and updates the I/E/R scores of the catalogue.
The next event's file must cite the last review.

### Cadence

| Rhythm | What |
|---|---|
| Daily | Orders |
| Weekly | Team contract; the Orbital Directive once it exists |
| Monthly | One larger event from the catalogue |
| Seasonal | Winter, spring, Halloween, the server's anniversary |

## Part 4. Player experience

**In game (EN / FR)**

1. **Login.** If there are new orders, one quiet chat line: "3 new orders on your path board (P)" /
   « 3 nouveaux ordres sur ton tableau de voie (P) ». No pop-up.
2. **Path screen, key `P`.** A new tab **Orders · Ordres du jour** beside the path quests. Today's
   3 cards, then the saved orders in a folded list ("Saved: +6", opens on click). Each card: icon of the target, one line ("Craft 16 andesite alloy"), a progress bar, the reward
   ("+30 Workshop XP · +20 Arffs ⟁"), buttons Track, Reroll ("Rerolls left: 2") and Abandon. Above the
   cards: "Today: 3 · Saved: +6", and before 10 minutes of play that day "Orders count after 10 minutes of
   play" / « Les ordres comptent après 10 minutes de jeu ». Under them, the **Team contract · Contrat d'équipe** card with its
   Bronze, Silver and Gold bar and who helped. A third tab, **Events · Événements**, shows the same as the
   Event board, so nobody walks to spawn to see what is on.
3. **Tracker.** A tracked order shows a one-line tracker under the toasts, hidden in the tutorial plot.
4. **Completion.** The 027 toast: "Order done · +30 Workshop XP · +20 Arffs" / « Ordre accompli · +30 XP Atelier · +20 Arffs ».
5. **Event board · Tableau des événements.** A block at the Station: live and next events, server goal
   bars, tier rewards, the next raid session time. Right-click opens the same view as the website page.
6. **Live event.** One chat line at start. In a raid zone, a boss bar: "Boss Night · Nuit du boss, 12 min".

**Website**

- **Profile:** Orders panel (today's and saved orders, Order Runner badge progress), and the team contract.
- **/events · /evenements:** calendar, ICS link, one card per event: dates, what to do, rewards,
  the server bar, past events with their review summary.
- **Home:** one banner while an event is live.

**Names.** Players see three words for goals: **quests** (path, once), **orders** (daily, repeat) and
**events** (dated). Contracts and the Directive show inside the Orders and Events tabs.

| EN | FR |
|---|---|
| Daily orders | Ordres du jour |
| Open order | Ordre libre |
| Saved orders | Ordres en réserve |
| Elite order | Ordre d'élite |
| Mastery star | Étoile de maîtrise |
| Team contract | Contrat d'équipe |
| Order Runner (badge) | Coursier des ordres |
| Event board | Tableau des événements |
| Orbital Directive | Directive orbitale |

## Decisions

Decided by Brian, chat with orchestrator, 2026-12-16 ~23:30: every recommendation below is accepted.

| # | Question | Decision |
|---|---|---|
| D1 | Daily orders: how many, and are missed days kept? | **3 a day, 2 from the active path and 1 open; missed orders saved up to one week (21); 1 reroll a day; no streak.** A 1-hour, 4-day player loses nothing if they come back within a week |
| D2 | Level 5 pacing: add quests, lower 3,000, or let orders fill the gap? | **Keep 3,000; orders fill it** (about a week for a casual player). Add one late quest to Grower anyway, its gap is the largest (350) |
| D3 | Rewards per order, and keys from events | **30 path XP and 20 Arffs per order**, to the order's path: about 13 % more Arffs a day for a regular player, watched by 008's faucet alert. **Events give no crate keys.** 024 caps keys at 15 over the whole catalogue, 13 are used today, and events recur every year, so any event key would fill it for good; keys keep their other sources (login streak, votes, stage completion, achievements outside events). Amends spec 024 D3 for event winners: `arffornia:champion` loses its legendary key (work item 19) |
| D4 | Team contracts | **Yes, weekly, no deadline**, paid to members present at the opening who added at least 5 % of Bronze (see Team contract). Gives teams a shared goal besides milestones |
| D5 | Competitive formats | **Contests by vote with cosmetic-only prizes and a participation badge for all. No ranking on resources or speed.** Fits "chill server for friends" |
| D6 | AI in events | **Authoring time only for the first season**: AI drafts lore, riddles, puzzles and layouts, reviewed before release. No live AI chat with players (minors, cost, prompt injection) |

## Work breakdown

Effort: S under a day, M one to three days, L about a week.

| # | Title | Repo | Acceptance | Effort | After |
|---|---|---|---|---|---|
| 1 | This spec | docs | Brian answers D1 to D6 (done 2026-12-16) | S | |
| 2 | QW1 Winter Lights 2026 | Website (achievement data) | Achievements seeded before 20 December; each criterion checked by `AchievementLint`; news FR/EN | S | |
| 3 | QW2 to QW8 | Website data, admin, hand builds | Each through the rehearsal checklist by hand | S each | 2 |
| 4 | `in_zone` condition backed by `PlacedZones`, and a `zone_entered` trigger | Mods | GameTest: inside counts, outside does not | M | |
| 5 | Boss Night v1: `ArenaLoan` attachment, keep-inventory in the arena | Mods | GameTest: kit given at the door, removed at the exit and on death, nothing kept; teleports still allowed | L | 4 |
| 6 | `PostToDiscord` job with an events webhook, and the `/events` page | Website + Provisioning (sops secret; infra is Brian's) | Feature tests; announcement preview | M | |
| 7 | Criteria extensions: `item` on `machine_output`, `biomes_explored` baseline, any-of lists or tags, one team count per output | Mods | GameTests per extension; trigger registry updated | M | |
| 8 | Content facts: recipe depth and earliest stage per item, mobs per biome | Website (`FactsBuilder`) or docs scripts | Determinism test; facts from the live model, not the proposal | M | Website#279 |
| 9 | Order templates, generator and `content:check` order rules | Website | Determinism test; 500 generated orders per path and stage pass the check | L | 8 |
| 10 | Orders runtime: per-player cache, evaluate, outbox, Orders tab, Rerolls, saved orders | Mods | GameTest: an order completes once; reroll; saved orders; offline replay | L | 027 item 7, 7 |
| 11 | Double Arffs multiplier for market and orders | Website | Feature test: x2 inside the window, x1 outside, cap doubled | S | the mod earning Arffs |
| 12 | Team contracts with tiers and membership snapshot | Website + Mods | Contribution batches idempotent; payout once per member and tier; 5 % floor | M | 10 |
| 13 | Event file schema, `events` table, `events:tick`, EV1 to EV14, DB flag `events.enabled` | Website | One failing fixture per rule; grants refused while disabled | L | 8 |
| 14 | Mod event runtime and admin commands, persistent kill switch | Mods | GameTest: pause stops counting; kill stops everything without the website and survives a restart | L | 13 |
| 15 | Event board block and Events tab | Mods | `mc-ui-check` FR/EN; `ux-evaluator` | M | 14 |
| 16 | Event metrics and review template | Website, docs | Counters exported; review drafted after the first event | M | 14 |
| 17 | Orbital Directive (#116) | Mods + Website | Directive target never completes a milestone (GameTest) | L | 14 |
| 18 | First AI-built event: Ghost Signal or Meteor shower | all | Solver proves the chain; rehearsal passes | L | 14, 16 |
| 19 | Drop the legendary key from `arffornia:champion` (D3), version bump | Website (achievement data) | `AchievementLint` passes; key budget recount | S | |
| 20 | One late Grower quest (D2), about 350 XP | Website (`resources/paths/quests.json`) | `paths:seed-quests` passes; Grower reaches level 5 on quests plus orders | S | |

## Research appendix

Short notes from search results, 2026-12-16. Snippets only; numbers marked unverified were not
cross-checked.

| Pattern | Game and fact | Use here | Source |
|---|---|---|---|
| Fixed small daily set | Genshin: 4 daily commissions; since 4.1 Encounter Points can stand in, same cap | 3 orders, any matching play counts | [Sportskeeda](https://sportskeeda.com/esports/genshin-impact-reveals-new-daily-commission-one-click-expedition-features), [Prima](https://primagames.com/gaming/how-to-get-daily-commission-rewards-with-encounter-points-in-genshin-impact) |
| Banked catch-up | Warframe Nightwave: missed weekly acts return as "Recovered", 3 at a time | Saved orders | [Warframe wiki](https://wiki.warframe.com/w/Night_wave) |
| Weekly over daily | Destiny 2 replaced weekly bounties with seasonal challenges and catch-up weeks, framed as less FOMO. Marvel Rivals S3 removed dailies and rolled weeklies over | No streak; contract without deadline | [GamesRadar](https://gamesradar.com/destiny-2-hopes-to-remove-fomo-with-new-weekly-challenges-and-updated-bright-dust-payouts), [PC Gamer](https://www.pcgamer.com/games/third-person-shooter/marvel-rivals-most-exciting-change-in-season-3-is-removing-the-need-to-grind-the-game-every-single-day) |
| Dailies as pests | Survey of 178 players: engagement rewards felt as benefit, FOMO pressure or chore | P4, rewards stay small | [Frommel, Mandryk](https://research-portal.uu.nl/en/publications/daily-quests-or-daily-pests-the-benefits-and-pitfalls-of-engageme/) |
| No-penalty board | Stardew Help Wanted: one request a day, 2-day window, abandon free. Special Orders are weekly and larger | Abandon is free; team contract | [Help Wanted](https://stardewvalleywiki.com/Help_Wanted), [Special Orders](https://stardewvalleywiki.com/Special_Orders) |
| Capped meter | MCC Island Daily Meter, 7 claims; quests capped at 9 (numbers unverified) | Cap on saved orders | [MCC wiki](https://mccisland.wiki/Daily_Meter) |
| Weekly rotations | Deep Rock Galactic: 1 normal and 1 Elite Deep Dive a week; past seasons replayable | Monthly event cadence; seasonal badges come back yearly | [Destructoid](https://www.destructoid.com/deep-rock-galactic-defeats-fomo-by-letting-you-play-old-seasons-whenever-wherever/) |
| Shared seed | Slay the Spire Daily Climb: same seed and modifiers for everyone | Deterministic seed, replayable by support | [PCGamesN](https://www.pcgamesn.com/slay-the-spire/slay-the-spire-daily-challenge) |
| Timed mini-contest | Hypixel SkyBlock Jacob's contest: every hour, 20 minutes, 3 random crops, percentile medals | Rejected: percentile ranking breaks P1 | [SkyBlock wiki](https://hypixelskyblock.minecraft.wiki/w/Jacob's_Farming_Contest) |
| Community goals | Elite Dangerous: global tiers plus percentile bands. Helldivers 2 Major Orders are hand-written; with full participation they are always won | Global tiers only; scale targets to actives | [Elite wiki](https://elite-dangerous.fandom.com/wiki/Community_Goals), [GamesRadar](https://gamesradar.com/games/third-person-shooter/helldivers-2-has-a-major-order-problem-but-the-solution-isnt-simple-because-having-100-percent-participation-means-the-mos-will-always-be-won-and-that-introduces-other-issues) |
| Small-server events | Treasure hunts with themed markers; build contests with peer judging and cosmetic prizes; test event setups on a separate profile | QW2, QW3; rehearsal on the playtest slot | [Tebex blog](https://blog.tebex.io/minecraft-ingame-event-ideas/), [Apex guide](https://apexminecrafthosting.com/guides/general/how-to-run-a-minecraft-event/) |
| Meteor mods (1.21.1, not tested) | OhMyMeteors (`/omm spawn natural`), CuratedEvents (meteors, invasions, caravans) | Candidates for idea 23 through `modpack-change`; own structures otherwise | [OhMyMeteors](https://modrinth.com/mod/ohmymeteors/version/1.0.0+1.21.1), [CuratedEvents](https://www.curseforge.com/minecraft/mc-mods/curatedevents) |
| Kill switch | Live features need a flag that stops them without a redeploy, with observability | `/arffornia event kill`, `events.enabled` | [Unity blog](https://unity.com/blog/ares-interactive-live-service-games) |

Not found: a public write-up of events on a small modded server, and published practice for event
post-mortems. Both are covered here by our own review step.
