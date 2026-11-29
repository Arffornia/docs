# 024 · Achievements and badges

| | |
|---|---|
| **Status** | Draft: needs decisions |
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
3. **The moment:** an in-game toast in the advancement style, a team or server chat line for big
   ones, and an achievements screen.
4. **The badge wall** on the website profile, with rarity, a showcase of three badges, and the
   podium carousel of the home page.
5. **Events and seasonal badges, anti-abuse rules, backfill, admin tools.**

A starting catalogue of 26 achievements is at the end, before the questions.

## Goals

- Fun first: achievements mark what players already enjoy or point at fun they would miss. No
  grind that is not normal play (research lesson 1).
- Data, not code: a new achievement is a catalogue entry. A new trigger type is a code change
  with a test, as in 023.
- The server decides. A client report never unlocks anything.
- Every unlock is recorded once, on the website, and survives outages on either side.
- Badges are earned only. Never sold, never in the shop, never traded (008, 020 D1).
- English and French, per player (ADR 0014).
- Players choose whether their wall is public.

## Non-goals

- A quest book or a list of tasks to follow. 017 milestones are the path; achievements are side
  marks.
- A score leaderboard (question 2).
- Replacing vanilla or mod advancements. They stay as they are; the engine can read them.
- Cosmetics themselves (initiative [#34](https://github.com/Arffornia/docs/issues/34)). An
  achievement can grant one; it does not define one.

## Player experience

### In game

- **The toast.** Top right, the place players know from vanilla advancements: the badge icon in
  its tier frame, "Achievement unlocked" ("Succès débloqué"), the name, 6 s, a short sound. A
  gold or diamond achievement plays a longer chime. A secret one says "Secret found!" ("Secret
  découvert !"). Toasts queue: one at a time, at least 4 s apart.
- **Progress.** A counter achievement (deliver 50 milestones) shows one progress toast at half
  way ("25 / 50"), never more (Steam's `IndicateAchievementProgress` advice).
- **Chat.** Each achievement has an `announce` level: `none`, `team` (default) or `server`. A
  server line is clickable and shows the badge card on hover.
- **The achievements screen.** A native screen (018), opened from a button in the tutorial menu
  of 023, the pause screen, or `/achievements`. No new key. Tabs by category; each card shows the
  badge, name, description, progress bar, unlock date and rarity. Locked badges are grey.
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
```

| Surface | Shows |
|---|---|
| **Showcase** | Three badges the player picks, at the top of the profile, next to the skin. Empty until the player picks; then the three rarest by default |
| **Badge wall** | A section of the profile, under the streak calendar. Earned badges in colour with the tier frame, the date and the rarity label. Visible locked ones in grey with a progress bar. Hidden ones as a grey `?` with their hint. Secret ones only as a count: "2 secrets left to find" |
| **Badge card** | Hover or tap: name, description, tier, "Earned by 12 % of players", unlock date, and for a retired badge "Retired: no longer earnable" |
| **Badge page** | `/badges/{id}`: big icon, description, rarity, the first player who earned it and the last ten, among public walls only |
| **Catalogue** | `/badges`: every visible achievement with its rarity, so a player can find what to try next. Hidden ones show their hint, secret ones are not listed |
| **Podium carousel** | The home page podium (being built) shows each podium player's showcase under their name. One carousel slide can show "Recently earned rare badges": public walls, rarity under 5 %, the last 7 days |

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
  ENG --> TOAST[Client toast and screen]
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
| `category` | `tutorial`, `progression`, `factory`, `team`, `community`, `fun`, `event`. Tabs on the screen and the wall |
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
| `milestone_delivered`, `stage_opened` | Progression ladders (017) |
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
  (question 9).
- **Visibility.** At most one achievement in five is hidden or secret (a lint rule). `hidden` is
  for things worth discovering with a hint. `secret` is for jokes and surprises whose description
  would spoil them. Everything else is `visible` with a clear description: players look answers up
  anyway (Xbox community, research section 1).
- A player can reveal a hidden achievement's text on their own screen, as Steam's spoiler reveal.
  It does not change anything else.

### Teams

017 progressions belong to teams. A team achievement (`scope: team`) is earned by **every member
in the team when the trigger fires**, online or not. A player who joins later does not get it for
events before they joined (question 7). A player achievement counting team events, like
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
| Titles | An achievement may grant a chat title (008 `title`, a LuckPerms node, 009), for example "Pionnier". The player picks one title to show |
| Never | Badges are never bought, never in the shop, never traded. The 008 rule holds: everything is earnable by playing |

### Events and seasonal badges

| Kind | How it is earned | Example |
|---|---|---|
| Seasonal, in game | A normal trigger with `available` set; the id carries the year | `arffornia:pumpkin_patrol_2026`, 31 October to 2 November |
| Event participation | `event_result` with the participants list, entered by an admin on the event page of the website | Took part in the build contest of December 2026 |
| Event winner | `event_result` with the podium | Won the build contest, diamond tier |

- A seasonal badge is dated and never comes back. Next year has a new badge with a new year, so a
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
- **Backfill grants badges, not rewards** (question 8). Otherwise publishing a new achievement with
  a key would hand out keys to everyone at once.
- **No toast storm.** On their next join a player sees one toast: "7 badges earned from your past
  play". The chat stays silent for backfilled unlocks.
- There are no real players yet, so the first backfill concerns testers. The tool exists for the
  achievements added later.

### Privacy

- A new switch on the profile, next to the progression switch of 019: **Show my badges**. Public
  by default (question 5).
- A private wall shows only to its owner and admins. The player is left out of badge pages, recent
  earners and the podium slide. Their unlocks still count, anonymously, in rarity shares.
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

Twenty-six entries. `T` is the tier, `V` the visibility (`v` visible, `h` hidden, `s` secret).
Rewards are listed only where there is one.

| # | Id | EN name | FR name | Earned when | Trigger | T | V | Reward |
|---|---|---|---|---|---|---|---|---|
| 1 | `liftoff` | Liftoff! | Décollage ! | You finish the base tutorial | `tutorial_completed` `new_player` | bronze | v | 1 streak key (023 D4) |
| 2 | `going_up` | Going Up | Ça monte ! | You craft your first Space Elevator | `item_crafted` | bronze | v | |
| 3 | `signed_delivered` | Signed, Sealed, Delivered | Colis livré | Your first real milestone is delivered | `milestone_delivered` | bronze | v | |
| 4 | `goal_getter` | Goal Getter I, II, III | Chasseur d'objectifs I, II, III | Your team delivers 10, 50, 150 milestones while you are in it | `milestone_delivered`, count | bronze, silver, gold | v | 1 vote key at III |
| 5 | `core_business` | Core Business | Au cœur du sujet | Your team opens stage 2 with the Noyau module | `stage_opened` 2, team | silver | v | 1 streak key |
| 6 | `sky_high` | Sky's Not the Limit | Plus haut que le ciel | Your team opens the last stage | `stage_opened` with `last: true`, team | diamond | v | 1 legendary key |
| 7 | `trailblazer` | Trailblazer | Pionnier | Your team is the first on the server to open a stage | `stage_opened`, `first_on_server` | gold | v | title "Pionnier" |
| 8 | `some_assembly` | Some Assembly Required | Kit à monter soi-même | You form your first Arffornia multiblock | `multiblock_formed` | bronze | v | |
| 9 | `atom_smasher` | Atom Smasher | Casseur d'atomes | You form the Particle Accelerator | `multiblock_formed` (022) | gold | v | |
| 10 | `never_sleeps` | The Factory Never Sleeps | L'usine ne dort jamais | Your machines finish 1,000, 10,000, 100,000 recipes | `machine_output`, count | bronze, silver, gold | v | |
| 11 | `better_together` | Better Together | Plus on est de fous | You join a team | `team_joined` | bronze | v | |
| 12 | `field_trip` | Field Trip | Sortie scolaire | You finish the tour with a friend in the same plot | `tutorial_completed`, party of 2 or more | bronze | v | |
| 13 | `home_sweet_home` | Home Sweet Home | On est bien chez soi | You claim your first chunk | `claim_entered` own claim, first | bronze | v | |
| 14 | `creature_of_habit` | Creature of Habit | Fidèle au poste | You reach a 7-day streak | `streak_reached` 7 | bronze | v | |
| 15 | `clockwork` | Clockwork | Réglé comme une horloge | You reach a 28-day streak | `streak_reached` 28 | silver | v | |
| 16 | `civic_duty` | Civic Duty | Devoir citoyen | You vote for the server for the first time | `vote_cast` | bronze | v | |
| 17 | `unboxing` | Unboxing Day | Jour de déballage | You open your first crate at spawn | `crate_opened` | bronze | v | |
| 18 | `regular` | One of the Regulars | Un habitué | You play 100 hours | `stat_reached` `play_time` | silver | v | |
| 19 | `night_shift` | Night Shift | Équipe de nuit | You deliver a milestone in the middle of the night | `milestone_delivered`, `time_of_day` 18000 to 23000 | bronze | h: "Some deliveries happen after dark" | |
| 20 | `access_denied` | Access Denied | Accès refusé | 25 recipes refuse you because they are locked | `recipe_locked`, count | bronze | h: "Patience is also a skill" | |
| 21 | `eat_cake` | Let Them Eat Cake | Qu'ils mangent de la brioche | You put a cake on top of a Space Elevator | `place_block` cake, `block_nearby` Space Elevator below | bronze | s | |
| 22 | `took_stairs` | Should Have Taken the Stairs | J'aurais dû prendre l'escalier | You die from a fall next to a Space Elevator | `player_died` fall, `block_nearby` Space Elevator | bronze | s | |
| 23 | `architects_choice` | Architect's Choice | Coup de cœur des architectes | Staff features your build on the website | admin grant | gold | v | title "Architecte" |
| 24 | `pumpkin_patrol_2026` | Pumpkin Patrol 2026 | Patrouille citrouille 2026 | You carve 20 pumpkins between 31 October and 2 November 2026 | `item_obtained` carved pumpkin, count, `available` | bronze | v | |
| 25 | `champion` | Champion | Champion | You win an official server event | `event_result`, winner | diamond | v | 1 legendary key |
| 26 | `day_one` | Day One | Présent dès le premier jour | Your account exists before the public opening | `account_created_before` | silver | v | retired at opening |

Checks on this list: 4 of 26 are hidden or secret (under one in five). Keys from the whole list:
5 at most per player, under the budget of 15. No reward on a fun, hidden or secret entry. No
counter on a loopable action (the pumpkin counter counts carved pumpkins obtained, which costs a
pumpkin each; `distinct_positions` is not needed). `sky_high` uses `last: true` so it follows the
highest stage of the published progression (11 today, 017) instead of a fixed number.

## Testing

| Layer | Test |
|---|---|
| Mods, unit | Catalogue load and refusal; trigger and condition matching reused from 023; level ladder; counter with `distinct_positions`; creative and tutorial dimension ignored; `available` window; burst pause |
| Mods, GameTest | A multiblock formed unlocks once, toasts once, writes the outbox; a second firing does nothing; a team achievement reaches an offline member; a web notice is toasted once; a catalogue update applies without restart |
| Website, feature | Unlock API idempotent (same key twice gives one row); wrong `source` refused; window with grace; reward created in the same transaction; revoke keeps the delivered reward; backfill dry run equals the real run; privacy switch hides the wall, badge pages and podium slide; rarity hidden under 30 eligible players |
| Website, unit | Rarity bands; lint rules (hidden share, key budget, reward on fun, text budgets, parity) |
| Website, browser | Badge wall, showcase picker, catalogue page, podium slide, EN and FR, phone width (Playwright) |
| E2E (004) | Toast screenshots for each tier and a secret, EN and FR |
| People | Brian reviews the starting names and icons in one batch |

## Migration

None in data: no achievement exists. The first release publishes the starting catalogue, runs the
backfill dry run, then the backfill for badges only. If 024 ships after 023, the `liftoff` badge
is backfilled from tutorial state and its key is not granted again (the tour already gave it).

## Decisions needed

| # | Decision | Recommendation |
|---|---|---|
| D1 | Where the catalogue lives | The website, with an admin editor; the mod caches it |
| D2 | A total score with a leaderboard | No, at launch |
| D3 | Which achievements carry keys | Only milestone-like ones; a budget of 15 keys per player |
| D4 | Server chat announcements | Gold, diamond, `first_on_server` and event winners only |
| D5 | Badge wall public by default | Yes, with its own switch |
| D6 | Seasonal badges come back | No: a new dated badge each year |
| D7 | Team badges for players who join later | No |
| D8 | Backfill rewards | Badges only, no rewards |
| D9 | Rarity before 30 active players | Hidden, tier only |
| D10 | Vanilla advancements screen or our own | Our own screen and wall; advancements as a trigger |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Achievement schema and lint | docs, Website | Schema next to this page; lint rules with unit tests | S |
| 2 | Catalogue, unlocks, progress tables and API | Website | Feature tests above | M |
| 3 | Engine on the TriggerBus, attachment, outbox, new triggers and conditions | Mods | Unit tests and GameTests above; needs 023 work item 2 | M |
| 4 | Toast, achievements screen, chat lines | Mods | Screenshots EN/FR per tier | M |
| 5 | Web evaluator: votes, streaks, account age, event results | Website | Feature tests | S |
| 6 | Rewards from unlocks, key budget | Website | Reward in the same transaction; budget lint | S |
| 7 | Badge wall, showcase, privacy switch, catalogue and badge pages | Website | Playwright tests | M |
| 8 | Podium carousel slide and showcase on the podium | Website | After the podium carousel lands; Playwright test | S |
| 9 | Rarity job | Website | Bands from a fixture; hidden under 30 eligible players | S |
| 10 | Admin editor, dry run, grant and revoke, event results, stats | Website | Feature tests; audit log | M |
| 11 | Backfill command and the single summary toast | Website, Mods | Dry run equals run; one toast on join | S |
| 12 | Starting catalogue, icons, EN/FR texts | Website, Assets | 26 entries pass the lint; Brian reviews the names | S |

## Questions pour Brian

1. **Où vit la liste des succès : sur le site ou dans le mod ?**
   Contexte : si elle vit sur le site, un admin ajoute un succès depuis une page web, sans
   nouvelle version du mod. Si elle vit dans le mod, chaque ajout demande une mise à jour.
   Exemple : tu organises un concours de construction samedi. Avec le site, tu crées le badge
   « Champion du concours » vendredi soir en cinq minutes.
   Recommandation : sur le site, avec un éditeur admin. Le mod garde une copie pour marcher
   même si le site est en panne.

2. **Faut-il un score total de succès avec un classement ?**
   Contexte : Hypixel donne des points par succès et un total. Un total pousse à chercher les
   succès faciles en masse et fait doublon avec les points de progression du podium.
   Exemple : un joueur passe une soirée à faire 30 petits succès juste pour monter au classement.
   Recommandation : pas de score au lancement. Le niveau (bronze, argent, or, diamant) et la
   rareté suffisent à montrer ce qui est difficile.

3. **Quels succès donnent des clés de caisse ?**
   Contexte : la recherche montre qu'une récompense sur une action déjà amusante peut la rendre
   moins amusante. Les clés viennent déjà surtout de la série de connexions (020).
   Exemple : « Décollage ! » (fin du tutoriel) donne une clé quotidienne, comme tu l'as décidé.
   « Qu'ils mangent de la brioche » (un gâteau sur l'ascenseur) ne donne rien, juste le badge.
   Recommandation : des clés seulement pour les grandes étapes (tutoriel, palier 2, dernier
   palier, haut d'une série, victoire d'événement), au plus 15 clés par joueur pour toute la liste.

4. **Quels succès sont annoncés à tout le serveur dans le chat ?**
   Contexte : chaque annonce rend le serveur vivant, mais trop d'annonces deviennent du bruit.
   Exemple : « Brian a débloqué Casseur d'atomes » s'affiche pour tout le monde, alors que
   « Ça monte ! » ne s'affiche que pour ton équipe.
   Recommandation : tout le serveur pour les succès or et diamant, le premier du serveur, et les
   gagnants d'événements. L'équipe pour le reste.

5. **Le mur de badges est-il public par défaut ?**
   Contexte : la progression est déjà publique par défaut, avec un interrupteur (019). Les badges
   sont faits pour être montrés.
   Exemple : un visiteur ouvre ton profil et voit tes trois badges préférés et ton mur. Un joueur
   discret coche « Masquer mes badges » et n'apparaît plus sur les pages de badges.
   Recommandation : public par défaut, avec son propre interrupteur, séparé de celui de la
   progression.

6. **Les badges saisonniers reviennent-ils l'année suivante ?**
   Contexte : un badge qu'on ne peut plus jamais avoir crée de la pression (peur de rater). Un
   badge qui revient chaque année perd sa valeur.
   Exemple : « Patrouille citrouille 2026 » n'existe que du 31 octobre au 2 novembre 2026. En 2027,
   un nouveau badge « Patrouille citrouille 2027 ».
   Recommandation : un nouveau badge daté chaque année, faisable en une soirée, et la date écrite
   sur la carte du badge dès le début.

7. **Un joueur qui rejoint une équipe avancée reçoit-il les badges d'équipe déjà gagnés ?**
   Contexte : les jalons appartiennent à l'équipe. Si on donne les anciens badges, rejoindre une
   équipe avancée devient un moyen de collectionner des badges sans jouer.
   Exemple : un joueur rejoint une équipe au palier 4. Il n'a pas « Au cœur du sujet » (palier 2),
   mais il aura « Plus haut que le ciel » si l'équipe ouvre le dernier palier avec lui.
   Recommandation : non, seulement ce que l'équipe fait pendant qu'il en est membre.

8. **Quand on ajoute un succès, les joueurs qui le méritent déjà le reçoivent-ils avec sa
   récompense ?**
   Contexte : le site peut retrouver qui a déjà livré 50 jalons ou fait 28 jours de connexion.
   Donner aussi les récompenses distribuerait d'un coup des clés à tout le monde.
   Exemple : tu ajoutes « Chasseur d'objectifs III » avec une clé. Les 3 équipes qui ont déjà 150
   jalons reçoivent le badge, et un seul message « 1 badge gagné grâce à ta partie passée ».
   Recommandation : le badge oui, la récompense non.

9. **Afficher la rareté (« 12 % des joueurs ») dès le premier jour ?**
   Contexte : avec peu de joueurs, un pourcentage ne veut rien dire : un joueur sur 10, c'est
   déjà 10 %.
   Exemple : avec 8 joueurs actifs, le mur affiche seulement « Or » ; à partir de 30 joueurs
   actifs, il affiche aussi « Épique, 3 % des joueurs ».
   Recommandation : afficher la rareté seulement à partir de 30 joueurs actifs.

10. **Utiliser l'écran des progrès de Minecraft ou notre propre écran ?**
    Contexte : Minecraft a déjà des « progrès » (advancements) avec un écran et des notifications.
    Avec 330 mods, cet écran est déjà plein, il ne connaît pas le site, ni la rareté, ni le
    français et l'anglais par joueur.
    Exemple : un mod donne déjà un progrès « Premier moteur ». Notre succès peut s'appuyer dessus
    sans recoder sa détection.
    Recommandation : notre propre écran et le mur du site, et les progrès de Minecraft et des mods
    utilisés comme déclencheurs.
