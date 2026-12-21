# 033 · Server life: reasons to log in together, stay and come back

| | |
|---|---|
| **Status** | Proposed. Every choice below is marked "agent, under the owner's delegation of 2026-12-21, reversible", except the five in [Choices for the owner](#choices-for-the-owner) |
| **Milestone** | Private demo (5 to 15 players), then beta |
| **Repos** | Arffornia_Mods (most of it), Arffornia_Website (payout, content), docs |
| **Related** | [027](027-player-paths-kits-cosmetic-economy.md) paths, kits, Arffs · [030](030-daily-orders-and-live-events.md) orders and events · [024](024-achievements-and-badges.md) badges · [020](020-crates-and-keys.md) crates · [025](025-space-elevator-and-builder.md) Elevator · [ADR-0017](../decisions/0017-milestones-complete-in-the-space-elevator.md), [ADR-0018](../decisions/0018-sell-cosmetic-currency-only.md) · issues [#33](https://github.com/Arffornia/docs/issues/33), [#107](https://github.com/Arffornia/docs/issues/107), [#116](https://github.com/Arffornia/docs/issues/116), [#135](https://github.com/Arffornia/docs/issues/135), [#136](https://github.com/Arffornia/docs/issues/136) |

## Summary

Specs 020, 024, 027 and 030 already design rewards, paths, orders and 33 events. Much of the website half
exists. Players see almost none of it, because the game half is missing. This spec adds little and cuts a lot:
it picks the **four things** that make a small server feel alive, sizes them for 3 to 20 players, and orders
the work.

1. **Live launch.** When a team opens a stage, every connected player sees and hears it.
2. **Orbital contract.** One shared delivery goal a week.
3. **Paths in game.** Pick a path, get its kit, do its first quests, wear its title.
4. **While you were away.** Five lines at login, ending with what to do next.

Everything else is *should* or *later* ([cut line](#demo-cut-line)).

## What exists today

Read on `origin/main` on 2026-12-22 (Mods `d79b525f`, Website `82e7269`).

| Piece | State |
|---|---|
| Paths, XP, level kits, quests, Arffs ledger, cosmetics, wardrobe | Website API and data only. **The mod has no path, quest, wallet or title code** |
| Path kits | **Cannot be delivered.** Each level holds a `cosmetic` entry, which the mod's `RewardEntry` does not know. `RewardPlanner` refuses a whole reward when one entry is unsupported or one item is missing from the pack. 027 says a bad entry is skipped |
| Stage opening | `Progressions.store` detects it, gives stage keys and plays the ring on the team's own Elevator. Nobody else is told |
| Milestone delivery | Chat line to everyone; a capsule climbs the Station tether, seen within 256 blocks (`TetherLaunches`) |
| Station | Safe zone, `/station`, compass, tether, crates, event stage, **10 empty stalls** (`stall_sign` slots) |
| Achievements | 46 entries, toast, firework, website wall, `event_goer` badge |
| Orders, team contracts, event runtime (030) | Designed, not built |
| Content check | [Website#279](https://github.com/Arffornia/Arffornia_Website/pull/279), open |
| Payments | Stripe code on the website. The demo sells nothing |

## The player's life

| Moment | Exists | Missing | We add |
|---|---|---|---|
| First join | Tour, first steps, compass, 16 cooked beef | A human sign; a path | Path choice at the tour's end; a **Say welcome** button for the others (should) |
| First evening | Milestones, Elevator, crafting locks | A small personal goal; a sign that others exist | Path kit, four early quests, title; other teams' launches |
| First week | Streak, crates, badges | A reason to come back that is not a chore | The contract: one crate is about 8 minutes |
| In a team | FTB Teams, shared stages, stage keys | A moment that belongs to the team | The team's own launch, held until one member is online |
| After an absence | Streak and reward lines | What changed, what to do now | While you were away |
| End of progression | Nothing past the demo's last module | An honest answer | Contracts and open days go on. We do not add an endless grind |

## Principles

| # | Principle |
|---|---|
| P1 | Nothing here completes a milestone or gates one (ADR-0017). The contract never touches the Elevator's storage |
| P2 | Nothing requires being online at a given time. Being there is nicer, never richer. Admin-run events are the one exception, and they pay a badge |
| P3 | No loss is ever shown: no "you missed", no countdown to a lost reward |
| P4 | Works for 3 players, holds for 20 |
| P5 | The game runs it, the website records and pays it. With the website down, play goes on and payouts wait |
| P6 | No ranking on speed or resources (030 D5). No crate key from contracts or events (030 D3) |
| P7 | **No generative AI at runtime.** It would add cost, latency and a moderation risk with players' text, for lines a template writes as well. AI drafts content ahead of time, reviewed (030 D6) |

## 1. Live launch (must, M)

**Story.** Léa sorts chests. A chat line says "Les Boulons launch towards stage 2 in 30 s · [Watch from the
Station]". She keeps working. A low rumble, a line of light climbs over the hills in the direction of their
base, and a small card shows the team's name. She types "gg".

| Rule | Value |
|---|---|
| Trigger | A real progression opens a stage, in `Progressions.store`, next to `StageKeys`. Never a tutorial plot. Several stages at once make one launch, the highest |
| When | 30 s after a team member is online outside a tutorial plot. If the team is offline, the launch waits for its next login |
| Before | One chat line to all. The link runs `/station` (existing 3 s warm-up) |
| Launch, everyone | One packet per player. The client draws a streak at a fixed distance, towards the Elevator, for 12 s; a low sound; a 5 s card with team and stage |
| Launch, near | The Elevator's `stage_up_<n>` animation moves from "stage detected" to this instant. The Station tether sends its capsule |
| No sky (cave, other dimension) | Card and sound only |
| Never | No camera, no screen, no teleport, no title across the view, no server entity |
| Spacing | At least 5 minutes between launches. More waiting teams launch together, on one card |
| Name | The FTB party's name, or "a solo player", read from the `StageKeyLedger` roster when the launch is queued |
| Setting | `launchShow`: `full`, `card`, `off`. A menu open means `card` |
| Comfort | Fades of 0.5 s or more, no flashing, sound on the ambient slider |

**Data.** SavedData `arffornia_stage_launches`: progression, stage, name, Elevator position,
state (`waiting`, `counting`, `done`), unique on progression and stage. `ClientboundStageLaunchPacket(team, stage, dimension, x, z)`. No website change.

| Failure | Behaviour |
|---|---|
| Website down | A stage only opens on the website's answer, so the launch comes with it |
| Crash in the countdown | `counting` goes back to `waiting` at start; it plays again |
| Many stages found at once after an outage | Grouped launch, not a series |
| Progression reset by an admin | Its rows are removed |
| Shader pack hides the streak | Card and sound remain. To check with the pack's default shader |

**Replay.** A team opens two or three stages in the demo, so most players miss most launches. The recap line of a
launch carries **[See it]**: the server sends that player the same packet again.

**Tests.** GameTests: one launch per stage, none for a sandbox id, held while offline, grouped, restart in the
countdown. Client: screenshots near, far, cave and Nether, FR and EN; frame time within spec 032's budget.

## 2. Orbital contract (must, L)

**Story.** Monday, the Station board reads "Bread for the orbital crew · 25 crates". Tom drops one crate on his
way to the market. Each evening at 20:00 a capsule takes part of the hold. On Wednesday the goal is reached, a
lamp lights on the plaza for good, and everyone who brought a crate is paid, including Inès, who
brings hers on Saturday.

This replaces the *Orbital Directive* of 030 (idea 9, work item 17) and its 40 % and three-team caps, which do
not fit three players. The *team contract* of 030 waits until after the demo: two contracts would confuse.

| Rule | Value |
|---|---|
| Unit | The **crate**: a fixed number of one item, about 8 minutes of work by hand |
| Goal | **5 crates per active player**. Active: 30 minutes played in the last 7 days. At least 3, at most 40 players |
| Opens | Monday 18:00 Europe/Paris, if hold and lifted cover the last goal. What is left in the hold goes up first, so crates brought on Saturday do not delay the next contract. An admin can open one at any time with a player count, needed for the first |
| Deliver | Right-click the **cargo dock** at the Station: it takes the item from the inventory. Sneak for one crate only |
| Hold | What is delivered waits in the hold. **At 20:00 each day the Station lifts at most `ceil(goal / 3)` crates**, on the current goal. The rest goes up on the next days by itself |
| Share | Until Thursday 20:00 one player may bring a third of the goal at most, so a full warehouse does not end the work on Monday. Then the limit goes: one player alone can still finish |
| Full hold | Once hold and lifted cover the goal, the dock takes only a first crate from players who have none in |
| Reward | Every player who brought one crate, before or after the goal is reached, until the next contract opens. Paid at the last lift, or at once for a later crate |
| Not reached by Monday | It stays open. The goal may shrink to the current active count, never grow. Nothing is lost |

**Why these numbers.** One third a day means three lifts at least, whoever comes.

| Active | Goal | Everyone comes | A third come | Earliest end |
|---|---|---|---|---|
| 3 | 15 crates | 40 min each | 2 h for one player, ending after Thursday | Wednesday 20:00 |
| 8 | 40 | 40 min each | 2 h each | Wednesday 20:00 |
| 20 | 100 | 40 min each | 2 h each | Wednesday 20:00 |

Factories make crates faster, which is the point. They cannot make the week shorter than three lifts, and
one player cannot take the whole goal in the first days.

**First goods.** All exist in the 2026-12-16 dump, none is locked by a milestone, none needs a mod outside the
demo. Crate sizes are estimates, to measure in step 5.

| Order | Item | Crate | | Order | Item | Crate |
|---|---|---|---|---|---|---|
| 1 | `minecraft:bread` | 16 | | 4 | `minecraft:brick` | 48 |
| 2 | `minecraft:glass` | 64 | | 5 | `minecraft:paper` | 48 |
| 3 | `create:andesite_alloy` | 32 | | 6 | `minecraft:charcoal` | 48 |

Andesite alloy is third because the first milestone also asks for it.

**Reward.** 150 Arffs (5 % of a regular week, 027), 32 decorative blocks named in the
contract file, and a badge ladder at 1, 4 and 12 contracts. A player with an active path also
gets 100 path XP; without one, none. No key, no progression item. For the server: one of
12 plaza lamps stays lit.

**Data and API**

| Piece | Detail |
|---|---|
| `data/arffornia/arffornia_contract/<key>.json` | item, crate size, decor, texts FR and EN. Loaded like crates; a bad file is skipped and logged |
| SavedData `arffornia_contract` | id, key, goal, hold, lifted, last lift date, crates per player, lamps |
| SavedData `arffornia_activity` | seconds per player and UTC day, 8 days, written in `PlaytimeTracker.record` before its early return for fake backends |
| `PUT /api/contracts/{id}` | Game server role. Whole state, stamped in epoch milliseconds; an older stamp does not change the public figures. **Players to pay are always merged, whatever the stamp**, so a world restored after a crash loses no payout. One `RewardGrants` row each (Arffs, decor), key `contract:<id>:<user>`. The XP is a separate `PathProgress::grantXp` call with a new source `contract`; its refusal never undoes the rest |
| `GET /api/contracts/current` | Public: item, goal, lifted, crate and player **counts**. No names |
| Commands | `/arffornia contract open <key> [players]`, `status`, `close`, `credit <player> <crates>` (op 2, logged) |

| Failure | Behaviour |
|---|---|
| Website down | Delivering and lifting go on. State and payouts are resent, as `ProgressionEventOutbox` does |
| Server off at 20:00 | One lift per missed evening at the next start |
| Crash | World and players are saved together every 5 minutes. A player who left just before the crash can lose a delivery: `credit` repairs it |
| Empty server | No active player in 7 days: no new contract opens |
| Goal set too high | It shrinks on Monday |
| Item missing from the pack | The file is skipped, the next one is used |

**Tests.** GameTests: goal for 2, 3, 20 and 60 players; exactly three lifts for goals of 15, 25, 40 and 100; Saturday crates and the
Monday opening; the share limit before and after Thursday; restart across two
evenings; first crate after the goal; **a contract with a milestone's own item leaves the milestone and the
Elevator untouched**. Website: replay pays once, an old stamp still pays a new player,
no path means no XP, unknown player skipped.

**Then (should, M): the team dock.** The same block, craftable, linked to the team as machines are. It accepts
pipes, belts and AE2, so a factory can feed the contract. Each full crate counts for a member who has none yet.

## 3. Paths in game: kits, quests, titles (must, L)

This is 027's work items 7 and 10 (titles only), plus the kit fix. The rules of 027 stand: four paths, 24 h
between switches, XP kept, kits once per level.

**Story.** At the end of the tour Tom picks Workshop. He gets goggles, reads "Bricoleur" beside his name, and
sees four small quests. Two later he is "Mécanicien".

**Delivery fix first (S).** The mod accepts `currency` and `cosmetic` entries as "already applied by the
website". For `path_level` and tutorial rewards only, it skips an item absent from the pack with a warning and
delivers the rest. A reward with nothing deliverable stays pending. Shop, vote and streak rewards keep today's strict rule.

**One catalogue, two packs.** The demo pack holds only Create, AE2, Ars Nouveau, Farmer's Delight, Mekanism,
Mystical Agriculture, Arffornia and vanilla, plus unconfirmed utilities. The mod hides a quest whose target is
not registered. Levels 1 and 2 use only this core, checked by a new `content:check` rule.

| Path | Kit 1 | Kit 2 |
|---|---|---|
| Workshop | `create:wrench` 1, `create:goggles` 1, `create:shaft` 16, `create:cogwheel` 8 | `mekanism:configurator` 1, `ae2:certus_quartz_wrench` 1, `create:clipboard` 1, `create:andesite_funnel` 8 |
| Arcane | `ars_nouveau:worn_notebook` 1, `ars_nouveau:source_gem` 8, `minecraft:book` 1 | `minecraft:lapis_lazuli` 32, `minecraft:amethyst_shard` 16, `ars_nouveau:magebloom_crop` 4 |
| Grower | `farmersdelight:flint_knife` 1, `tomato_seeds` 8, `cabbage_seeds` 8, `rice` 8, `minecraft:beetroot_seeds` 8, `minecraft:bone_meal` 32 | `mysticalagriculture:watering_can` 1, `farmersdelight:rich_soil` 16, `organic_compost` 8, `basket` 1 |
| Frontier | `minecraft:spyglass` 1, `minecraft:map` 1, `minecraft:oak_chest_boat` 1, `minecraft:torch` 32 | `minecraft:compass` 1, `minecraft:map` 4, `minecraft:lead` 2, `minecraft:golden_carrot` 16 |

| Path | Early quests, 50 XP | Mid quests, 150 XP |
|---|---|---|
| Workshop | **16 machine outputs** · 64 `create:andesite_alloy` · **16 `create:cogwheel`** · place `create:water_wheel` (after its milestone) | 1,000 machine outputs · place `ae2:inscriber` · **place `ae2:drive`** (after their milestone) |
| Arcane | Craft `ars_nouveau:novice_spell_book` · 16 `ars_nouveau:sourceberry_bush` · **craft `ars_nouveau:dowsing_rod`** · **place `ars_nouveau:source_jar`** | Place `ars_nouveau:scribes_table` · **place `ars_nouveau:imbuement_chamber`** (stage 2) · **place `ars_nouveau:agronomic_sourcelink`** |
| Grower | 32 `farmersdelight:tomato` · 16 `farmersdelight:straw` · craft `farmersdelight:mixed_salad` · **craft `farmersdelight:skillet`** | 64 `mysticalagriculture:inferium_essence` · place `mysticalagriculture:infusion_altar` · **place `farmersdelight:cooking_pot`** (stage 2) |
| Frontier | 10 biomes · **sleep in a bed** · **trade with a villager** · **enter the Nether** | 30 biomes · **find a fortress** · **find a bastion** |

**Bold** is new; the rest is in `quests.json`. Two early quests and the tour give level 2, in the first evening.

Problems found in the current content, fixed by this list:

- Workshop kits 1 and 2 and Arcane kits 1 and 2 hold items from mods absent from the demo (`pipez`, `powah`,
  `occultism`), so today they would never arrive.
- *Right tools* asks to craft goggles. That needs a gold sheet, so the press of the third milestone, and the kit
  already gives goggles. It goes back to draft.
- Arcane kit 1 gives the spell book that *First grimoire* asks to craft. The kit now gives its ingredients' start.
- *First Smelter* fires only for the player who forms it, so a teammate could never finish it. Machine outputs
  count for every online member.
- *Stew pot* listens to a craft event that the cooking pot does not seem to fire (read in the jar, not tested).
- *Little helper* is listed as free, but its recipe needs the enchanting apparatus, a stage 3 block in the demo.

**Quest runtime.** `TriggerBus` and `Criteria` as for achievements; an outbox on the `AchievementOutbox` pattern
to `POST players/{uuid}/paths/xp`; the catalogue cached on disk. When a quest becomes active, facts that fire
only once (advancements, biome count) are **checked at once**, or a player who already saw the Nether could never finish.
Crop quests count what is picked up from the ground, and their text says so. Dropping and picking up again can
cheat them; for 50 XP once, we accept it. `Criteria.matches` takes an `AchievementDef` today and must first accept
a quest.

**Screen.** Key `Ctrl+P` (027 said `P`, which Minecraft uses for social interactions): path, level bar, open quests, a Track button. The tour's end opens the same screen to
choose, with "Later". No website page is needed.

| Failure | Behaviour |
|---|---|
| Website down at the choice | "Not now, try again in a minute"; nothing is lost |
| Website down at a quest | Progress and completion are kept in the world, then sent. A path switch waits until they are, because the website refuses a quest of a path that is no longer active |
| Crash after a completion | The completion is sent again; the key pays once |
| Kit too large for the inventory | Existing rule: it waits for `/claim_reward` |

**Tests.** GameTests: kit with a cosmetic and an unknown item arrives; quest completes once; already earned
advancement; offline then replay; switch refused in the cooldown. Screens through `gui-lint` and `ux-evaluator`, FR and EN.

## 4. While you were away (must, M)

**Story.** Inès comes back after nine days. Ten seconds after joining:

> **While you were away (9 days)**
> Your team: Tom delivered *Water power* and *First automation*.
> Les Boulons reached stage 2. [See it]
> Orbital contract: glass, 12 of 25 crates. One crate is enough to share the reward.
> Next for your team: *First electricity*. [Open the graph]

| Rule | Value |
|---|---|
| Shown when | 12 hours or more since the last session. After the reward lines, never in a tutorial plot |
| Size | At most 5 lines; `/recap` shows up to 20 |
| Order | Own team, other teams' stages, contract, event results, next step |
| Nothing happened | Only the contract and the next step |
| Words | Facts and one next step. Never what was lost |

**Data.** SavedData `arffornia_chronicle`: time, type, progression, player, key. Types: milestone, stage, contract
opened or done, event result. 60 days, 2,000 rows. Written where these things already happen. The last session
is `PLAYTIME_COUNTED_UNTIL`, read inside `PlaytimeTracker.onLogin` before it is overwritten; 0 means a first join
and no recap. No website call, so it works offline.

**Privacy.** Members of a team see each other's names. Others see the team name only; a player without a team is
"a solo player". The website gets nothing new. An account reset removes the player's id from the rows.

**Tests.** GameTests: 11 h and 13 h; order and limit; a player who changed team sees the new team only; names
hidden across teams; empty chronicle; pruning.

## 5. Roles and what is visible (titles must, rest should or later)

| Kind | Where it comes from | What others see | Demo |
|---|---|---|---|
| Staff | LuckPerms group `staff`, set by hand. Keycloak sync (009) waits until there are several staff | `[Staff]` before the name, `arffornia:staff` badge | Yes |
| Specialty title | Active path and level (027): Engineer, Mage, Master Farmer, Explorer | The level name beside the name in chat and tab, in the reader's language | Yes |
| Supporter | Supporter pack (027), sold as cosmetics | A small star after the name, title and kit of 027 | Not sold in the demo |

This settles #135: no second system that computes titles from play, since path levels already do. One title at a
time, nothing above heads. Titles give no bonus. Better Forge Chat Reborn formats chat and tab from LuckPerms
text, which cannot be translated per reader. The step starts by checking whether both can work; if
not, our formatter replaces it.

## 6. Two events, one command each (should)

`/arffornia event start <key>`, `status`, `stop` (op 2), the names 030 reserved. State is saved, one event at a
time. This is not 030's generic runtime; it can move there later. Each participant gets the existing `event_goer`
badge and at most 50 Arffs a day.

**Express cargo · Chargement express (M, after the contract).** The server against the clock, never player
against player: a race between teams would break 030 D5.

| Rule | Value |
|---|---|
| Length | 20 minutes, boss bar, 2 players or more |
| Goal | 4 goods drawn from 12 basic ones, about 5 minutes of work per player online at the start, delivered at the dock |
| Won | Fireworks at the Station. Lost: "87 %, next time", same badge |
| Crash or restart | The clock keeps the time left |

**Factory open day · Portes ouvertes (L).** An evening of about 45 minutes. `/openday enter` where visitors should
arrive, in the player's own claim. Then a tour of up to 8 entries, 3 minutes each, with a **[Visit]** link, never
a forced teleport. Then a vote.

| Rule | Value |
|---|---|
| Vote | Most ingenious, most beautiful, funniest. One each, not for one's own team. Ballots erased after the count |
| Awards | One award per entry at most, ties shared, so small groups all get something. Badge only |
| Fewer than 3 entries | Tour without a vote |
| Safety | FTB claims protect the base. The way home is saved, and restored at the end, on `/openday home` or at next login |

## 7. Market and shop

**Shop.** Exists on the website: Arffs buy cosmetics only. In the demo real money stays off. Hats and backs do not
render in game yet, so the shop shows only titles and name colours until they do.

Rules quoted in [research B](../research/opportunity-landscape-2026-12/B-monetization.md) that bind us: cosmetics may be sold "except for
capes"; a virtual currency must have "no real-world value" and never be cashed out; donors get nothing "that only
they can use", so supporter goods are purchases; content and prices are visible "before a person joins".

**Barter stalls (later, M).** The ten stalls exist. A stall block holds an offer: *I give 16 of A, I want 8 of B*,
with stock from its own chest. No Arffs, no tax, no price history, so no inflation. The swap is one operation on
the server thread. One stall per team; after 14 days without a visit it empties to its owner's `LootStash`.
Build it once **four teams** are active: below that, chat does it better.

## 8. Bolder ideas

| Idea | What it is | Cost | Lag | Verdict |
|---|---|---|---|---|
| **Constellation** | Each team owns a star in the night sky, brighter with each stage. A spyglass shows its name. The launch streak ends there. Teams who are offline are still visible | M | One small draw per team; shaders may hide it | **First.** Cheap, ours, and it makes a small server feel inhabited |
| **Orbital parcels** | Send up to 9 stacks from your Elevator to another team's, with one of ten ready-made notes. It lands when they are online | L | None: a saved list and the existing capsule | After the demo. Needs care against lost items |
| **The Ring** | Each finished contract adds a segment to a ring above the Station, visible from far | M, mostly art | Static blocks | Replaces the lamps if contracts work |

## Demo cut line

| Must | Should, in this order | Later |
|---|---|---|
| Live launch | Express cargo | Barter stalls |
| Orbital contract | Team dock | Supporter sales |
| Paths in game | Constellation | Daily orders, team contracts (030) |
| While you were away | Factory open day, Say welcome | Orbital parcels, the Ring, Keycloak sync |

*Say welcome* (S): on a first join, others get one link that sends one ready-made greeting. No reward, so no spam.

## Build order

One agent and under 100 turns each; one PR per repo. Steps 1 to 3 give something to show early.

| # | Step | Repo | Size | After | Done when |
|---|---|---|---|---|---|
| 1 | Reward delivery accepts website entries and skips unknown items | Mods | S | | A path kit arrives in a GameTest |
| 2 | Launch, server: queue, countdown, chat | Mods | S | | Launch GameTests |
| 3 | Launch, client: streak, card, sound, setting | Mods | M | 2 | Screenshots judged by `ux-evaluator` |
| 4 | Chronicle and recap: milestones, launches, replay | Mods | M | 3 | Recap GameTests |
| 5 | Contract, rules: files, state, activity, lifts, commands, chronicle rows | Mods | M | 4 | Contract GameTests; crate times measured |
| 6 | Dock and board models, lamps, Station slots for them | Assets, then Mods | M | | Zone check and screenshots |
| 7 | Contract, Station: dock, board text, capsule, lamps | Mods | M | 5, 6 | Screenshots; delivery GameTest |
| 8 | Contract, website: state, payout, badge, card | Website | M | 5 | Feature tests |
| 9 | Contract, mod outbox | Mods | S | 1, 5, 8 | Outage and crash GameTests |
| 10 | Kits, quests and the core-mods rule | Website | S | Website#279 | `content:check` green |
| 11 | Path state and path screen, tour-end choice | Mods | M | 1 | Screen checks |
| 12 | `Criteria` accepts quests; achievements unchanged | Mods | S | | Achievement GameTests still green |
| 13 | Quest runtime and outbox | Mods | M | 10, 11, 12 | Quest GameTests |
| 14 | Titles and staff mark | Mods | S | 11 | Two languages on one server |
| 15 | Staff group and chat formatter settings | Provisioning | S | 14 | Config test |
| 16 | Rehearsal on the test slot: 3 fake players, one short week, website cut once | Playtest | M | 1 to 15 | Report with screenshots; bugs filed |
| 17 | Express cargo | Mods | M | 7 | Event GameTests |
| 18 | Team dock | Mods | M | 7 | Pipe and AE2 GameTests |
| 19 | Constellation | Mods | M | 3 | Screenshots, frame time |
| 20 | Open day: entries, visits, way home | Mods | M | 17 | Visit GameTests |
| 21 | Open day: votes and awards | Mods | M | 20 | Vote GameTests |

If time runs out, rehearse after 9: launch, recap and contract stand without the paths.

**Outside this spec, needed for the demo:** the reward lost on a crash (N3b of the night plan), the progression
proof (N2b), and the test slot open to more than one account.

## Choices for the owner

| # | Question | Recommendation |
|---|---|---|
| Q1 | The launch in the sky: a thin quiet streak, or a wide show? | **Quiet but tall.** Two images will come with step 3 |
| Q2 | The name: *Contrat orbital*, or another? | **Contrat orbital** |
| Q3 | The login streak resets after one missed day (020), which pushes people to log in. Pause it instead? | **Pause it** |
| Q4 | You accepted daily orders and team contracts on 2026-12-16 (030 D1, D4). Hold both until after the demo? | **Yes.** The weekly contract and path quests come first |
| Q5 | Which bold idea first? | **Constellation** |

## Decisions taken

Agent, under the owner's delegation of 2026-12-21, reversible.

| # | Decision |
|---|---|
| A1 | Four musts, and nothing else before the rehearsal |
| A2 | The Orbital contract replaces 030's Orbital Directive and its caps; holding team contracts and daily orders is Q4 |
| A3 | Five crates per active player, a third lifted a day, a third per player until Thursday, one crate for the reward |
| A4 | Specialty titles are path levels; #135's computed titles are dropped |
| A5 | One quest catalogue for both packs; levels 1 and 2 use core mods only |
| A6 | The delivery race is cooperative |
| A7 | Barter stalls wait for four active teams |
| A8 | No generative AI at runtime |
| A9 | No real money in the demo, as today |
| A10 | The path screen opens with `Ctrl+P`, not 027's `P` |
