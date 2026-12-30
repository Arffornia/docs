# 023 · Tutorials: a short, optional welcome and a generic tutorial engine

| | |
|---|---|
| **Status** | Implemented as of 2026-12-24. The launch it teaches is now the rocket's, and a first line tutorial was added. Accepted (decisions by Brian, 29 Nov 2026), no question open · The Crafter Block is retired (owner decision 2026-12-09, [decisions log](../decisions/log.md)): its mentions below are historical |
| **Milestone** | M3 · Gameplay foundations |
| **Repos** | Arffornia_Mods (engine, tutorial dimension, HUD, Ponder scenes), Arffornia_Website (viewer highlight, stats), Arffornia_Provisioning (spawn gate, permissions), docs |
| **Related** | [007](007-loading-and-title-screen.md) (the factory that powers on) · [008](008-economy-and-rewards.md) (typed rewards) · [009](009-ranks-roles-permissions.md) (permissions) · [017](017-progression-model/spec.md) (stages, milestones, [stage 1 tutorial graph](017-progression-model/stage1-tutorial.json)) · [018](018-ui-framework.md) (HUD and screens) · [019](019-progression-editor-and-stats.md) (stats) · [020](020-crates-and-keys.md) (crate keys, spawn) · [021](021-unified-guide.md) (GuideME guide) · [024](024-achievements-and-badges.md) (achievements and badges) · [ADR 0014](../decisions/0014-localize-per-player.md) · [ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md) · [research note](../research/onboarding.md) |

## Summary

A new player joins a pack of about 330 mods and one custom mod whose rules no other pack has: a
Space Elevator that completes milestones by delivery, stages that open at 80 %, team
progressions, the Crafter, the Smelter and the progression viewer. When this was written, nothing explained them.

This spec adds:

1. **A welcome card** on first join with four paths: the tour, the rules on one page, joining a
   friend, or building. None is forced, and the game is fully playable without any of them.
2. **The tour** (`new_player`): about 4 minutes, played by doing, in a private copy of a small
   factory that powers on as the player learns. It can be left at any moment and replayed with
   `/tutorial begin new_player` or the gate at spawn.
3. **First steps** (`first_steps`): the tracker follows the player into their real world until
   their first real milestone is delivered.
4. **The field guide**: one short tip the first time something happens in the real world, kept
   in a tips log to read again.
