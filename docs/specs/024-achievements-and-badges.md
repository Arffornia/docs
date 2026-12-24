# 024 · Achievements and badges

| | |
|---|---|
| **Status** | Implemented as of 2026-12-24. Accepted (decisions by Brian, 29 Nov 2026), no question open |
| **Milestone** | M3 · Gameplay foundations |
| **Repos** | Arffornia_Mods (engine, triggers, toast, achievements screen, commands), Arffornia_Website (catalogue, unlocks, badge wall, admin, web triggers, backfill), docs |
| **Related** | [023](023-tutorials.md) (tutorial engine and its typed triggers, D4 badge) · [008](008-economy-and-rewards.md) (typed rewards) · [009](009-ranks-roles-permissions.md) (permissions, cosmetics) · [012](012-legal-compliance.md) (privacy page) · [017](017-progression-model/spec.md) (milestones, stages, teams) · [018](018-ui-framework.md) (toast and screens) · [019](019-progression-editor-and-stats.md) (profile privacy, stats) · [020](020-crates-and-keys.md) (crate keys, streak) · [022](022-spectacular-multiblocks.md) (multiblocks) · [ADR 0012](../decisions/0012-keep-laravel-add-outbox-events.md) (outbox) · [ADR 0014](../decisions/0014-localize-per-player.md) (per-player language) · [research note](../research/achievements.md) |

## Summary

Players earn **achievements** in the game and on the website, and show them as **badges** on their
website profile. Examples: finished the base tutorial, delivered 50 milestones, put a cake on a
Space Elevator, won the build contest.

This spec adds:

1. **A data-driven catalogue.** An achievement is a JSON entry: text in EN and FR, a tier, a
   visibility, a trigger and optional rewards. Admins add one in the website editor, without a
   mod release.
2. **One engine in the mod** that reuses the typed triggers and conditions of the tutorial engine
   (023), plus a few triggers that only the website sees (votes, streaks, events).
3. **The moment, in game:** a toast in the advancement style, a firework, a team or server chat
   line, and a dedicated **Achievements** screen of our own.
4. **The website:** the badge wall on the player's profile page, with rarity and a showcase of
   three badges, and an **achievement score** with a scoreboard slide in the home page podium
   carousel.
5. **Events and seasonal badges, anti-abuse rules, backfill, admin tools.**

A starting catalogue of 43 achievements is near the end, before the tests.

## Goals

- Fun first: achievements mark what players already enjoy or point at fun they would miss. No
  grind that is not normal play (research lesson 1).
- Data, not code: a new achievement is a catalogue entry. A new trigger type is a code change
  with a test, as in 023.
- The server decides. A client report never unlocks anything.
- Every unlock is recorded once, on the website, and survives outages on either side.
- Every unlock shows in game and on the website (D1).
- Badges are earned only. Never sold, never in the shop, never traded (008, 020 D1).
- English and French, per player (ADR 0014).
- Players choose whether their wall is public.

## Non-goals

- A quest book or a list of tasks to follow. 017 milestones are the path; achievements are side
  marks.
- Replacing vanilla or mod advancements. They stay as they are; the engine reads them only as
  triggers, never as the display (D10).
