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
2. **Weekly contract.** One shared goal a week, filled by playing.
3. **Paths in game.** Pick a path, get its kit, do its first quests, wear its title.
4. **While you were away.** Five lines at login, ending with what to do next.

Everything else is *should* or *later* ([cut line](#demo-cut-line)).

## What exists today

Read on `origin/main` on 2026-12-24 (Mods `8ae89a34`, Website `3e5dba2`).

| Piece | State |
|---|---|
| Paths, quests, titles | **In the game**: choice screen, "My path", quests counted and sent once ([Mods#303](https://github.com/Arffornia/Arffornia_Mods/pull/303), [#305](https://github.com/Arffornia/Arffornia_Mods/pull/305)). Not played yet against a real website |
| Path kits | **Delivered**: website entries are accepted and an item missing from the pack is skipped ([Mods#262](https://github.com/Arffornia/Arffornia_Mods/pull/262)). A crash during a claim loses nothing ([#263](https://github.com/Arffornia/Arffornia_Mods/pull/263), [#265](https://github.com/Arffornia/Arffornia_Mods/pull/265)) |
| Quest and kit content | Every path reaches level 5 with the demo pack ([Website#279](https://github.com/Arffornia/Arffornia_Website/pull/279), [#317](https://github.com/Arffornia/Arffornia_Website/pull/317)); `content:check` guards it |
| Weekly contract | Website half on `main`, **off by default** ([Website#299](https://github.com/Arffornia/Arffornia_Website/pull/299), [#321](https://github.com/Arffornia/Arffornia_Website/pull/321)). Mod half in draft ([Mods#311](https://github.com/Arffornia/Arffornia_Mods/pull/311)) |
| Live launch | The rocket has its own launch, seen from near ([Mods#310](https://github.com/Arffornia/Arffornia_Mods/pull/310)). Seen from up to 1024 blocks: in review ([Mods#384](https://github.com/Arffornia/Arffornia_Mods/pull/384)). No announcement to the whole server, no card, no spacing between launches |
| While you were away | Website endpoint on `main`, **off by default** ([Website#300](https://github.com/Arffornia/Arffornia_Website/pull/300)). Nothing in the mod |
| Stage opening | `Progressions.store` detects it, gives stage keys and plays the ring on the team's own Elevator. Nobody else is told |
| Station | Safe zone, `/station`, compass, tether, crates, event stage, **10 empty stalls** (`stall_sign` slots) |
| Orders, team contracts, event runtime (030) | Designed, not built |
| Payments | Stripe code on the website. The demo sells nothing |

## The player's life

| Moment | Exists | Missing | We add |
|---|---|---|---|
| First join | Tour, first steps, compass, 16 cooked beef | A human sign; a path | Path choice at the tour's end; a **Say welcome** button for the others (should) |
| First evening | Milestones, Elevator, crafting locks | A small personal goal; a sign that others exist | Path kit, four early quests, title; other teams' launches |
| First week | Streak, crates, badges | A reason to come back that is not a chore | The contract: one share is about 8 minutes |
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

**Partly built.** [Mods#384](https://github.com/Arffornia/Arffornia_Mods/pull/384), in review on 2026-12-29, shows the real rocket to every player of the same dimension
within 1024 blocks, with one line that says where to look. It replaces the streak and the timing of the table below: the show starts
when the team launches from the console, as the owner asked on 2026-12-24. The chat line, the card, the spacing between launches
and the replay are not built; decide on them after the first evening, once we know whether players miss launches.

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

## 2. Weekly contract (must, L)

**Story.** Monday evening, the home page and the game say "Bread for the orbital crew · 15 shares". Tom bakes 16
loaves for his own team: that is one share. Each evening at 20:00 a third of the goal at most is locked in. On
Wednesday the goal is reached. Everyone with a share is paid, including Inès, who does hers on Saturday.

This replaces the *Orbital Directive* of 030 (idea 9, work item 17). The *team contract* of 030 waits until after the
demo: two contracts would confuse. The first version of this section asked for crates brought to a dock. It was
dropped on 2026-12-24: the dock does not exist, and counting what players already do needs no block, takes no item
and cannot lose one.

The rules, the API and the counting rules live with the code: `docs/api/contracts.md` in Arffornia_Website. In short:

| Rule | Value |
|---|---|
| Unit | The **share**: a small task by one player, such as 16 loaves crafted or 8 zombies defeated. About 8 minutes, an estimate never measured |
| Goal | 5 shares per active player (30 minutes played in the last 7 days), counted for 3 players at least and 40 at most |
| One player | Counts for half of the goal at most, on any day. Two players are always enough, one never is |
| Opens | Monday 18:00 Europe/Paris. A contract that asks for a stage one active player has not reached is skipped |
| Evening step | Every day at 20:00, at most a third of the goal is locked in, so three evenings at least |
| Reward | One share earns all of it: 150 Arffs, 32 decorative blocks, 100 path XP. More shares earn nothing more. No key, no progression item |
| Paid | When the goal is locked in, and on the first Monday at the latest |
| Not reached by Monday | One more week. The goal may shrink, never grow. The second Monday closes it |
| What counts | `item_crafted` and `entity_killed` only, by a real player outside creative and tutorial plots. No machine, no Deployer, no AE2 autocrafting |

| Failure | Behaviour |
|---|---|
| Website down | Shares are counted, written with the world and sent later under the same number, so none counts twice |
| Server off at 20:00 | The website runs the evenings; a share made in time still counts |
| Crash | A share finished since the last world save can be lost, as any play since then |
| Empty server | No active player in 7 days: nothing changes |

**Left to do.** Merge the mod half, then play one contract on staging with two accounts and a website cut once.
Badges at 1, 4 and 12 contracts and the plaza lamps wait until a real contract has been played.

**Later.** Goods brought by a factory (the cargo dock and the team dock of the first version) can come back as one
more kind of contract, once the mod can count a delivery.

## 3. Paths in game: kits, quests, titles (must, L)

This is 027's work items 7 and 10 (titles only), plus the kit fix. The rules of 027 stand: four paths, 24 h
between switches, XP kept, kits once per level.

**Story.** At the end of the tour Tom picks Workshop. He gets goggles, reads "Bricoleur" beside his name, and
sees four small quests. Two later he is "Mécanicien".

**Delivery fix (done, [Mods#262](https://github.com/Arffornia/Arffornia_Mods/pull/262)).** The mod accepts `currency` and `cosmetic` entries as "already applied by the
website". For `path_level` and tutorial rewards only, it skips an item absent from the pack with a warning and
delivers the rest. A reward with nothing deliverable stays pending. Shop, vote and streak rewards keep today's strict rule.

**Content.** The two tables below are the first proposal. The live lists are `quests.json` and the kits on the website,
adjusted since by [Website#313](https://github.com/Arffornia/Arffornia_Website/pull/313), [#315](https://github.com/Arffornia/Arffornia_Website/pull/315), [#317](https://github.com/Arffornia/Arffornia_Website/pull/317) and [#324](https://github.com/Arffornia/Arffornia_Website/pull/324).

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

**Screen (done, [Mods#305](https://github.com/Arffornia/Arffornia_Mods/pull/305)).** "My path" opens from the pause menu, the help screen and the end of the tour, with "Later".
It has no key of its own: `Ctrl+P` was dropped. It shows title, level, points and the next three quests. No website page is needed.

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
> Weekly contract: bread, 12 of 25 shares. One share is enough for the reward.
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
| Specialty title | Active path and level (027): Engineer, Mage, Master Farmer, Explorer | The level name beside the name in the player list and over the head, in the reader's language. Chat keeps the bare name (Mods#305) | Done |
| Supporter | Supporter pack (027), sold as cosmetics | A small star after the name, title and kit of 027 | Not sold in the demo |

This settles #135: no second system that computes titles from play, since path levels already do. One title at a
time. Titles give no bonus. Titles stay out of the chat, so Better Forge Chat Reborn keeps formatting it.

## 6. Two events, one command each (should)

`/arffornia event start <key>`, `status`, `stop` (op 2), the names 030 reserved. State is saved, one event at a
time. This is not 030's generic runtime; it can move there later. Each participant gets the existing `event_goer`
badge and at most 50 Arffs a day.

**Express cargo · Chargement express (M, after the contract).** The server against the clock, never player
against player: a race between teams would break 030 D5.

| Rule | Value |
|---|---|
| Length | 20 minutes, boss bar, 2 players or more |
| Goal | 4 goods drawn from 12 basic ones, about 5 minutes of work per player online at the start, handed in at the Station (the dock it needs does not exist yet) |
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
| **The Ring** | Each finished contract adds a segment to a ring above the Station, visible from far | M, mostly art | Static blocks | Once contracts work |

## Demo cut line

| Must | Should, in this order | Later |
|---|---|---|
| Live launch | Express cargo | Barter stalls |
| Weekly contract | Constellation | Supporter sales |
| Paths in game | Factory open day, Say welcome | Daily orders, team contracts (030), goods contracts with a dock |
| While you were away | | Orbital parcels, the Ring, Keycloak sync |

*Say welcome* (S): on a first join, others get one link that sends one ready-made greeting. No reward, so no spam.

## Build order

One agent and under 100 turns each; one PR per repo.

| # | Step | Repo | State on 2026-12-29 | Done when |
|---|---|---|---|---|
| 1 | Reward delivery accepts website entries, survives a crash | Mods | **Done** (#262, #263, #265) | |
| 2 | Kits, quests and the content check | Website | **Done** (#279, #313, #315, #317, #324) | |
| 3 | Quest runtime and outbox | Mods | **Done** (#303) | |
| 4 | Path choice, "My path", titles | Mods | **Done** (#305) | |
| 5 | Contract, website half | Website | **Done, off** (#299, #321) | |
| 6 | Contract, mod half: count, send, show | Mods | Draft (#311) | GameTests green, then merged |
| 7 | One contract and one path on staging, two accounts, website cut once | Playtest | To do | Report with screenshots; bugs filed |
| 8 | Contract admin screen and public page | Website | **Done, off** (#301, #302) | Feature tests |
| 9 | Chronicle and recap | Mods, Website | Website half done, off (#300); mod half to do | Recap GameTests |
| 10 | Live launch, server and client | Mods | Far view in review (#384); announcement and card not built | Launch GameTests; screenshots judged by `ux-evaluator` |
| 11 | Staff mark | Provisioning | To do | Config test |
| 12 | Express cargo, Constellation, open day | Mods | After the rehearsal | Event GameTests |

If time runs out, rehearse after 7: paths and the contract stand without the recap and the launch.

## Server readiness

A shared evening only works on a server that is up, keeps its world and lets friends in. Before the private beta:

| Need | Why it matters here |
|---|---|
| A restore of the world and the database, done once for real | Shares, quests and launches waiting to be sent live in the world save; the ledger lives in the database. The two are saved at different times, so after a restore a player can be paid for something the world forgot. Idempotent numbers stop a second payment |
| An alert when a backup starts and does not finish | World saving is off while the archive is written |
| A list of who may join, and a ban that shows its reason | The beta is private |
| A session with several players on the whole pack | Nothing measures it today ([spec 032](032-performance-budgets.md)) |
| A message when the server is down or restarting | The nightly restart is at 03:00; a late evening ends with a raw connection error |

## Choices for the owner

| # | Question | Recommendation |
|---|---|---|
| Q1 | The launch in the sky: a thin quiet streak, or a wide show? | **Quiet but tall.** Two images will come with step 3 |
| Q2 | The name: *Contrat de la semaine*, or another? | **Contrat de la semaine**, the name shown today |
| Q3 | The login streak resets after one missed day (020), which pushes people to log in. Pause it instead? | **Pause it** |
| Q4 | The owner accepted daily orders and team contracts on 2026-12-16 (030 D1, D4). Hold both until after the demo? | **Yes.** The weekly contract and path quests come first |
| Q5 | Which bold idea first? | **Constellation** |

## Decisions taken

Agent, under the owner's delegation of 2026-12-21, reversible.

| # | Decision |
|---|---|
| A1 | Four musts, and nothing else before the rehearsal |
| A2 | The weekly contract replaces 030's Orbital Directive and its caps; holding team contracts and daily orders is Q4 |
| A3 | Five shares per active player, a third locked in an evening, half of the goal per player, one share for the reward, one more week when unfinished (2026-12-24, replaces the crates) |
| A4 | Specialty titles are path levels; #135's computed titles are dropped |
| A5 | One quest catalogue for both packs; levels 1 and 2 use core mods only |
| A6 | The delivery race is cooperative |
| A7 | Barter stalls wait for four active teams |
| A8 | No generative AI at runtime |
| A9 | No real money in the demo, as today |
| A10 | "My path" has no key of its own (2026-12-24, replaces `Ctrl+P`) |