5. **A generic tutorial engine**: tutorials are data files with steps, triggers, conditions,
   actions and rewards. Later tutorials (the Noyau module, a mod's first machine) are new files,
   not new code.

The tutorials teach what only Arffornia has. Create's Ponder, GuideME and the stage 1 tutorial
milestones of 017 already teach the mods.

## Goals

- Playable without any tutorial (research lessons 1 and 10). Nothing is lost by skipping: the
  Space Elevator is a normal crafted item (a shaped crafting-table recipe), and `first_steps`
  and the field guide teach its recipe to players who skip the tour.
- After the tour, a player knows how to craft a Space Elevator, pick a milestone, deliver it,
  read a stage, and why a recipe is locked, and has a concrete first goal in their own world.
- Never blocking: every step can be skipped at once, and the tour left at any moment.
- Never boring: each step asks the player to do something within 10 seconds. Two lines of text on
  screen at most.
- Impressive: the tour's factory wakes up as the player learns, in the visual language of the
  loading screen (007), and the player launches their own capsule.
- Every player has a path: the veteran, the vanilla friend, the impatient one, the slow reader,
  the builder.
- One engine, one command, one gate block, one state per player and tutorial id.
- English and French, per player (ADR 0014), readable by a B1 reader.
- Drop-off per step is visible to admins.

## Non-goals

- Teaching third-party mods step by step. The tutorials link to Ponder scenes and guide pages.
- Replacing the stage 1 tutorial milestones of 017. They stay the real first goals.
- A quest book. The pack has no FTB Quests and this spec does not add one.
- Voice acting, NPC dialogue trees, cutscenes longer than 10 seconds.

## Player experience

### The journey

```mermaid
flowchart TD
  J([First join: food kit]) --> C{Welcome card}
  C -->|Show me around, 4 min| Q{Free tour room?}
  Q -->|yes| T0[Tour plot: opening film, 32 s]
  Q -->|no| W[Queue: rules page and first steps<br/>while waiting]
  W -->|room ready| T0
  C -->|Just the rules, 1 min| R[Rules page: six pictures]
  C -->|Join a friend| F[Team request to a friend,<br/>teleport once accepted]
  C -->|I'm here to build| B[Builder tips on, factory tips off]
  C -->|Esc| H[Tutorial chip on the HUD for 30 min]
  T0 --> TC[Craft the Space Elevator]
  TC --> T1[Pick a goal in the viewer]
  T1 --> T2[Deliver: unlock, stage band moves]
  T2 --> T3[Use the unlock: Crafter]
  T3 --> T4[Form the Smelter]
  T4 --> T5[Launch: badge, crate key, back home]
  T5 --> FS[First steps in the real world]
  R --> FS
  F --> FS
  H --> FS
  FS --> FG[Field guide: one tip per first time]
  B --> FG
  FS -.->|/tutorial, the gate, the chip| T0
  T2 -.->|leave or skip at any step| FS
```

### The welcome card

On first join, once the world has loaded, the player sees one card over the spawn view (a native
screen, 018). One line at the top says: "Your inventory stays safe in every tutorial."

| Button | Does | Tips after |
|---|---|---|
| **Show me around** (about 4 min) | Teleports straight into a tour plot. No walk, no second question | factory on |
| **Just the rules** (1 min) | A one-page card: six pictures with one line each (Space Elevator, milestones, delivery, stages and the Noyau module, locked recipes, teams). Touches nothing in the world | factory on |
| **Join a friend** | Lists online players. Picking one sends a team request (FTB Teams). Once the friend accepts, one teleport to them is offered. The tour can still be played later, together | factory on |
| **I'm here to build** | Builder tips on, factory tips off. Opens the builder page of the guide: where to build, claims, decoration workbenches, how to get materials from a teammate | builder on |

`Esc` closes the card without choosing. The card does not come back, but a small **Tutorial** chip
stays on the HUD for the first 30 minutes of play, with the key that opens the tutorial menu. A
click or the key opens the menu; the chip can be closed.

Every new player gets a stack of food on first join, and nothing else. The Space Elevator is not
in the kit (D3): it is a shaped crafting-table recipe, and the tour, `first_steps` and the field
guide teach it. The tour never holds back something a player needs.

### The tour, `new_player`

The tour runs in a private plot of the tutorial dimension: a small, half-built factory around an
empty Space Elevator pad. The player crafts the Elevator and places it on the pad, then each step
powers one more part of the factory. At the end the line runs and the Elevator the player crafted
launches its rocket.

| # | Step | The player does |
|---|---|---|
| 1 | craft_elevator | Crafts a Space Elevator and places it on the pad |
| 2 | pick_goal | Presses `[G]` and targets First power |
| 3 | deliver | Delivers what the Space Elevator shows, then launches |
| 4 | use_unlock | Crafts a Create hand crank at the crafting table |
| 5 | build_smelter | Places the missing Item Output Port |
| 6 | form_smelter | Uses the Wrench on the Smelter controller |
| 7 | use_smelter | Opens the Smelter and makes a first steel |
| 8 | launch | Uses the launch post to launch the rocket; the guided view follows it |
| 9 | liftoff | Watches the rocket leave; crate key and Wrench |

The tour file announces 5 minutes.

The camera flight over the factory is the opening film: six captioned shots, about 32 s, each outlining what its caption
names. It plays by itself once per player, on their first start, over the first step; the jump key skips it and the
tutorial menu replays it (owner, 2026-12-29, [Mods#391](https://github.com/Arffornia/Arffornia_Mods/pull/391)). The
"about 4 minutes" elsewhere in this spec is the first target.

- The tracker shows the objective **and** its hint from the start, so a slow reader is never
  "stuck" by a timer. `[H]` toggles a compact one-line mode for those who want less.
- **Skip step** is always available (`[H]` held, the pause screen, `/tutorial skip`). A step
  never waits on a timer to be skippable.
- If no progress happens for 30 s, the highlight pulses; it never auto-completes the step. No
  step moves the camera: only the opening film and the guided view of the launch do.
- The tour uses the real first milestone (**First power**, `first_power` in
  [stage1-tutorial.json](017-progression-model/stage1-tutorial.json)), so the player meets the
  same card in their world.
- **Only Arffornia, never vanilla basics** (D8). The tour assumes the player knows Minecraft: no
  step teaches moving, mining, the inventory or how a crafting table works. Step 1 teaches the
  Space Elevator's recipe, not crafting. A step is in the tour only if a player who knows vanilla
  and other modpacks would still not know it.
- Teams are not a tour step: a friend can be invited into the plot (`/tutorial invite`), and the
  **Join a friend** path and a field guide tip teach the rest.

### First steps in the real world

`first_steps` is a world tutorial (`space: world`, steps in order) that starts when the player
leaves the tour, picks **Just the rules**, or closes the card. It uses the same HUD tracker:

| # | Objective | Done when |
|---|---|---|
| 1 | Craft a Space Elevator at a crafting table | `item_crafted` Space Elevator, or the player holds one, or the team has one placed |
| 2 | Place your Space Elevator where its preview shows green | `place_block` Space Elevator, or the team already has one |
| 3 | Build your Space Elevator's quay and launch pad | `elevator_built` phase 1, or the team already built it or delivered First power |
| 4 | Press `[G]` and target the goal **First power** | `milestone_targeted`, or already targeted or delivered |
| 5 | Deliver what your launch post shows, then launch | `milestone_delivered` |

The tracker of step 1 lists what is still missing for the recipe (for example `2 / 2 diamonds`,
`9 / 21 iron`), computed from the inventory, so the player always knows what to gather. It reads
the ingredients from the recipe at runtime, never from the tutorial file, so a new Space Elevator
recipe (D9) needs no tutorial change.

It ends with the first real milestone, the moment the player has done the whole loop alone. A
player who joined a team further ahead skips to the first step their team has not done: a team
that already has a placed Space Elevator skips steps 1 and 2. One Space Elevator per team is
enough; nobody needs to craft their own.

### The first line

After First power, a second lesson teaches to link a Smelter to an Assembler: [The first line](023-tutorials/first-line.md).

### Back in the world: the field guide

The field guide is a tips tutorial (`space: tips`): no order, each tip fires once, the first
time its trigger happens in the real world.

| Trigger, first time | Tip | Category | Priority |
|---|---|---|---|
| A recipe is refused because it is locked | "Locked. Unlocked by the goal **First power**. `[G]` to see it" | factory | high |
| The player holds a Space Elevator item | "Place it. This is where goals are delivered" | factory | high |
| First time the player holds a rare ingredient of the Space Elevator recipe, while the team has no Space Elevator | "This goes into a Space Elevator. `[R]` on it shows the recipe" | factory | high |
| A machine has had no power for 20 s | "This machine needs power" | factory | normal |
| A stage band reaches 80 % | "Build the Noyau module to open stage 2" | factory | normal |
| The player joins a team | "Your team shares one progression and its unlocks" | team | high |
| First claim, or first time near another team's claim | "Claimed land: only its team can build here" | builder | high |
| First decoration workbench | "Pick any variant of a block here, for free" | builder | normal |

- A tip is a toast with an icon, shown at least 8 s, closed with a click.
- High-priority tips show at once. Normal tips wait at least 2 minutes after the previous tip.
- Every tip shown goes into the **tips log** of the tutorial menu, to read again at any time.
- Categories switch on and off in the tutorial menu or with `/tutorial tips <category> on|off`.

### Coming back later

| Entry point | Does |
|---|---|
| The **tutorial gate** at spawn | A portal block bound to a tutorial id. Its hologram shows the name, length and the player's status. Walking in starts a 3 s countdown; stepping out cancels it |
| The **Tutorial** chip | First 30 minutes of play, opens the menu |
| `/tutorial` | Opens the tutorial menu: tutorials with length and status, **Start**, **Resume**, **Replay**, the rules page, the tips log, tip categories |
| `/tutorial begin <id>` | Starts or resumes a tutorial. `/tutorial new_player` is the same |
| The guide | A **Tutorials** page in the GuideME guide (021) lists them with the command |

## Design

### Architecture

```mermaid
flowchart LR
  DP[(Datapack<br/>arffornia_tutorial/id.json)] --> REG[TutorialRegistry<br/>validated on reload]
  NBT[(Plot template<br/>structure NBT)] --> PLOTS[PlotAllocator<br/>tutorial dimension]
  REG --> SES[TutorialSession<br/>per player or party]
  PLOTS --> SES
  EVT[Game events<br/>place, craft, deliver, team] --> TRG[TriggerBus]
  TRG --> SES
  SES --> ACT[Actions<br/>text, highlight, scene, power on]
  SES --> ST[(Player attachment<br/>arffornia:tutorials)]
  SES --> REW[RewardHandler<br/>typed rewards, 008]
  SES --> TEL[Telemetry<br/>metrics and events]
  ACT --> NET[Packets] --> HUD[Client: tracker, chip,<br/>highlights, camera, toasts]
  NET --> VIEW[Viewer card highlight<br/>web embed, 018]
  NET --> POND[Ponder scene<br/>or GuideME page]
```

The server decides when a step is done. The client draws the tracker, the highlights and the
camera, and reports what the server cannot see (a screen opened, the arrival finished). The server
uses those reports for pacing only, never to complete a step that grants anything.

### Tutorial definition

A tutorial is a JSON file in a datapack, `data/<namespace>/arffornia_tutorial/<id>.json`, reloaded
with `/reload`. The schema lives next to this page as
[`023-tutorials/tutorial.schema.json`](023-tutorials/tutorial.schema.json) (work item 1), with the
example below as [`example.tutorial.json`](023-tutorials/example.tutorial.json). A file that fails
the schema is refused at load with its path and the error, and the
previous version stays active.

```json
{
  "format": "arffornia.tutorial/1",
  "id": "arffornia:new_player",
  "version": 1,
  "title": "tutorial.arffornia.new_player.title",
  "minutes": 4,
  "space": {"type": "instanced", "template": "arffornia:tutorial/factory_v1", "party_max": 4},
  "requires": [],
  "rewards": [
    {"type": "key", "crate": "arffornia:streak", "count": 1}
  ],
  "steps": [
    {
      "id": "pick_goal",
      "objective": "tutorial.arffornia.new_player.pick_goal.objective",
      "hint": "tutorial.arffornia.new_player.pick_goal.hint",
      "on_enter": [
        {"type": "highlight", "target": {"viewer_card": "first_power"}},
        {"type": "hud", "icon": "arffornia:space_elevator"}
      ],
      "complete_when": {"trigger": "milestone_targeted", "milestone": "first_power"},
      "on_complete": [{"type": "power_on", "group": "elevator_lights"}, {"type": "sound", "id": "arffornia:tutorial.step"}],
      "solution": [{"type": "target_milestone", "milestone": "first_power"}]
    }
  ]
}
```

| Field | Meaning |
|---|---|
| `space` | `instanced` (a private plot from a template), `world` (the real world, steps in order) or `tips` (the real world, each step once, any order) |
| `requires` | Conditions to start: another tutorial done, a stage open, a permission |
| `steps[].objective` | The first tracker line. A lang key; `%key:<mapping>%` renders the player's current key |
| `steps[].hint` | The second tracker line |
| `steps[].checkpoint` | Default `true`. Resume point when the player leaves and comes back |
| `steps[].category`, `priority` | For `tips` tutorials: switchable category, `high` or `normal` |
| `on_enter`, `on_complete` | Actions, run in order |
| `complete_when` | One trigger and optional conditions. The step is done when the trigger fires and the conditions hold |
| `steps[].skip_if` | Conditions checked when the step starts: when they hold, the step is done at once (a team that already has a Space Elevator skips crafting one) |
| `solution` | What the test bot does to pass the step (Testing). Required on every step. Types: `target_milestone`, `deliver_milestone`, `place_block`, `break_block`, `interact_block`, `craft_item`, `obtain_item`, `insert_item` (`slot: fuel` for the fuel slot), `move_to`, `wait`, `client_report` |
| `preview` | Instanced only: the `shots` of a captioned film, inside the plot. It plays by itself on a player's first start, then from the **Watch the preview** button of the tutorial menu |
| `rewards` | Typed rewards of 008 and 020, granted once per player and tutorial, whatever the version. Badges are not rewards here: the achievements engine (024) listens to `tutorial_completed` and grants the badge |

### Triggers, conditions, actions

All are typed and registered in code; an unknown type fails the load. A new type is a code change
with a test.

| Trigger | Fired by |
|---|---|
| `enter_area` | The player enters a box, relative to the plot origin or absolute |
| `interact_block`, `place_block`, `break_block` | Block events, with an optional block id or tag. `place_block` can ask a `facing` |
| `item_obtained`, `item_crafted` | An item picked up from the ground, or a craft event, item and count |
| `item_held` | The player has the item, however it came (checked several times a second) |
| `machine_output` | An Arffornia machine finished a recipe (002) |
| `multiblock_formed` | A controller formed its structure |
| `port_opened` | The Wrench opened one side of a port in a formed structure, with an optional port block and, in a plot, `pos` |
| `milestone_targeted`, `milestone_delivered`, `stage_opened` | Progression events (017), on the session's progression |
| `recipe_locked` | A machine or the crafting grid refused a locked recipe |
| `machine_unpowered` | A machine had no power for a given time |
| `team_joined`, `claim_entered` | FTB Teams and FTB Chunks events |
| `station_left` | The player walks out of the safe station |
| `screen_opened`, `cinematic_done` | Client reports, pacing only |
| `confirm` | The player pressed **Continue** on a card |
| `wait` | Seconds elapsed |

| Condition | Arguments | Action | Does |
|---|---|---|---|
| `all`, `any`, `not` | conditions | `message`, `title`, `toast` | text, always lang keys or `{en, fr}` |
| `has_item` | item, count | `hud` | tracker line, icon, `n / m` |
| `tutorial_status` | id, status | `highlight` | block, area, slot, screen widget id, viewer card |
| `stage_at_least` | n | `hologram` | ghost blocks from a multiblock definition |
| `in_team` | | `scene` | open a Ponder scene or a GuideME page |
| `team_has` | milestone or block | `give`, `clear` | items, only inside a plot |
| `has_target` | milestone | | |
| `has_ingredients` | item: they hold what its recipe takes | | |
| `has_delivery` | milestone: the party holds, or put in the Space Elevator, what it takes | | |
| `permission` | node | `set_block`, `power_on` | change the plot, light a group of machines |
| `stock_taken` | | `stock` | leave items in a container of the plot, one share for each member. `stock_taken` holds once a share of everything is out |
| | | `launch_tower` | play the launch of the plot's Space Elevator |
| | | `close_screen` | close the machine or container the player has open, without a word. `title` does it too, or the screen would hide the text |
| | | `camera_path` | client camera along points, skipped with `Space` |
| | | `camera_tour` | captioned preview: 1-8 shots of 1-12 s, 40 s in all |
| | | `sound`, `particles`, `teleport` | feedback, move inside the plot or home. `particles` with an `item` shows crumbs of that item |

### State per player

One attachment per player, `arffornia:tutorials`, saved with the player data.

| Field | Per | Meaning |
|---|---|---|
| `status` | tutorial id | `not_started`, `in_progress`, `paused`, `completed`, `skipped` |
| `step` | tutorial id | current step id, always a checkpoint |
| `version` | tutorial id | version of the file last played |
| `started_at`, `completed_at`, `attempts` | tutorial id | for the menu and stats |
| `rewarded` | tutorial id | whether the reward was granted |
| `saved_inventory` | player | inventory, armour, XP, position and dimension, while in a plot |
| `tips_seen`, `tips_log` | tip id | tips already shown, the last 20 for the log |
| `tip_categories`, `welcome_choice`, `chip_until` | player | switches |

```mermaid
stateDiagram-v2
  direction LR
  [*] --> not_started
  not_started --> in_progress: begin
  in_progress --> paused: leave
  paused --> in_progress: resume
  in_progress --> completed: last step
  in_progress --> skipped: skip all
  paused --> skipped: skip all
  skipped --> in_progress: begin
  completed --> in_progress: replay
```

- **Leave** is `/tutorial leave`, a disconnect or a server stop. **Skip all** is the menu button.
- Closing the welcome card leaves `new_player` at `not_started`: skipping is never assumed.
- **Replay** starts at step 1 in a fresh plot. The reward is not granted again.
- **Resume** pastes the plot from the template and replays the steps already done: each one's solution
  and its `set_block`, `power_on`, `give` and `clear` actions, with triggers ignored. The factory is
  then in the right state: the Space Elevator stands and the goal is set. **Previous step** rebuilds a
  plot the same way, up to the step before; only the party leader can ask for it.
  A plot kept for its player is pasted again too, so its barrels are full.
- **A new version** of a tutorial resets nobody. The menu marks it "new".

### What the game points at

What is outlined is what the player can do now, on every step.

- The block highlights of a step are **stops**, in order. Only the last one whose `when` conditions
  hold for a member is shown; the first has no `when`. The server checks them several times a
  second. In the `craft_elevator` step of `new_player`: the barrel, then the crafting table once the ingredients
  are in hand, then the pad once the Elevator is.
- A stop's `text` replaces the step's hint while it shows. Stops belong in `on_enter`: one in
  `on_complete` is never shown.
- A `block` or `area` target can name where to `stand`, for a block that a wall or a machine hides:
  `{"block": [15, 6, 12], "stand": [15, 5, 14]}`. `stand` is the block of the player's feet, counted from the
  plot origin like `block`. It must be free, with a floor under it and a clear view of the target. The trail, the arrow
  and a lit tile on the floor lead there first, then to the target. They go straight to the target once
  the player is there, or sees the middle of the target from 4.5 blocks or less. Without `stand`, they always lead
  straight to the target.
- `has_ingredients` looks at one member and at the first recipe found for the item. `has_delivery`
  adds up the party, needs a sandbox milestone, and counts what is in the Space Elevator only in a
  plot where a step's `pos` places it.
- A screen widget is outlined only while it answers a click. Before that the Space Elevator screen
  outlines what is missing (`launch` and `build` are the two ids it knows): the tab to open, the player's own stacks to put in, or the lines still
  short. The hint says the same thing. A widget highlight can name the `milestone` it is for: on
  another goal, the Goal tab says so and outlines nothing.
- In the real world the target `team_block` is the Space Elevator of the player's team, followed when it
  is placed elsewhere. It is a landmark: an outline and a beam, but no trail, no arrow and no turn of the
  view, since the step may send the player away for materials. With no Elevator
  in the player's dimension there is no outline, and no text speaks of one.
- **Pick your next goal** leaves the HUD during a step that waits for something else.
- A recipe step keeps its recipe beside the open crafting table.
- When the pointed block is out of view, however close, an arrow on the edge shows the way. When a wall hides the
  block, the arrow follows the trail round it, then gives way to the trail once the player faces that way. The arrow
  and the trail never show together. The arrow never sits under the tracker. One of the mod's own toasts
  that would cover the tracker moves beside it or waits, and the game's recipe and advancement toasts stay
  hidden while a step shows.
- A plot tutorial that ends on a `wait` step plays its ending in the world: the Space Elevator
  opens no screen during that step.

### Commands and permissions

One root command, `/tutorial`, in the Arffornia mod. Permissions are NeoForge permission nodes, as
in `util/Permissions.java`, managed with LuckPerms (009).

| Command | Does | Permission (default) |
|---|---|---|
| `/tutorial` | Opens the tutorial menu | `arffornia.tutorial.play` (everyone) |
| `/tutorial begin [id]`, `/tutorial <id>` | Start or resume; default `new_player` | `arffornia.tutorial.play` |
| `/tutorial leave` | Leave now, state `paused`, back where the player was | `arffornia.tutorial.play` |
| `/tutorial skip` | Skip the current step | `arffornia.tutorial.play` |
| `/tutorial invite <player>` | Invite a friend into the plot | `arffornia.tutorial.invite` (everyone) |
| `/tutorial tips <category> on`, `off` | Field guide categories | `arffornia.tutorial.play` |
| `/tutorial admin start <players> <id>` | Start for someone | `arffornia.tutorial.admin` (op 2) |
| `/tutorial admin reset <player> [id]` | Back to `not_started`; reward flag kept unless `--rewards` | `arffornia.tutorial.admin` |
| `/tutorial admin status <player>` | Show the attachment | `arffornia.tutorial.admin` |
| `/tutorial admin plots` | List live plots, free one | `arffornia.tutorial.admin` |
| `/tutorial admin goto <id> <step>` | Jump to a step | `arffornia.tutorial.author` (op 2) |
| `/tutorial admin template save <id>` | Save the selected area as the plot template | `arffornia.tutorial.author` |
| `/tutorial admin test <id>` | Run the tutorial with its `solution` bot | `arffornia.tutorial.author` |

Keys, rebindable (018): **tutorial menu** `[U]`, **hint / compact mode** `[H]`, hold `[H]` to
skip a step. In a plot, `Esc` shows **Leave tutorial** on the pause screen. The viewer stays on
`[G]`. Default keys are checked against the pack's key list before release (work item 5).

### The tutorial space

An instanced plot per session. A shared hall at spawn would let players take each other's items,
break the props and crowd every step, and would make every step's state shared. Private plots cost
memory and cleanup (research lesson 14), so they are small, capped and loaded only while used.

| Piece | Rule |
|---|---|
| Dimension | `arffornia:tutorial`, void, no mobs, no weather, fixed time, no FTB Chunks claims |
| Plots | One per session, on a grid 1,024 blocks apart (farther than any view distance), pasted from the template when the session starts |
| Size | Template at most 48 x 24 x 48 blocks |
| Loading | Chunks force-loaded only while a member is inside |
| Budget | At most `max_plots` live plots (config, default 6), each for one session of up to `party_max` players (default 4). See **Concurrency** below |
| Reset | A freed plot is re-pasted, spread over ticks, before reuse |
| Party | The owner invites up to `party_max - 1` players. A step completes for the party when any member does it |
| Isolation | A player outside their plot's bounds is moved back. The dimension accepts only session members. Teleport commands (FTB Essentials `home`, `tpa`, `back`) are refused inside it |
| Items | On entry the inventory, armour, XP and position are saved in the attachment, then replaced by the tour kit. On leave, disconnect or crash they are restored. Nothing leaves the plot. Ender chest and drops are disabled |
| Progression | A **sandbox progression**: a private copy of the tutorial milestones, never sent to the website and never merged into the real one |
| Blocks | Only blocks tagged `arffornia:tutorial_editable` can be placed. A `place_block` step with a `pos` refuses the block anywhere else ("Place it where it glows."). One can be broken only in a tutorial that has a `break_block` step |
| Goals | When a step's `complete_when` names a sandbox milestone, only such goals can be targeted, and the goal cannot be cleared |

### Concurrency: many players at once

Several players can take the tour at the same time (D1). Each session gets its own plot, and
sessions share nothing but the dimension.

| Rule | Detail |
|---|---|
| Capacity | `max_plots` sessions at once (default 6), so up to 6 solo players, or up to 24 players in parties of 4. A friend invited into a plot (`/tutorial invite`) uses no new plot |
| Throughput | A tour lasts about 4 minutes and a reset about 10 s, so 6 plots serve about 80 tours an hour. In a launch-day wave of 30 solo players arriving over 10 minutes, the last one waits about 7 minutes, playing `first_steps` meanwhile |
| Plot states | `free`, `pasting`, `ready`, `in_use`, `resetting`. Only a `ready` plot is handed out. The allocator runs on the server thread only, so two sessions can never get the same plot |
| Warm pool | 2 plots are kept pasted and `ready`, so the teleport is instant. The others are pasted on demand, spread over ticks |
| All plots busy | The player joins a **queue** (first come, first served). The welcome card or gate says "All tour rooms are busy. You are number 2, about 3 minutes". Meanwhile the rules page opens and `first_steps` runs in the real world; nothing is lost by waiting |
| Room ready | The head of the queue gets a card: **Go now** or **Later**. No answer in 30 s, or **Later**, gives the room to the next player and removes this one from the queue; the gate or `/tutorial` puts them back at the end |
| Queue exits | A disconnect, `/tutorial leave` or starting the tour with a friend who already has a plot removes the player from the queue |
| No extra solo plot | When the pool is full, no extra plot is opened beyond `max_plots`: the cap exists to bound memory and chunk loading (research lesson 14), and the queue is short at the throughput above. If the queue is used often, an admin raises `max_plots` |
| Reward race | Two members of a party finishing the last step in the same tick each get the reward once: the reward flag is per player and written before the grant |
| Metrics | Live plots, queue length and queue wait (histogram) on the metrics endpoint. Alert when the median wait is over 2 minutes for a day |

**Disconnect and restart.** A player who logs in inside the tutorial dimension is moved back to
their saved position with their saved inventory before anything else, and sees one card: **Resume
at step N** or **Not now**. A plot whose members are all offline is freed after 2 minutes. A crash
between the save and the swap is covered: the save is written before the swap, and the restore
runs whenever `saved_inventory` is present.

```mermaid
sequenceDiagram
  participant P as Player
  participant C as Welcome card or gate
  participant A as PlotAllocator
  participant S as TutorialSession
  participant W as Real world
  P->>C: Show me around
  C->>A: allocate(new_player)
  A-->>C: plot 3, pasted
  C->>S: start(player, plot 3)
  S->>S: write saved_inventory, then swap to the tour kit
  S->>P: teleport, step 0
  loop each step
    P->>S: game event (target, deliver, place)
    S-->>P: next objective, factory powers on
  end
  S->>P: reward (008), once
  S->>W: restore inventory, teleport home, start first_steps
  S->>A: free plot 3, re-paste later
```

### Ponder scenes and the rules page

[Ponder](https://www.curseforge.com/minecraft/mc-mods/ponder) is the scene library of Create
(hold `[W]` on an item). Arffornia registers its own scenes for the Space Elevator, the Crafter,
the Smelter and the stage band, with text from the Arffornia lang files. Tour steps open them with
the `scene` action, and the `first_steps` hint points to them. If Ponder cannot be used from the
Arffornia mod (checked in work item 6), the `scene` action opens GuideME `<GameScene>` pages.

The **rules page** is a static native screen, not a scene reel: six pictures, one line each,
readable in 30 seconds, pausable by nature. The same page is in the tutorial menu and in the guide.

### Guide, viewer and HUD

| Surface | Integration |
|---|---|
| GuideME (021) | A **Tutorials** page lists every tutorial with its command; a **Building** page for builders; the rules page. A tutorial's steps are generated into a page per tutorial, EN and FR. A `<TutorialLink id>` tag joins the subset only with a web renderer (021 rule) |
| Viewer (018, web embed) | `highlight` with `viewer_card` sends the milestone key in the embed session; the web viewer pulses that card and dims the others. A Website change, with a Playwright test |
| Viewer in a plot | The page asks the game `{"type": "tour"}` on every refresh and shows the plot's own progression: its target, what it delivered, its quantities and unlocks. What the team has done in its world never blocks a step |
| HUD tracker | Native panel next to the target line (`HudRenderHandler`, same corner setting): title, `step / total`, objective with an item icon, hint, the keys. Hidden while a screen is open, except screens a step names |
| HUD chip | The **Tutorial** chip of the first 30 minutes |
| Screens | The Space Elevator screen outlines what a step's widget id (`launch`, `build`) needs now |
| World | Highlighted blocks get an outline and a light beam, inside the plot, and on the team's Space Elevator in the real world |

### Making it impressive

- **The factory wakes up.** The plot holds the machines of the loading screen (007). Each
  `power_on` lights a group: belts move, lamps turn teal, smoke rises.
- **The launch.** The last step launches the rocket, the beam of the title
  screen, a short fanfare, the badge and the key dropping in.
- **Opening film.** About 32 s over the factory in six captioned shots, skipped with the jump key, played by itself once per player.
- **Little reading.** Pictures, highlights and ghost blocks carry the lesson; text confirms it.

### Localisation

- Every player text is a lang key in `en_us.json` and `fr_fr.json`, rendered per player
  (ADR 0014): `tutorial.arffornia.<id>.title`, `.<step>.objective`, `.<step>.hint`, `.<tip>.text`.
- Item and block names are never written in a text: they are components from the game's own lang
  files, so a French client shows Create's French name, and an icon sits next to each.
- A datapack tutorial written by an admin may carry `{"en": "...", "fr": "..."}` instead of a key
  (ADR 0014's free-text rule), English as fallback.
- Reading level B1 in both languages: short sentences, present tense, no idioms, no puns, no
  abbreviations. Budgets: objective at most 60 characters in English and 72 in French, hint at
  most 100. A test fails on longer strings.
- Anything said in chat is also on a card, the tracker or the tips log. Chat is never the only
  place a player learns something.
- A parity test fails on a key present in one language only.

Fixed terms, used the same everywhere (screens, tips, guide, website):

| English | French | Note |
|---|---|---|
| Space Elevator | Ascenseur spatial | always with its icon |
| milestone, shown as "goal" in the tutorials | jalon, shown as "objectif" in the tutorials | the viewer keeps "milestone" / "jalon" in its title; the tour says it once: "a goal (milestone)" |
| stage | étape | |
| stage band | barre d'étape | |
| Noyau module | module Noyau | a name, not translated |
| target, deliver, launch | cibler, livrer, lancer | the Space Elevator buttons |
| unlock | débloquer | |
| Crafter | Bloc de fabrication | the block's lang name |
| Smelter | Fonderie | the block's lang name |
| team | équipe | |
| tutorial gate | portail du tutoriel | |
| tips log | journal des astuces | |

### Telemetry

The goal is the funnel: where players leave. No chat, no positions, no free text.

| Event | Fields |
|---|---|
| `welcome_choice` | button, or closed |
| `tutorial_started` | tutorial, version, entry point (card, gate, chip, command, guide), party size |
| `tutorial_step_done` | tutorial, version, step, seconds, done or skipped (a step passed by `skip_if` counts as done, D10), compact mode |
| `tutorial_left` | tutorial, version, step, reason (leave, disconnect, skip tutorial) |
| `tutorial_completed` | tutorial, version, total seconds |
| `tip_shown`, `tip_category_changed` | tip id, category |

- **Server metrics:** counters and a duration histogram on the existing metrics endpoint
  (`metrics/ArfforniaMetrics.java`), labelled by tutorial, step and outcome, never by player.
- **Website events:** the same events with the player id through the outbox (ADR 0012), for the
  admin funnel page of 019: one bar per step, median time, skip rate. They are kept
  `tutorial.telemetry_retention_days` days (website config, default 365, D7), then deleted by a
  daily job. Aggregated metrics have no player id and are not affected.

### Authoring and testing a tutorial

An author with `arffornia.tutorial.author`:

1. Builds the plot in a creative world and saves it with `/tutorial admin template save <id>`.
2. Writes the JSON and the lang keys, then `/reload`.
3. Plays it, jumps with `/tutorial admin goto <id> <step>`.
4. Runs `/tutorial admin test <id>`: a fake player runs each step's `solution` and reports the
   first step that does not complete.

## Testing

| Layer | Test |
|---|---|
| Mods, unit | Schema load: a bad file is refused, the old one stays. State machine. Trigger matching and conditions. Reward granted once. Tip priority and rate limit |
| Mods, GameTest | Each shipped tutorial passes with its `solution` bot. Inventory saved and restored on leave, disconnect, and server stop between save and swap. A non-member cannot enter a plot. `max_plots` is respected; an offline plot frees after 2 minutes. A reset plot equals the template. The sandbox progression sends no website event. `first_steps` starts at the team's first undone step |
| Mods, data | Lang parity EN/FR, text budgets, no item name in a text, every step has a `solution` |
| Website | Viewer card highlight (Playwright). Funnel page from fixture events |
| E2E (004) | Screenshots of each step in EN and FR on the playtest server |
| People | Brian plays it once per batch. Then about ten new players, in pairs, watched without help, with at least one vanilla player and one non-native French speaker (research lesson 15) |

## Migration

None: no tutorial exists. On the first release every player, current ones included, sees the
welcome card once. Current players with a progression get no first-join kit.

## Persona review

The first draft went to five personas, each simulated by a separate agent that saw only the draft
and its persona. What they said and what changed:

| Persona | Main critique | Change |
|---|---|---|
| Modded veteran who wants to skip | "I know modpacks" led to a 90 s scene reel and turned tips off, the opposite of what a veteran needs: they know the mods, not Arffornia's rules. Distrusts the inventory swap | **Just the rules**: one readable page, nothing touched, tips stay on. The card says inventories are safe. Locked-recipe and Space Elevator tips are high priority, shown at once. Skip is instant |
| Vanilla friend invited by a mate | Joining the friend's team, the real goal, was a 20 s card. After the tour, nothing concrete to do in the real world. Jargon (FE, multiblock, hologram), keys named but not shown | **Join a friend** path with a team request and one teleport. `first_steps` world tutorial until the first real delivery. Plain words in every step, the key rendered in the line, the first Space Elevator in the first-join kit |
| Impatient player | Esc on the card lost the tour forever. Stages repeated the delivery, the teams card was pure reading, the reward came last. The gate asked a second question. After a disconnect, a plot stayed held | Esc leaves the tour `not_started` and a HUD chip for 30 minutes. Tour cut to 5 steps, about 4 minutes, the stage band moves on the first delivery. Straight teleport, no confirm. Every step is a checkpoint; on login, **Resume at step N** or **Not now**; offline plots free after 2 minutes |
| Non-native French speaker | Vanishing toasts, hints and skip on timers that punish slow readers, mixed EN and FR names, a partial glossary, "any key skips" | Toasts last 8 s and go to a tips log. Objective and hint show together from the start, skip has no timer. Item names come from the game's lang files. B1 reading level, full glossary, chat never the only channel, `Space` (shown) skips the arrival |
| Builder who doesn't care about tech | No path for builders, factory tips by default, a factory part as the reward | **I'm here to build**: builder tips on, factory tips off, the guide's building page. Tip categories. The reward is a badge and a crate key for everyone; the Space Elevator moved to the first-join kit |

Since the review, D3 removed the Space Elevator from the first-join kit: the tour's step 1 and
`first_steps` teach its recipe instead.

Not taken: a separate `builder` instanced tour (a guide page and tips cover it for now, D8), and
reward choice per path (one reward keeps it simple; nothing useful is held back).

## Decisions

Answered by Brian on 29 Nov 2026, D10 on 8 Dec 2026.

| # | Decision | Answer |
|---|---|---|
| D1 | Where the tour runs | **Private plots**, plus `first_steps` and the field guide in the real world. Several players play at once: one plot per session, 6 plots, a queue when all are busy (see **Concurrency**) |
| D2 | Does the tour complete anything in the real progression | **No.** Sandbox progression; the real first milestone stays a delivery (ADR 0017) |
| D3 | A Space Elevator in the first-join kit | **No.** The Space Elevator is a normal item with a shaped crafting-table recipe. The kit is food only. The tour (step 1), `first_steps` (steps 1 and 2) and a field guide tip teach the recipe |
| D4 | The tour reward | **A badge and one daily crate key** (`arffornia:streak`, 020), once per player. Badges are the achievements system of [024](024-achievements-and-badges.md): the **Liftoff!** achievement unlocks on `tutorial_completed` for `new_player` |
| D5 | Four buttons on the welcome card | **Yes**: tour, rules, join a friend, build |
| D6 | Players per plot, live plots | **4 players per plot, 6 plots** |
| D7 | How long we keep each player's tutorial records | **365 days, as a config value** (`tutorial.telemetry_retention_days`). In plain words: for each player, the website writes down which tutorial step they reached, how long each step took and where they quit. We use it only to find the steps where people give up, and fix them. Nothing about chat or positions is recorded. Brian chose 365 days instead of the proposed 90 because there are few players, so a year of data is needed to see a pattern. A line goes on the privacy page (012) |
| D8 | The next tutorials | **The base tutorial only**, for now. Others come later, and only if playtests show a need. The generic engine stays, so a later tutorial is a new file, not new code. The tutorials teach only what is specific to Arffornia, never vanilla basics |
| D9 | Is the Space Elevator recipe too costly for a first goal | **Part of a redesign, not a tutorial question.** The current Space Elevator and Builder block are relics of the first mod versions. They will be redesigned: recipes, how they are crafted, their features and specialities, to fit the art direction and be much better made. Agents may change them, change their recipes, or remove them as needed. The tutorials read the recipe at runtime, so the first-delivery cost is settled by that redesign (see **Follow-up**) |
| D10 | How a step passed by `skip_if` is reported in telemetry | **As done**, like any finished step (`tutorial_step_done` with outcome done, not skipped). Brian, 2026-12-08 |

### Future tutorials

Not planned. Listed so the engine keeps them possible.

| Id | When it would start | Teaches |
|---|---|---|
| `noyau_module` | Stage 1 reaches 80 % | How to build and deliver the Noyau module to open stage 2 |
| `builder` | If playtests ask for it | An instanced tour of claims and decoration workbenches |

### Follow-up: Space Elevator and Builder redesign

Proposed future spec, **Space Elevator and Builder redesign** (D9). Goals: rebuild both blocks to
fit the art direction, with new models, recipes, crafting path, features and specialities, and a
Space Elevator a new player can afford early enough that the first delivery comes soon after the
tour. Constraints: milestones are only validated by a Space Elevator delivery on a selected
milestone, with no advancement detection ([ADR 0017](../decisions/0017-milestones-complete-in-the-space-elevator.md));
one Space Elevator per team stays enough; the tutorials keep reading the recipe at runtime; the
Builder may be merged, changed or removed. Its first measure is the time from first join to first
delivery in playtests.

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Tutorial schema, registry and reload | Mods, docs | Schema in docs; bad file refused with path; unit tests | M |
| 2 | Engine: session, triggers, conditions, actions, player attachment | Mods | Unit tests and GameTests above | L |
| 3 | Tutorial dimension, plot allocator, inventory save and restore | Mods | GameTests for isolation, restore, budget, offline free | L |
| 4 | Commands, permissions, tutorial gate block | Mods, Provisioning | Commands of the table; LuckPerms nodes; gate at spawn | M |
| 5 | Client: welcome card, chip, tracker, highlights, camera, tutorial menu, tips log, key check | Mods | Screenshots EN/FR; keys rebindable; no clash with the pack's defaults | L |
| 6 | Ponder scenes for Arffornia blocks, rules page | Mods | Scenes play on hold `[W]` in EN and FR | M |
| 7 | The `new_player` plot template and file | Mods, Assets | Passes its `solution` bot; Brian plays it | M |
| 8 | `first_steps` and field guide tips, with categories | Mods | Each tip fires once; priority and categories hold; team skip-ahead | M |
| 9 | Join a friend: team request and one teleport | Mods | GameTest with FTB Teams: request, accept, teleport once | S |
| 10 | Viewer card highlight | Website | Playwright test | S |
| 11 | Telemetry: metrics, outbox events, funnel page | Mods, Website | Funnel from fixture events | M |
| 12 | Guide pages: Tutorials, Building, rules | Mods | Pages EN/FR | S |