- Cosmetics themselves (initiative [#34](https://github.com/Arffornia/docs/issues/34)). An
  achievement can grant one; it does not define one.

## Player experience

### In game

- **The toast.** Top right, the place players know from vanilla advancements: the badge icon in
  its tier frame, "Achievement unlocked" ("Succès débloqué"), the name, 6 s, a short sound. A
  gold or diamond achievement plays a longer chime. A secret one says "Secret found!" ("Secret
  découvert !"). Toasts queue: one at a time, at least 4 s apart.
- **The firework.** With each toast, a firework bursts above the player, in the colours of the
  tier (copper, white, gold, cyan). It is cosmetic only: no damage, no item, no block change, and
  never in the tutorial plot. Backfilled unlocks have no firework.
- **Progress.** A counter achievement (deliver 50 milestones) shows one progress toast at half
  way ("25 / 50"), never more (Steam's `IndicateAchievementProgress` advice).
- **Chat.** Each achievement has an `announce` level: `none`, `team` (default) or `server`. A
  server line is clickable and shows the badge card on hover. Gold, diamond, `first_on_server` and
  event achievements announce to the server; everything else to the team (D4). A lint refuses a
  `server` level on a bronze or silver entry, except `event` and `first_on_server` ones.
- **The Achievements screen.** Our own dedicated screen (018), not the vanilla advancements
  screen (D10), opened from a button in the tutorial menu
  of 023, the pause screen, or `/achievements`. No new key. Tabs by category; each card shows the
  badge, name, description, progress bar, unlock date and rarity. Locked badges are grey. The
  header shows the player's achievement score.
- **Never in the tutorial plot.** Events in the tutorial dimension count for nothing except the
  tour's own `tutorial_completed`.

### On the website

```mermaid
flowchart LR
  P[Profile page] --> SC[Showcase: 3 badges<br/>chosen by the player]
  P --> WALL[Badge wall: by category,<br/>sort by date or rarity]
  WALL --> CARD[Badge card: name, description,<br/>tier, rarity, date]
  CARD --> BP[Badge page /badges/id:<br/>rarity, first earner, recent earners]
  CAT[Catalogue /badges] --> BP
  HOME[Home podium carousel] --> SC
  HOME --> SB[Achievements slide:<br/>top 3 by achievement score]
```

| Surface | Shows |
|---|---|
| **Showcase** | Three badges the player picks, at the top of the profile, next to the skin, and on the podium. Until the player picks, the three most impressive ones: highest tier first, then rarest (once rarity shows), then most recent |
| **Badge wall** | A section of the profile, under the streak calendar and the next milestones, headed "Badge wall" and reached from a **Badges** profile tab and a **Badges** card at the top of the sidebar (score and showcase). Public by default. Earned badges in colour with the tier frame, the date and the rarity label. Visible locked ones in grey with a progress bar. Hidden ones as a grey `?` with their hint. Secret ones only as a count: "2 secrets left to find" |
| **Badge card** | Hover or tap: name, description, tier, "Earned by 12 % of players", unlock date, and for a retired badge "Retired: no longer earnable" |
| **Badge page** | `/badges/{id}`: big icon, description, rarity, the first player who earned it and the last ten, among public walls only |
| **Catalogue** | `/badges`: every visible achievement with its rarity, so a player can find what to try next. Hidden ones show their hint, secret ones are not listed |
| **Score** | The player's achievement score at the top of the wall (see **Achievement score**) |
| **Podium carousel** | The home page top-3 podium (being built) gets one more slide, **Achievements**: the top 3 by achievement score, next to the milestones, score, streak and deliveries slides (D2). Each podium player's showcase shows under their name. Another slide may show "Recently earned rare badges": public walls, rarity under 5 %, the last 7 days |
| **Scoreboard** | `/badges/scoreboard`: every public wall ranked by achievement score, linked from the podium slide |

The streak calendar (020) and the badge wall sit side by side on the profile: the calendar is
today's habit, the wall is the history.

## Design

### Architecture

```mermaid
flowchart TB
  ADM[Website admin editor] --> CAT[(Catalogue<br/>achievements table)]
  CAT -->|GET /api/achievements/catalogue| CACHE[Mod catalogue cache<br/>on disk]
  CACHE --> ENG[AchievementEngine]
  GE[Game events] --> TB[TriggerBus of 023]
  TB --> ENG
  ENG --> ATT[(Player attachment<br/>arffornia:achievements)]
  ENG --> OUT[Outbox ADR 0012] -->|POST unlocks and progress| API[Website achievements API]
  WE[Web events: vote, streak,<br/>event results, account age] --> WEV[Website evaluator]
  WEV --> UA
  API --> UA[(user_achievements)]
  UA --> RW[Typed rewards, 008 and 020]
  UA --> STATS[Rarity job, nightly]
  UA --> WALL[Profile badge wall]
  UA -->|unlock notices| ENG
  ENG --> TOAST[Client toast, firework,<br/>chat line and screen]
  RW --> RH[Mod RewardHandler: key delivery]
```

- **The website is the record.** `user_achievements` holds every unlock. The mod keeps a copy in
  the player attachment to skip finished achievements and to work while the website is down.
- **Two evaluators, one catalogue.** The mod evaluates game triggers. The website evaluates web
  triggers. Each entry says which side evaluates it (`source: game` or `source: web`); the API
  refuses a game unlock for a web achievement, and the reverse.
- **Outages.** The mod writes the unlock to its attachment and the outbox at once, shows the toast,
  and sends it when the website is back. The website accepts an unlock once per player and level
  (idempotency key `player:achievement:level`) and keeps the game's event time.
- **Web unlocks reach the game** through the same claim loop as rewards (008): on join and every
  60 s, the mod fetches unlock notices and shows the toast for those the player has not seen.

### The catalogue

An achievement is one JSON document. The website stores it, validates it against
`024-achievements/achievement.schema.json` (work item 1), versions it and serves the published
set to the mod as one catalogue with a version number. The mod reloads it on start, every 5
minutes if the version changed, and with `/achievements admin reload`. A document that fails the
schema or names an unknown trigger cannot be published.

```json
{
  "format": "arffornia.achievement/1",
  "id": "arffornia:goal_getter",
  "version": 2,
  "category": "progression",
  "source": "game",
  "name": {"en": "Goal Getter", "fr": "Chasseur d'objectifs"},
  "description": {"en": "Your team delivers %target% milestones while you are in it",
                  "fr": "Ton équipe livre %target% jalons pendant que tu en fais partie"},
  "icon": {"item": "arffornia:space_elevator"},
  "visibility": "visible",
  "announce": "team",
  "criteria": {"trigger": "milestone_delivered", "count": true},
  "levels": [
    {"level": 1, "tier": "bronze", "target": 10},
    {"level": 2, "tier": "silver", "target": 50},
    {"level": 3, "tier": "gold", "target": 150, "announce": "server",
     "rewards": [{"type": "key", "crate": "arffornia:vote", "count": 1}]}
  ],
  "available": null,
  "status": "published"
}
```

| Field | Meaning |
|---|---|
| `id` | Namespaced, stable forever. A badge id is never reused for another meaning |
| `category` | `tutorial`, `progression`, `factory`, `adventure`, `team`, `community`, `fun`, `event`. Tabs on the screen and the wall |
| `source` | `game` (the mod evaluates) or `web` (the website evaluates) or `admin` (granted by hand only) |
| `name`, `description` | `{en, fr}`. `%target%` renders the level's target. A description says exactly what to do, in plain words |
| `hint` | `{en, fr}`, required for `hidden`: a nudge, not the answer |
| `icon` | An item id (rendered from the website icon export) or a badge image path |
| `visibility` | `visible`, `hidden` (name and description shown as `?` with the hint until earned) or `secret` (not listed at all until earned, only counted) |
| `announce` | `none`, `team`, `server`. A level may override it |
| `criteria` | One trigger and optional conditions, the format of 023's `complete_when`. `count: true` counts each firing toward the level targets; `count` may also name a field to sum (`"count": "items"`) |
| `levels` | Optional. A series: each level is its own badge with its own tier and target. Without `levels`, the achievement is one badge with `tier` at the top level |
| `tier` | `bronze`, `silver`, `gold`, `diamond`. The designer's call on effort, shown as the frame |
| `scope` | `player` (default) or `team`: see **Teams** |
| `rewards` | Typed rewards of 008 and 020, granted once with the unlock. Optional and rare (see **Rewards**) |
| `available` | `{from, until}` in Europe/Paris, for seasonal and event achievements. Outside the window the trigger is ignored |
| `status` | `draft`, `published`, `retired`. A retired achievement can no longer be earned and stays on every wall that has it |

### Triggers and conditions

The engine subscribes to the **TriggerBus of 023** and reuses its trigger and condition types as
they are. Only the space differs: achievements listen in the real world, never in a tutorial plot.

| Reused from 023 | Used here for |
|---|---|
| `place_block`, `break_block`, `interact_block` | Fun actions on Arffornia blocks (a cake on the Space Elevator) |
| `item_crafted`, `item_obtained` | First Space Elevator, first rare material |
| `machine_output` | Factory counters |
| `multiblock_formed` | First multiblock, the Particle Accelerator (022) |
| `milestone_delivered`, `stage_opened` | Progression ladders (017). `milestone_delivered` carries `all: true` when the team now holds every milestone of the published model; `stage_opened` takes `min_stage` |
| `recipe_locked` | A joke badge for meeting many locks |
| `team_joined`, `claim_entered` | Team and builder badges |
| Conditions `all`, `any`, `not`, `has_item`, `stage_at_least`, `in_team`, `team_has`, `permission` | Unchanged |

New trigger types, each a code change with a test:

| Trigger | Side | Fired by |
|---|---|---|
| `tutorial_completed` | game | 023, when a tutorial ends; the only trigger that counts from a tutorial plot |
| `crate_opened` | game | 020, with the crate id and the roll's rarity |
| `advancement_earned` | game | Any vanilla or mod advancement, by id. Reuses what mods already detect, without a second toast for the same event when the advancement shows its own (`show_toast: false` in the achievement then) |
| `stat_reached` | game | A vanilla statistic (`minecraft:custom:play_time`), checked on join and every 5 minutes |
| `player_died` | game | Death with its damage type |
| `vote_cast`, `streak_reached` | web | Vote sites (010), the streak record (020) |
| `entity_killed` | game | A player kills a mob, by entity id (bosses: the Wither). Read from the death event the mod already handles |
| `biomes_explored` | game | The number of overworld biomes in the player's Adventuring Time advancement, when it gains one; vanilla already tracks it, so the mod scans nothing |
| `role_held` | web | The account holds one of the listed website roles (the Staff badge), checked with the daily connection; an admin can also grant it |
| `account_created_before` | web | Account date, for founder badges |
| `event_result` | web, admin | An admin enters an event's participants and winners (see **Events**) |

New conditions: `dimension`, `time_of_day` (game time range), `block_nearby` (block id or tag
within n blocks), `first_on_server` (no other team has done it yet), `in_window` (implicit from
`available`).

### Tiers, rarity, visibility

**Tier** is set by the designer and says how much effort an achievement asks. **Rarity** is
measured: the share of eligible players who have it. A gold badge can be common if everyone does
it; a bronze joke can be rare.

| Tier | Frame | Meant for |
|---|---|---|
| Bronze | copper | First times, about 5 minutes to an evening |
| Silver | iron | A week of normal play |
| Gold | gold | A month, or a hard goal |
| Diamond | diamond, animated | Very few: the end of the progression, event winners |

| Rarity band | Share of eligible players |
|---|---|
| Common | 50 % and more |
| Uncommon | 20 to 50 % |
| Rare | 5 to 20 % |
| Epic | 1 to 5 % |
| Legendary | under 1 % |

- **Eligible players** are those with at least one hour of play in the last 90 days. A nightly job
  computes the shares and caches them.
- **Too few players.** Below 30 eligible players the percentage is noise (one player is 4 % of
  25). Until then the wall shows the tier only and "Rarity shows once 30 players are active"
  (D9).
- **Visibility.** At most one achievement in five is hidden or secret (a lint rule). `hidden` is
  for things worth discovering with a hint. `secret` is for jokes and surprises whose description
  would spoil them. Everything else is `visible` with a clear description: players look answers up
  anyway (Xbox community, research section 1).
- A player can reveal a hidden achievement's text on their own screen, as Steam's spoiler reveal.
  It does not change anything else.

### Achievement score

Brian chose a score (D2). Each unlocked level adds the points of its **tier**, never of its
rarity, so a player's score does not move when others play.

| Tier | Points |
|---|---|
| Bronze | 1 |
| Silver | 3 |
| Gold | 10 |
| Diamond | 25 |

- The points are a website config value, so balance needs no release.
- Retired badges keep their points. A revoked badge loses them. Backfilled badges count.
- Ties go to the player who reached the score first.
- Bronze fun badges are worth 1, and most points come from silver and gold, which ask for weeks
  of normal play. Collecting easy badges in one evening does not climb the scoreboard (the
  risk raised against Hypixel-style point totals before D2).
- The score is computed from `user_achievements`, cached per player, and refreshed on each unlock
  or revoke.

### Teams

017 progressions belong to teams. A team achievement (`scope: team`) is earned by **every member
in the team when the trigger fires**, online or not. A player who joins later does not get it for
events before they joined (D7). A player achievement counting team events, like
`goal_getter`, counts only events while the player was a member. Leaving a team never removes a
badge.

### Rewards, crate keys and cosmetics

The badge is the reward. Material rewards are the exception, because a reward on something fun in
itself can turn it into a chore (research section 3).

| Rule | Detail |
|---|---|
| Who may carry a reward | Milestone-like achievements: the tutorial (023 D4), opening a stage, the top of a ladder, a long streak, event winners |
| Who never does | `fun`, `hidden` and `secret` achievements, and any bronze level of a counter |
| Types | Typed rewards of 008 (`key`, `title`, `cosmetic`, `currency`), never `items` beyond a crate key, never commands |
| Delivery | The website creates the pending reward in the same transaction as the unlock. The mod delivers it like any reward: exactly once, keys bound to the player (020 D1), auto-claimed on join when they fit (020 D5) |
| Budget | A lint caps keys from the whole catalogue at 15 per player, so achievements never outrun the streak as the main key source |
| Default reward | A crate key. Simple, and capped by the budget below |
| Titles | A chat title (a LuckPerms node `arffornia.title.*`, 009) only for a few prestige badges, **at most 4 in the whole catalogue**: today Architect's Choice, Champion, Every Last One (all milestones) and Living Legend (1,000 hours). The player picks one title to show |
| Never | Badges are never bought, never in the shop, never traded. The 008 rule holds: everything is earnable by playing |

### Events and seasonal badges

| Kind | How it is earned | Example |
|---|---|---|
| Seasonal, in game | A normal trigger with `available` set; the id carries the year | `arffornia:pumpkin_patrol_2026`, 31 October to 2 November |
| Event participation | `event_result` with the participants list, entered by an admin on the event page of the website | Took part in the build contest of December 2026 |
| Event winner | `event_result` with the podium | Won the build contest, diamond tier |

- A seasonal badge is dated and never comes back (D6). Next year has a new badge with a new year, so a
  player who missed one can still collect the next. The badge card says the dates up front.
- Participation should take less than an evening, so nobody needs to grind on a deadline.
- After its window an event achievement is `retired` automatically and stays on walls.
- Events already exist in the economy as a reward source (008 "Events"); an event's rewards and
  its badges are entered on the same admin page.

### Anti-abuse

| Risk | Rule |
|---|---|
| Client cheats | The server decides every game unlock. Client reports (screen opened) are not triggers here |
| Creative and spectator | Events from a player in creative or spectator mode, or in the tutorial dimension, are ignored |
| Loops | No counter on a loopable action. `place_block` and `break_block` counters are refused by the lint unless they set `distinct_positions: true`; counters belong on `machine_output`, `milestone_delivered` and other actions that cost resources |
| Bursts | More than 20 game unlocks for one player in a minute, outside backfill, pauses that player's unlocks and alerts admins. A pause is lifted by hand |
| Forged unlocks | Only the game server's API token can post game unlocks; the website checks the id, the `source`, the window (with the game's event time, plus 24 h of grace for outbox delay) and the level order |
| Alt accounts | Badges have no value outside the wall. Keys are bound to the account (020 D1). Event results are entered by admins |
| Team hopping | A badge counts team events only while the player was a member; nothing is backfilled on joining |
| Wrong grants | An admin revokes with a reason. The revoke is in the audit log, the badge leaves the wall, and a reward already delivered stays (no claw-back) |

### Backfill for existing players

When an achievement is published or a level added, the website can grant it to players who
already meet it.

| Data | Covers |
|---|---|
| `progression_milestones.completed_by`, `progression_events` | Milestones, stages, first team to a stage |
| `users.day_streak`, best streak, vote history | Streak and vote badges |
| `users.created_at` | Founder badges |
| 023 tutorial state, reported by the mod | The tutorial badge, if 024 ships after 023 |
| Vanilla statistics | `stat_reached`, checked by the mod on the player's next join |
| Fun actions (a cake on an Elevator) | Not recorded anywhere: never backfilled |

- `php artisan achievements:backfill <id> --dry-run` prints how many players would get it. Without
  `--dry-run` it grants, with `source = backfill` and the original event date when known.
- **Backfill grants badges, not rewards** (D8). Otherwise publishing a new achievement with
  a key would hand out keys to everyone at once.
- **No toast storm.** On their next join a player sees one toast: "7 badges earned from your past
  play". The chat stays silent for backfilled unlocks.
- There are no real players yet, so the first backfill concerns testers. The tool exists for the
  achievements added later.

### Privacy

- A new switch on the profile, next to the progression switch of 019: **Show my badges**. Public
  by default (D5).
- A private wall shows only to its owner and admins. The player is left out of badge pages, recent
  earners, the scoreboard and the podium slides. Their unlocks still count, anonymously, in rarity shares.
- The in-game toast is always shown to the player; `announce` lines respect the switch: a private
  player's server line becomes a team line.
- Account deletion deletes the unlocks and the progress. A line goes on the privacy page (012).
- No positions, no chat, no free text are stored with an unlock: only the id, level, date, source
  and, for `first_on_server`, the team id.

### State and data

**Mod, player attachment `arffornia:achievements`:**

| Field | Meaning |
|---|---|
| `unlocked` | Achievement id and level → date, a copy of the website record |
| `progress` | Counter values for unfinished levels |
| `seen` | Unlocks already toasted, so a web unlock is toasted once |
| `catalogue_version` | Version of the catalogue last evaluated |

Progress is sent to the website at most once a minute per player, for the bars on the wall.

**Website tables:**

| Table | Columns |
|---|---|
| `achievements` | `id`, `version`, `document` (JSON), `status`, `published_at`, `updated_by` |
| `user_achievements` | `user_id`, `achievement_id`, `level`, `unlocked_at`, `source` (`game`, `web`, `admin`, `backfill`), `team_id` (nullable), `revoked_at`, `revoke_reason`. Unique on user, achievement, level |
| `achievement_progress` | `user_id`, `achievement_id`, `value`, `updated_at` |
| `achievement_stats` | `achievement_id`, `level`, `holders`, `eligible`, `share`, `computed_at` |
| `user_badge_showcase` | `user_id`, up to 3 achievement and level pairs |
| `user_achievement_scores` | `user_id`, `score`, `reached_at`, cached from `user_achievements` |

```mermaid
sequenceDiagram
  participant P as Player
  participant M as Mod engine
  participant O as Outbox
  participant W as Website
  participant R as RewardHandler
  P->>M: game event (multiblock formed)
  M->>M: trigger and conditions match, level reached
  M->>M: write unlock to the attachment
  M-->>P: toast, chat line by announce level
  M->>O: unlock event, key player:achievement:level
  O->>W: POST /api/achievements/unlocks
  W->>W: check source, window and order, insert once
  W->>W: create pending reward if the level has one
  W-->>O: 200, or 409 already recorded
  R->>W: claim on join or every 60 s
  W-->>R: key reward
  R-->>P: key in the inventory
```

### API

| Route | Who | Purpose |
|---|---|---|
| `GET /api/achievements/catalogue?since=<version>` | game server | Published catalogue for the mod |
| `POST /api/achievements/unlocks` | game server | Game unlocks, batched, idempotent |
| `POST /api/achievements/progress` | game server | Counter values, batched |
| `GET /api/achievements/notices/{uuid}` | game server | Web and admin unlocks not yet toasted |
| `GET /api/players/{uuid}/badges` | public, respects privacy | Wall, showcase, progress |
| `PUT /api/players/me/badges/showcase` | the player | Pick up to three |
| `GET /api/badges`, `GET /api/badges/{id}` | public | Catalogue and badge page, rarity |
| `GET /api/badges/scoreboard?limit=<n>` | public, respects privacy | Public walls ranked by score; the podium slide asks for 3 |
| `POST /api/admin/achievements`, `PUT .../{id}`, `POST .../{id}/publish` | admin | Editor |
| `POST /api/admin/achievements/{id}/grant`, `.../revoke` | admin | By hand, with a reason |
| `POST /api/admin/events/{id}/results` | admin | Participants and winners |

### Localisation

- Name, description and hint are `{en, fr}` in the catalogue, stored as website content and
  served in the player's language (ADR 0014). English is the fallback.
- Names may be playful. French names are adapted, not translated word for word: "Let Them Eat
  Cake" becomes "Qu'ils mangent de la brioche".
- Descriptions are plain B1, as in 023: present tense, exactly what to do, no puns. Budgets: name
  at most 32 characters, description at most 90, hint at most 80. A test fails on longer strings
  and on a language missing.
- Item and block names in descriptions are components from the game's lang files in game, and the
  icon export's names on the website.

### Admin tools

| Tool | Where | Does |
|---|---|---|
| Catalogue editor | Website admin | A form per field, with the JSON shown beside it; a live badge preview in both languages and all tiers; icon picker from the item icon export |
| Lint on save | Website admin | Schema, unknown trigger, text budgets, EN/FR parity, the hidden share, the key budget, loopable counters, a reward on a fun or secret achievement |
| Dry run | Website admin | "Who would have it now" from backfillable data, before publishing |
| Publish | Website admin | Moves a draft to `published`; bumps the catalogue version; the mod picks it up in 5 minutes |
| Grant, revoke | Website admin and `/achievements admin` | By player, with a required reason, logged |
| Event results | Website admin, event page | Paste participants and winners; grants the event badges and rewards |
| Stats | Website admin | Per achievement: holders, share, median time from first join to unlock, unlocks per day |
| In game | `/achievements admin status <player>`, `grant`, `revoke`, `reload`, `test <id>` | `test` fires the achievement's trigger for the admin in a test world |

Permissions: `arffornia.achievements.view` (everyone), `arffornia.achievements.admin` (op 2),
managed with LuckPerms (009).

## Starting catalogue

Forty-three entries (second pass, owner review of 30 Nov 2026: more late-game ladders and classic badges, keys
by default, four titles). `T` is the tier, `V` the visibility (`v` visible, `h` hidden, `s` secret). Rewards are
listed only where there is one.

| # | Id | EN name | FR name | Earned when | Trigger | T | V | Reward |
|---|---|---|---|---|---|---|---|---|
| 1 | `liftoff` | Liftoff! | Décollage ! | Finish the base tutorial | `tutorial_completed` new_player | bronze | v | 1 streak key |
| 2 | `going_up` | Going Up | Ça monte ! | Craft your first Space Elevator | `item_crafted` space_elevator | bronze | v |  |
| 3 | `signed_delivered` | Signed, Sealed, Delivered | Colis livré | Deliver your first milestone | `milestone_delivered` | bronze | v |  |
| 4 | `goal_getter` | Goal Getter I, II, III | Chasseur d'objectifs I, II, III | Your team delivers 10, 50, 150 milestones while you are in it | `milestone_delivered` count | bronze, silver, gold | v | 1 vote key at III |
| 5 | `core_business` | Core Business | Au cœur du sujet | Your team opens stage 2 | `stage_opened` stage 2, team | silver | v | 1 streak key |
| 6 | `sky_high` | Sky's Not the Limit | Plus haut que le ciel | Your team opens the last stage | `stage_opened` last true, team | diamond | v | 1 legendary key |
| 7 | `trailblazer` | Trailblazer | Pionnier | Your team is the first on the server to open a stage | `stage_opened` first_on_server, team | gold | v | 1 vote key |
| 8 | `some_assembly` | Some Assembly Required | Kit à monter soi-même | Build your first multiblock from the Arffornia mod | `multiblock_formed` | bronze | v |  |
| 9 | `atom_smasher` | Atom Smasher | Casseur d'atomes | Form the Particle Accelerator | `multiblock_formed` particle_accelerator | gold | v |  |
| 10 | `never_sleeps` | The Factory Never Sleeps I, II, III | L'usine ne dort jamais I, II, III | Your machines finish 1,000, 10,000, 100,000 recipes | `machine_output` count | bronze, silver, gold | v | 1 vote key at III |
| 11 | `better_together` | Better Together | Plus on est de fous | Join a team | `team_joined` | bronze | v |  |
| 12 | `field_trip` | Field Trip | Sortie scolaire | Finish the tour with a friend in the same plot | `tutorial_completed` new_player, min_party 2 | bronze | v |  |
| 13 | `home_sweet_home` | Home Sweet Home | On est bien chez soi | Claim your first chunk | `claim_entered` own true | bronze | v |  |
| 14 | `creature_of_habit` | Creature of Habit | Fidèle au poste | Reach a 7-day streak | `streak_reached` 7 | bronze | v |  |
| 15 | `clockwork` | Clockwork | Réglé comme une horloge | Reach a 28-day streak | `streak_reached` 28 | silver | v |  |
| 16 | `civic_duty` | Civic Duty | Devoir citoyen | Vote for the server for the first time | `vote_cast` count 1 | bronze | v |  |
| 17 | `unboxing` | Unboxing Day | Jour de déballage | Open your first crate at spawn | `crate_opened` | bronze | v |  |
| 18 | `regular` | One of the Regulars | Un habitué | Play 100 hours on the server | `stat_reached` play_time 100 h | silver | v |  |
| 19 | `night_shift` | Night Shift | Équipe de nuit | Deliver a milestone in the middle of the night | `milestone_delivered` time_of_day | bronze | h: "Some deliveries happen after dark" |  |
| 20 | `access_denied` | Access Denied | Accès refusé | Get refused by 25 locked recipes | `recipe_locked` count 25 | bronze | h: "Patience is also a skill" |  |
| 21 | `eat_cake` | Let Them Eat Cake | Qu'ils mangent de la brioche | Put a cake on top of a Space Elevator | `place_block` cake, block_nearby | bronze | s |  |
| 22 | `took_stairs` | Should Have Taken the Stairs | J'aurais dû prendre l'escalier | Die from a fall next to a Space Elevator | `player_died` damage_type minecraft:fall, block_nearby | bronze | s |  |
| 23 | `architects_choice` | Architect's Choice | Coup de cœur des architectes | Staff features your build on the website | `admin_grant` | gold | v | title `architecte` |
| 24 | `pumpkin_patrol_2026` | Pumpkin Patrol 2026 | Patrouille citrouille 2026 | Carve 20 pumpkins between 31 October and 2 November 2026 | `item_obtained` carved_pumpkin, count 20 | bronze | v |  |
| 25 | `champion` | Champion | Champion | Win an official server event | `event_result` winner | diamond | v | 1 legendary key, title `champion` |
| 26 | `day_one` | Day One | Présent dès le premier jour | Create your account before the public opening | `account_created_before` before 2027-02-01T00:00:00+01:00 | silver | v | retired at opening (1 Feb 2027) |
| 27 | `old_timer` | Part of the Furniture | Tu fais partie des meubles | Play 500 hours on the server | `stat_reached` play_time 500 h | gold | v | 1 legendary key |
| 28 | `living_legend` | Living Legend | Légende vivante | Play 1,000 hours on the server | `stat_reached` play_time 1000 h | diamond | v | title `legende` |
| 29 | `completionist` | Every Last One | Jusqu'au dernier | Your team delivers every milestone of the progression | `milestone_delivered` all true, team | diamond | v | title `maitre_usine` |
| 30 | `halfway_there` | Halfway There | À mi-chemin | Your team opens stage 6 | `stage_opened` min_stage 6, team | gold | v | 1 vote key |
| 31 | `hot_feet` | Hot Feet | Les pieds au chaud | Enter the Nether | `advancement_earned` story/enter_the_nether | bronze | v |  |
| 32 | `beyond_the_portal` | Beyond the Portal | Au-delà du portail | Enter the End | `advancement_earned` story/enter_the_end | silver | v |  |
| 33 | `dragon_slayer` | Dragon Slayer | Tueur de dragon | Defeat the Ender Dragon | `advancement_earned` end/kill_dragon | gold | v | 1 vote key |
| 34 | `wither_hunter` | Wither Hunter | Chasseur de Wither | Defeat the Wither | `entity_killed` wither | gold | v | 1 vote key |
| 35 | `globetrotter` | Globetrotter I, II, III | Globe-trotteur I, II, III | Discover 10, 25, 40 different biomes | `biomes_explored` | bronze, silver, gold | v | 1 vote key at III |
| 36 | `full_power` | Full Power | Pleine puissance | Build a full-power beacon | `advancement_earned` nether/create_full_beacon | gold | v |  |
| 37 | `suited_up` | Suited Up | Tiré à quatre épingles | Wear a full set of netherite armor | `advancement_earned` nether/netherite_armor | gold | v |  |
| 38 | `unbreakable` | Unbreakable | Inarrêtable | Reach a 100-day streak | `streak_reached` 100 | gold | v | 1 legendary key |
| 39 | `voice_of_the_people` | Voice of the People I, II, III | La voix du peuple I, II, III | Vote for the server 10, 50, 150 times | `vote_cast` count | bronze, silver, gold | v | 1 vote key at III |
| 40 | `beta_tester` | Beta Tester | Bêta-testeur | Test the server before its public opening | `admin_grant` | silver | v | retired at opening (1 Feb 2027) |
| 41 | `staff` | Staff | Équipe d'Arffornia | Be part of the Arffornia staff | `role_held` roles admin/progression_editor/team_editor/user_editor | silver | v |  |
| 42 | `event_goer` | Party Animal | Toujours partant | Take part in an official server event | `event_result` participant | bronze | v |  |
| 43 | `jackpot` | Jackpot! | Jackpot ! | Win a legendary reward from a crate | `crate_opened` legendary | silver | v |  |

Checks on this list: 4 of 43 are hidden or secret (under one in five). Keys from the whole list: 14 at most per
player, under the budget of 15. Titles: 4. No reward on a fun, hidden or secret entry, nor on a bronze level of a
counter. No counter on a loopable action (the pumpkin counter counts carved pumpkins obtained, which costs a pumpkin
each). Every trigger is an event the game or the website already has: no per-tick scan. `sky_high` uses `last: true`
and `completionist` uses `all: true`, so both follow the published progression instead of fixed numbers.
`day_one` and `beta_tester` carry the window 1 January 2026 to 31 January 2027: they retire on their own once the
server opens to the public on 1 February 2027. Advancement-based badges set `show_toast: false`, since vanilla
already shows a toast for the same moment.

## Testing

| Layer | Test |
|---|---|
| Mods, unit | Catalogue load and refusal; trigger and condition matching reused from 023; level ladder; counter with `distinct_positions`; creative and tutorial dimension ignored; `available` window; burst pause |
| Mods, GameTest | A multiblock formed unlocks once, toasts once, writes the outbox; a second firing does nothing; a team achievement reaches an offline member; a web notice is toasted once; a catalogue update applies without restart |
| Website, feature | Unlock API idempotent (same key twice gives one row); wrong `source` refused; window with grace; reward created in the same transaction; revoke keeps the delivered reward; backfill dry run equals the real run; privacy switch hides the wall, badge pages, scoreboard and podium slides; rarity hidden under 30 eligible players; score from tier points, revoke removes points, ties by date |
| Website, unit | Rarity bands; lint rules (hidden share, key budget, reward on fun, text budgets, parity) |
| Website, browser | Badge wall, showcase picker, catalogue page, scoreboard, podium slide, EN and FR, phone width (Playwright) |
| E2E (004) | Toast and firework screenshots for each tier and a secret, EN and FR |
| People | Brian reviews the starting names and icons in one batch |

## Migration

None in data: no achievement exists. The first release publishes the starting catalogue, runs the
backfill dry run, then the backfill for badges only. If 024 ships after 023, the `liftoff` badge
is backfilled from tutorial state and its key is not granted again (the tour already gave it).

## Decisions

Answered by Brian on 29 Nov 2026; D11 on 30 Nov 2026.

| # | Decision | Answer |
|---|---|---|
| D1 | Where the catalogue lives, where unlocks show | **The website**, with an admin editor; the mod keeps a copy. Unlocks show in game (chat line, firework, toast, the Achievements screen) **and** on the website (the player's profile page) |
| D2 | An achievement score with a scoreboard | **Yes**, changed from the recommendation. Points by tier (see **Achievement score**), a scoreboard on the website, and an extra **Achievements** slide in the home page top-3 podium carousel, next to milestones, score, streak and deliveries |
| D3 | Which achievements carry keys | Only big steps (tutorial, stage 2, last stage, top of a ladder, event winners); at most 15 keys per player over the whole catalogue |
| D4 | Server chat announcements | Gold, diamond, `first_on_server` and events to the server; the team for the rest |
| D5 | Badge wall public by default | **Yes**, with its own switch, separate from the progression switch |
| D6 | Seasonal badges come back | **No**: a new dated badge each year, doable in one evening, dates on the card from the start |
| D7 | Team badges for players who join later | **No**: only what the team does while the player is a member |
| D8 | Backfill rewards | The badge yes, the reward no |
| D9 | Rarity before 30 active players | Hidden, tier only; rarity shows from 30 active players |
| D10 | Vanilla advancements screen or our own | **Our own**: a dedicated **Achievements** screen in game, plus the website. Vanilla and mod advancements are only triggers, never the display |
| D11 | Second pass after the v1 review (30 Nov 2026) | Keys by default, titles for at most 4 prestige badges; `day_one` before 1 February 2027 (public opening); more late-game ladders and classic badges (43 entries); Beta Tester and Staff badges; the profile and podium show the three most impressive badges until the player picks |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Achievement schema and lint | docs, Website | Schema next to this page; lint rules with unit tests | S |
| 2 | Catalogue, unlocks, progress tables and API | Website | Feature tests above | M |
| 3 | Engine on the TriggerBus, attachment, outbox, new triggers and conditions | Mods | Unit tests and GameTests above; needs 023 work item 2 | M |
| 4 | Toast, firework, Achievements screen, chat lines | Mods | Screenshots EN/FR per tier | M |
| 5 | Web evaluator: votes, streaks, account age, event results | Website | Feature tests | S |
| 6 | Rewards from unlocks, key budget | Website | Reward in the same transaction; budget lint | S |
| 7 | Badge wall, showcase, privacy switch, catalogue and badge pages | Website | Playwright tests | M |
| 8 | Achievement score, scoreboard page, Achievements podium slide, showcase on the podium | Website | After the podium carousel lands; feature and Playwright tests | S |
| 9 | Rarity job | Website | Bands from a fixture; hidden under 30 eligible players | S |
| 10 | Admin editor, dry run, grant and revoke, event results, stats | Website | Feature tests; audit log | M |
| 11 | Backfill command and the single summary toast | Website, Mods | Dry run equals run; one toast on join | S |
| 12 | Starting catalogue, icons, EN/FR texts | Website, Assets | 43 entries pass the lint; Brian reviews the names | S |
