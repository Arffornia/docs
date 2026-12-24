# Game screens: art direction

| | |
|---|---|
| **Status** | Decided 2026-12-17: machine screens use direction A with B's glass tank gauge; the Space Elevator screen uses concept 1 "Portrait" with concept 2's numbered milestone ladder ([decision log](../decisions/log.md)). Open questions at the end |
| **Scope** | NeoForge 1.21.1 machine screens and the Space Elevator screen in Arffornia_Mods |
| **Mockups** | Arffornia_Assets `ingame-ui-mockup/screens-2026-12/` (untracked). Decided screens: `tools/decided.py`, output `out/decided/`. PNGs at GUI scale 3 |
| **Builds on** | PR Arffornia/Arffornia_Mods#240 (vanilla frame, process diagram, `MachineScreenLayout`, `client/screen/diagram/`) |
| **History** | Research, the three directions and the three elevator concepts are in the [appendix](#appendix-how-the-picks-were-made) |

Code references: `Arffornia_Mods` `origin/main` at `a7a8513` unless marked "PR #240"
(branch `feat/238-machine-schematic-screens`). Paths are relative to `src/main/java/fr/thegostsniperfr/arffornia/`.

!!! note "Space Elevator screen"
    The "Portrait" concept below was drawn for the old tower. The Elevator is now a rocket, and its screen is the launch
    post's. The machine screens are not concerned.

## Why

The owner rated the machine screens of 2026-12 at 2 to 5 out of 10 ("cheap, not modern, not impressive") and on
2026-12-16 asked for a new art direction from a review of the best mod GUIs. This page is the result. It keeps the
vanilla grammar: vanilla frame, side tabs on the left edge, input left, process in the middle, output right.

## Principles

1. Vanilla grammar first: grey panel, black notched outline, 18 px slots, vanilla bitmap font, player inventory at
   the bottom, furnace flame and arrow sprites. A player knows where to click before reading anything.
2. One hero: the process window. The machine is drawn at 1 texel per GUI px from vanilla block textures and
   animated from the craft progress. Everything else is quieter.
3. Steps are numbered on the drawing and on a stepper rail at the bottom of the window; only the current step
   shows its name. Blocked: the step turns red on the drawing and on the rail, the slot or gauge to act on gets a
   red frame, the title row says what to do in one short sentence.
4. Inputs left, outputs right, consumables (fuel, fluid, energy) next to the step that uses them.
5. Tabs on the left edge, 28 px apart as in PR #240 `MachineScreen` (`client/screen/MachineScreen.java:67-69`), open into flyouts: status, ports, upgrades,
   recipes.
6. No glow anywhere: no light halos, no blur, no alpha gradients. Also no ALL CAPS, no orange text on green, no
   hold-to interactions.
7. Numbers live in tooltips; the panel shows at most one status line.
8. Every label exists in FR and EN (see [Strings](#strings)), measured with the vanilla font, and fits at GUI
   scales 2 to 4.

## Machine screens

Direction A "vanilla schematic" with B's glass tank gauge. Not included: B's nameplate and material frame, C's
"ready" stamp (both open, see [Open questions](#open-questions)).

![Assembler blocked: the wax step and the honeycomb slot in red, the title says what is missing, the glass gauge empty](game-screens/machine-assembler-blocked.png)

*Assembler, blocked. FR "Manque : rayon de miel" / EN "Missing: honeycomb". The honeycomb slot shows a ghost
item in a red frame; step 3 is red on the drawing and on the rail; the glass gauge (wax) is empty.*

![Smelter working: step 4 active on the rail, the arrow filled to 55 percent, the tar gauge tooltip open](game-screens/machine-smelter-working.png)

*Smelter, working. FR "55 % · encore 4 s" / EN "55% · 4 s left". Step 4 "Coulée" / "Casting" is current; the
tooltip on the glass gauge reads FR "Goudron de bois, 1 200 / 4 000 mB, Sort par le port de fluide" / EN "Wood tar,
1,200 / 4,000 mB, Leaves through the fluid port".*

### Layout

The mockups are drawn 232 px wide to give the drawing room; the spec is the geometry of PR #240. Do not measure the PNGs.

| Element | Spec (GUI px, from the panel's top-left) | Source |
|---|---|---|
| Panel | **190 x 222** | PR #240 `machine/MachineScreenLayout.java:15-16` |
| Process window | 106 x 106 at (27, 19); the drawing is 104 x 90 inside the 1 px sunken edge, over the 14 px stepper band | `MachineScreenLayout.java:21-24`, PR #240 `client/screen/diagram/MachineDiagram.java:18-19` (`H = WINDOW_H - 2 - STEPPER_H`), `client/gui/MachineKit.java:29` |
| Progress arrow | right of the window at (133, 44), filled to the real percentage | `MachineScreenLayout.java:26-27` |
| Result slot | 26 px at (157, 39); overflow slot at x 147 under it, ghost of the product, tooltip "overflow" | `MachineScreenLayout.java:29-30, 37` |
| Glass tank gauge | 12 x 47 at (171, 78), right edge aligned with the result slot, bottom aligned with the window | `MachineScreenLayout.java:32-35` |
| Player inventory | centred, label at y 128, slots from y 140 | `MachineScreenLayout.java:17-19` |

Why 190: it is the width PR #240 already ships, it leaves 14 px of margin on each side of the 162 px inventory
instead of the 35 px empty gutters of the 232 px mockups (an evaluator blocker), and the gauge fits in the right
column under the outputs, so nothing needs the extra width. The cost is a smaller drawing: each `MachineDiagram`
is drawn for 104 x 90, not the mockups' 132 x 102.

Other blockers from the evaluations, all in scope: the arrow fills to the real percentage; waiting steps put their
fire out when the machine is blocked.

### Glass tank gauge

Taken from direction B; the only B element in the pick.

| Part | Spec |
|---|---|
| Size | 12 x 47 GUI px: 4 px cap, 39 px glass tube, 4 px cap |
| Caps | 14 px wide (1 px past the tube each side), fill in the family's cap colour ([palette](#family-palette)), 1 px outline at 50 % of that colour, 1 px lighter line (135 %) on the cap's second row |
| Tube | 1 px outline `#141416`, interior `#222428` |
| Fluid | fills from the bottom over the tube's inner 10 px, height = amount / capacity. Drawn with the fluid's still texture tinted by its client tint, as `FluidGauge.render` does today (PR #240 `client/screen/FluidGauge.java:19-40`). Top row of the fluid: a 1 px surface line at 150 % of the tint, so dark fluids (tar) read on the dark tube |
| Highlight | one opaque 1 px vertical line `#C8D2DC` at x + 2, from 2 px under the top cap to 2 px over the bottom cap, drawn over the fluid. No blur, no alpha ramp, no second line: this is the glass, not a glow |
| Ticks | quarter marks, 2 x 1 px `#C8C8C8` on the right inner edge, at 1/4, 1/2, 3/4 |
| Empty | tube interior only; if the recipe needs the fluid as an input, the gauge gets the red blocked frame of principle 3 (an empty output gauge, such as the Assembler's wax in the mockup, stays unframed) |
| Tooltip | line 1 fluid name (white), line 2 `amount / capacity mB` (grey), line 3 where it goes or comes from (blue, e.g. "Leaves through the fluid port"). Empty: "Empty" / "Vide" |
| Variants | one sprite, cap colour per family; no per-family glass. Energy keeps its own column (`gauge_energy`), not glass |

## Space Elevator screen

Concept 1 "Portrait" with concept 2's numbered ladder on the mast. No nameplate and no "ready" stamp (open).

![Elevator ready: every requirement green, Launch framed in green, the capsule at milestone 4 on the mast](game-screens/elevator-ready.png)

*Ready. Title FR "Objectif 4 sur 6" / EN "Goal 4 of 6"; caption FR "La capsule monte et livre l'objectif" / EN
"The capsule climbs and delivers the goal".*

![Elevator one item short: redstone 4 of 16 in red, Launch disabled, the missing stack outlined in the hotbar](game-screens/elevator-missing.png)

*One item short. Caption FR "Il manque 12 redstone" / EN "12 redstone missing"; the redstone stack in the
hotbar gets a 2 px outline.*

### Layout

| Zone | Spec |
|---|---|
| Left panel, 140 x 232 | Title "Stock de l'ascenseur" / "Elevator stock" with the etched rule; the 70 stock slots (7 x 10); `n cases sur 70` / `n of 70 slots`; "Dépose les objets ici" / "Drop items here". The only place items count |
| Right panel, 274 x 232, title row (y 6) | Left: **"Objectif N sur M"** / "Goal N of M". Right: the stage, "Étape 2" / "Stage 2". Etched rule under it (y 15-16) |
| Row under the title (y 20) | The milestone name, e.g. "Fonte de base" / "Basic smelting". Never in the title row |
| Requirements (y 32, 21 px apart, max 3) | Item sprite without a slot frame (not a drop target), name, `have / need` green when done or red, a check when done, a 136 x 4 bar |
| Unlocks (y 97) | `Débloque :` / `Unlocks:` with the first two items and `+N autres` / `+N more`; tooltips name them |
| Launch (y 116) | Vanilla button, 70 px; a green 1 px frame when every bar is full, disabled otherwise. One caption to its right: the ready line, or the single missing line. No other red text |
| Sky window, 92 x 208 at x 176, y 20 | `TowerPortrait`: the tower full height at 1 px = 1 GUI px from the in-game model (four splayed graphite legs, orange hazard feet, white bay, lattice mast, twelve hoops, two rotor rims, cream spire). Not a 3D render |
| Ladder, on the mast | See below |
| Player inventory | x 8, label y 140, slots from y 150; the stack that would finish the order gets a 2 px `#FFD640` outline |
| Tabs | Left edge as on the machine screens: goal, build site, guide |

Width: 32 px tabs + 140 + 2 + 274 = 448 px, wider than today's 320 x 208 screen
(`client/screen/SpaceElevatorScreen.java:52-53`). It fits the 480 x 270 canvas of a 1080p window at GUI scale 4,
not a 1280 x 720 window at scale 3 (426 px). See the open questions.

### Milestone ladder

| Rule | Spec |
|---|---|
| Chip | 11 x 11 GUI px, centred on the mast, 1 px outline, number centred in the vanilla font with shadow |
| States | done: fill `#328C32`, outline `#144614`, white number. Current: fill `#E87A26`, outline `#964616`, white number. Next: fill `#AAAAB0`, outline `#5A5A64`, number `#3C3C3C`, no shadow |
| Spacing | M chips spread evenly over the hooped part of the mast, from the lowest hoop up to just under the top hoop: 95 px in the 200 px tower. With 6 chips that is 19 px apart (8 px between chips) |
| Fewer milestones | M is the stage's count, not a constant: 3 milestones give 3 chips over the same height; the title reads "Objectif N sur M". One milestone: one chip at the lowest hoop |
| More than 8 | Not expected: 8 chips are 13 px apart (2 px gap). Above 8, show no chips and only the title "N sur M" |
| Capsule | The 7 x 11 pod sits 12 px left of the current chip; its window fills with the share of cargo delivered |
| Tooltip on a chip | The milestone name and "Fait" / "Done", "En cours" / "Current" or "À venir" / "Next" |

## Strings

FR is the source; EN must fit the same width (`arffornia:mc-ui-check`).

| Where | FR | EN |
|---|---|---|
| Machine status, blocked | Manque : rayon de miel | Missing: honeycomb |
| Machine status, working | 55 % · encore 4 s | 55% · 4 s left |
| Stepper, current step (Smelter) | Coulée | Casting |
| Gauge tooltip, line 3 | Sort par le port de fluide | Leaves through the fluid port |
| Gauge tooltip, empty | Vide | Empty |
| Elevator title | Objectif 4 sur 6 | Goal 4 of 6 |
| Elevator stage | Étape 2 | Stage 2 |
| Elevator stock title | Stock de l'ascenseur | Elevator stock |
| Stock count | 5 cases sur 70 | 5 of 70 slots |
| Stock hint | Dépose les objets ici | Drop items here |
| Unlocks | Débloque : … +3 autres | Unlocks: … +3 more |
| Launch | Lancer | Launch |
| Caption, ready | La capsule monte et livre l'objectif | The capsule climbs and delivers the goal |
| Caption, missing | Il manque 12 redstone | 12 redstone missing |

## Data sources

What each value reads today and how it reaches the client. "Not synced" rows are work for the implementer.

### Machine screen

| Value | Server source | How it reaches the client |
|---|---|---|
| Craft progress (arrow, step) | `RecipeProcessor` `progress` / `maxProgress` (`machine/RecipeProcessor.java:64-65, 166`) | Data slot `PROGRESS` in thousandths (`machine/MachineData.java:10`, filled at `machine/MachineBlockEntity.java:60`), sent by `addDataSlots` (`machine/MachineMenu.java:97`) |
| Status (running, no energy, output full, locked, ...) | `RecipeProcessor.status` (`RecipeProcessor.java:68, 119-123, 156-171`); values in `machine/MachineStatus.java:7` | Data slot `STATUS` (`MachineData.java:15`, `MachineBlockEntity.java:65`) |
| Fire left | firebox burn | Data slot `BURN` (`MachineData.java:17`, `MachineBlockEntity.java:66`) |
| Glass gauge: fluid, amount, capacity | the machine's tank (`menuTank()`) | Data slots `FLUID_AMOUNT`, `FLUID_CAPACITY`, `FLUID_ID` (`MachineData.java:19-21`, `MachineBlockEntity.java:67-69`). Amounts are shorts: above 32 767 mB they need the low/high split used for energy (`MachineData.java:32-41`) |
| Energy | `energy` storage | Data slots `ENERGY_LOW/HIGH`, `CAPACITY_LOW/HIGH` (`MachineData.java:11-14`) |
| Time left, drive (fire, shaft, cable) | recipe time | PR #240 adds data slots `TIME` and `DRIVE` (PR #240 `machine/MachineData.java:23-25`) |
| Step states (idle, active, done, blocked) | none: derived on the client | PR #240 `client/screen/diagram/ProcessDiagram.java:69-87` maps `PROGRESS` to the current phase and `STATUS` to a blocked step (`NO_ENERGY` blocks the fire step, `OUTPUT_FULL` / `NO_FLUID_PORT` the output step); `DiagramState.java:56-62` |
| Missing ingredient ("Manque : rayon de miel", red input slot, red wax step) | None on the server: with no matching recipe `find` returns null and `tick` returns before any status update (`RecipeProcessor.java:142-154`) | **Computed on the client** in PR #240: `RecipeHints.of` matches the input slots against the client's recipe manager (PR #240 `client/screen/RecipeHints.java:27-64`), refreshed each tick (`MachineScreen.java:204-210`). It drives the ghost item (`MachineScreen.java:362-375, 689-692`) and the red "Manque :" title (`MachineScreen.java:252-253, 809-811`). Still to do on the client: the red frame on the empty input slot (`drawBlocked`, `MachineScreen.java:832-860`, has no missing-input case) and the red step, from the diagram's step for that ingredient. Known gaps: `match` ignores counts and fluid ingredients (`RecipeHints.java:43-64`; the tank is synced, so both stay client-side). The one case the client cannot know: a machine with `RecipeSelection.SELECTED` (`machine/MachineType.java:18`), whose chosen recipe (`RecipeProcessor.java:89-104`, `MachineBlockEntity.java:276`) is not in the menu; `RecipeHints` guesses the first recipe by id instead. Sync the selected recipe id only when such a machine ships |

### Space Elevator screen

| Value | Server source | How it reaches the client |
|---|---|---|
| Current milestone (target) | `ProgressionSnapshot.currentMilestoneId()`, read on use (`block/spaceelevator/SpaceElevator.java:162-163`) | Not sent alone: the server fetches its details (next row) |
| Milestone name, stage number, requirements, unlocks | `ProgressionBackends.get().fetchMilestoneDetails(target, language)` (`SpaceElevator.java:170-179`), cached on the block entity (`block/entity/SpaceElevatorBlockEntity.java:83`); record `MilestoneDetails` (`api/dto/ArfforniaApiDtos.java:99-110`: `name`, `stageNumber`, `unlocks`, `requirements`) | Serialized as JSON into the menu's open buffer (`SpaceElevator.java:195-202`), read once in `SpaceElevatorMenu` (`screen/SpaceElevatorMenu.java:48-49, 65`). Not refreshed while the screen is open |
| Milestone completed | `Progressions...isCompleted(details.id())` (`SpaceElevator.java:176-177`) | Boolean in the same buffer (`SpaceElevatorMenu.java:66`) |
| Stock (70 slots) and `have` counts | `itemHandler` of 70 slots (`SpaceElevatorBlockEntity.java:80`) | Menu slots (`SpaceElevatorMenu.java:71-72`), live; the screen counts with `countItems` (`SpaceElevatorBlockEntity.java:155`) and enables Launch with `areRequirementsMet` (`SpaceElevatorBlockEntity.java:167`, `client/screen/SpaceElevatorScreen.java:146-147`) |
| Unlock icons | `details.unlocks()`, up to 8 | Display slots filled on the client (`SpaceElevatorMenu.java:93-95, 114-122`) |
| Ladder: N (position) and M (milestones in the stage) | **Not in `MilestoneDetails`.** The stage of each milestone is in the progression model (`progression/ProgressionModel.java:20`, `Rule.stage`); done and total per stage exist in the website's `StageState(number, open, done, total, threshold)` (`ArfforniaApiDtos.java:130`), which the client reads only on the title screen (`client/screen/title/StageProgress.java:8-17`). The client's synced state has the open stage and completed ids, not the stage's total (`network/ClientboundProgressionStatePacket.java:28-34`) | **Must be synced.** Compute on the server at open (milestones of `details.stageNumber()` from the model, completed ones from the snapshot) and write `N`, `M` and the per-chip names into the open buffer next to the details JSON. Stages are graphs, not lines: N = completed in the stage + 1, chips ordered by completion then by model order |
| Ladder with no stage | Tutorial sandbox (`SpaceElevator.java:186-193`, no progression model), `stageNumber` null (`ArfforniaApiDtos.java:105`) or no target (`SpaceElevator.java:164-166`): the ladder is hidden and the title reads the milestone name only |

## Texture kit

All sprites are 1 px = 1 GUI px, drawn on the vanilla 4 px border nine-slice (`demo_background.png` today).

| Sprite | Size | Nine-slice | Notes |
|---|---|---|---|
| `frame` | any, min 16x16 | 4 px | Vanilla panel |
| `window` | any | 1 px | Sunken (dark top-left, white bottom-right), fill `#373737`. Holds the drawing |
| `scene_<machine>` | 104x104 | no | Backdrop (the family's scene wall), flat dark 14 px band for the stepper, parts drawn in code; molten metal uses the lava texture tinted per metal, never a flat fill |
| `slot`, `slot_big` | 18, 26 | no | Vanilla `container/slot`; the 26 px result slot of the crafting table |
| `slot_ghost` | 18 | no | Item at 30 % over the slot fill: the missing input, or the overflow output slot |
| `slot_role_<in,out,energy,upgrade>` | 20 | no | 1 px outline in the role colour, only where a slot has a role a player could confuse |
| `tab`, `tab_open` | 32x28 (24 px hit box) | no | Vanilla `advancements/tab_left_*` sprites, as PR #240 `MachineScreen` uses (`MachineScreen.java:84-87`) |
| `flyout` | any | 4 px | Same as `frame`; overlaps the world, never the player inventory |
| `chip_<idle,active,done,blocked>` | 10x11 | no | Step chips on the drawing's margin with a 1 px leader to their part |
| `stepper_rail` | 1 px line | no | Chips 14 px apart; the current chip opens into a pill with the step name |
| `gauge_glass_cap` | 14x4 | no | Grey cap tinted per family at runtime; the tube, fluid, highlight and ticks are drawn in code ([spec](#glass-tank-gauge)) |
| `gauge_energy` | 12x47 | 1 px | Sunken dark red, fill in 3 px rungs |
| `ladder_chip_<done,current,next>` | 11x11 | no | Elevator milestone ladder |
| `tower_portrait` | about 64x200 | no | Hand-cleaned export of the generator's tower |

## Family palette

| Family | Machines | Gauge caps | Scene wall | Ink | Accent |
|---|---|---|---|---|---|
| Heat | Smelter, Alloy Furnace kilns | `#78787E` iron | `stone_bricks` 42 % | `#40322C` | `#964632` |
| Workshop | Assembler, Constructor | `#78787E` iron | `spruce_planks` 42 % | `#3C3024` | `#785632` |
| Electric | tier 2+ FE machines | `#B86E50` copper | `polished_deepslate` 62 % | `#2C343E` | `#3C64A0` |
| Space | Space Elevator | `#3C508C` lapis | sky bands | `#283046` | `#3250A0` |

Roles: input `#3C6EC8`, output `#E08A2C`, energy `#C83228`, upgrade `#3C6EC8` chevrons, done `#3C783C`, blocked
`#B22222` frame with `#FF5555` inner line.

Multiblock ports cannot change role: each port block (`PortKind`) has one mode, and each face is that mode or off
(`SideConfig` per part, toggled per face with the Wrench). The gear tab opens a Ports panel, one row per port
(kind, position) with its on/off, not a role picker per face.

## Widgets

Paths below are on PR #240 (tip `7560be2`): `MachineKit` is `client/gui/MachineKit.java`, `MachineScreen` is
`client/screen/MachineScreen.java`.

| Widget | Exists | Work |
|---|---|---|
| `VanillaGui.panel`, `slot`, flame, arrow | in PR #240; arrow fills to the real progress (`MachineScreen.java:711`) | none |
| `MachineDiagram` per machine, `StepState` | in PR #240 | draw into the 104 x 90 area with a backdrop; red step for a missing ingredient |
| Process window | in PR #240, `MachineKit.processWindow` (`MachineKit.java:72`) | none |
| Stepper rail | in PR #240, `MachineKit.stepper` (`MachineKit.java:130-167`, drawn at `MachineScreen.java:739`) | none |
| Big slot, ghost item | in PR #240, `MachineKit.bigSlot`, `ghostItem` (`MachineKit.java:169, 179`; `MachineScreen.java:684, 691`) | none |
| Glass gauge | in PR #240, `MachineKit.glassGauge` with caps in the family colour (`MachineKit.java:207-233`), tooltip (`MachineScreen.java:301-305`) | check against [the spec](#glass-tank-gauge) |
| Energy gauge | in PR #240, `MachineKit.energyGauge` (`MachineKit.java:188`) | none |
| Side tabs and flyouts | in PR #240: one flyout at a time, JEI exclusion areas (`MachineScreen.java:180-190, 534-568`) | none |
| Ports panel | in PR #240: `renderPorts` (`MachineScreen.java:592`), rows from `MachinePorts` (`multiblock/MachinePorts.java:23-36`), toggled by `ServerboundTogglePortPacket` (`network/ServerboundTogglePortPacket.java:18-27`) | none |
| Missing input | in PR #240 on the client, `RecipeHints` (see [Data sources](#machine-screen)) | red frame on the empty input slot; counts and fluid ingredients |
| Nameplate (B), ready stamp (C) | in PR #240 on every machine screen: `MachineKit.plaque` (`MachineKit.java:317-342`, drawn at `MachineScreen.java:764`), `MachineKit.readyStamp` (`MachineKit.java:345-357`, drawn at `MachineScreen.java:734`) | **remove or config-gate both**: the 2026-12-17 pick leaves them out, they are [open questions](#open-questions). Without the plaque the title is the vanilla label |
| `TowerPortrait`, `MilestoneLadder` | no | sprite plus chips and capsule in code |
| Elevator ladder sync | no | N, M and chip names in the menu's open buffer |
| `UpgradePanel` | no | later, when upgrades exist |

Dropped: B's `MaterialFrame` and corner plates, C's `ModelView` (block model rendering in the GUI).

## Cost

Rough effort, one developer, on top of PR #240.

| Work | Effort | Status |
|---|---|---|
| Remove or config-gate the plaque and the ready stamp, vanilla title label | 0.5 day | in scope |
| Fit each `MachineDiagram` to 104 x 90 with a backdrop; check the glass gauge against the spec | 1 day | in scope |
| Missing input: red frame on the empty slot, red step, counts and fluid ingredients in `RecipeHints` | 1 day | in scope |
| Space Elevator: `TowerPortrait`, ladder, layout, missing caption | 2 days | in scope |
| Space Elevator: N / M / chip names in the open buffer | 0.5 day | in scope |
| Per new machine: its `MachineDiagram` drawing and step states | about 1 day each | in scope |
| Selected-recipe sync for `RecipeSelection.SELECTED` machines | 0.5 day | when such a machine ships |
| Keep B's nameplate per family | 0 (in PR #240) | open, if kept |
| Keep C's "ready" stamp | 0 (in PR #240) | open, if kept |

Total in scope: about 5 days plus 1 day per new machine, down from about 9 to 11 before counting what PR #240 ships.

## Open questions

| Question | Recommendation |
|---|---|
| **Open, for Brian.** Add B's nameplate (name on a strip of the family material) to the A screens? | No for machine screens: A's title row is calmer. Possible for the elevator stock and goal titles |
| **Open, for Brian.** C's "Prêt" / "Ready" stamp when the elevator is ready? | No: the full green bars, the green Launch frame and the ready caption already say it |
| **Open, for Brian.** Previews of the custom in-game screens in the website and launcher art direction (owner ask, 2026-12-17): which screens, and where? | The Smelter, the Assembler and the Space Elevator from this page, on the website guide pages and in the launcher news, rendered from `tools/decided.py` so they never drift from the spec |
| **Open, for the developer.** The elevator screen is 448 px wide: it does not fit a 1280 x 720 window at GUI scale 3. | Take screenshots at 1280 x 720 scale 3 and 1080p scale 4 first; if it does not fit, narrow the requirement column (168 px) before the sky window |

## Appendix: how the picks were made

### What the best mod GUIs do

Sources: Mekanism 10, Oritech, Thermal, Modern Industrialization, GregTech CEu Modern, AE2, Immersive Engineering,
Tinkers' Construct, Sophisticated Storage, Create 6 (stock keeper, factory gauge), vanilla furnace, brewing stand,
smithing table. Details per mod in Arffornia_Assets `ingame-ui-mockup/references-2026-12/patterns.md` and
`sources.md` (local only, not committed: third-party images).

| Pattern | Who does it best | What we take |
|---|---|---|
| Same bevel grammar everywhere | AE2, IE, GTM, Create: they change the hue or material, never the 1 px light top-left / dark bottom-right bevel and the notched black outline | Every Arffornia widget keeps the vanilla bevel; only fills change |
| Name tab above the frame | Oritech: the machine's block icon and name on a tab over the top edge | Block icon in the title row |
| Colour = function on tabs and slots | Mekanism, Thermal: tab border colour per function; slot outlines per role | Role colours on port lists and slot edges only, never alone |
| Flyout panels | Thermal, Mekanism, Sophisticated: a tab opens a panel that overlaps the world, one at a time | Status, ports, upgrades, recipes as flyouts on the left; JEI keeps the right |
| Gauges with numbers in the tooltip | Mekanism, Oritech, Tinkers melter: graduated tanks, banded energy column, amount and rate on hover | Glass tank gauge with quarter ticks; energy column in 3 px rungs |
| Ghost items | Smithing table, Thermal, Mekanism assemblicator | An empty slot the recipe needs shows its item at 30 % |
| Process art tied to the recipe | MI, AE2 inscriber, brewing stand | The machine itself, drawn and animated from the craft progress |
| Material per machine family | GTM bronze for steam, steel for HV; IE riveted steel; Create wood, brass, paper | Family colour on the gauge caps and the scene wall only |
| Calm density | Oritech and Mekanism show 3 to 5 numbers; the rest is in tooltips and flyouts | At most one status line |

What none of them do, and what Arffornia can own: show the machine's real steps at the quality of a mod that draws
its GUI as a set piece.

### Machine directions

The letters A, B and C name the three 2026-12-16 treatments of the vanilla grammar; they are the letters used by
the decision log rows of 2026-12-17. Mockups: `tools/screens.py`, output `out/a`, `out/b`, `out/c`.

| Direction | Idea | Round 1 | Round 2 | Round 3 |
|---|---|---|---|---|
| A, vanilla schematic | Vanilla panel, block icon and etched rule under the title, a drawn process window as the hero | 6 | 6 | 6.5 |
| B, family materials | A plus a nameplate on a strip of the family material and a glass gauge; corner plates | 5.5 | 6.5 | 6 |
| C, block diorama | Isometric scene built from vanilla block textures, callouts on leaders | 5 | 5.5 | 5 |

Scores from the independent `arffornia:ux-evaluator` (screenshots, goals and six reference shots only). No
direction reached 8 in three rounds; the loop stopped as the brief requires. C was dropped: its block texels are
smaller than GUI pixels and it needs a model renderer.

![Direction A, Assembler blocked](game-screens/history-direction-a.png)

*Direction A, Assembler blocked (round 3).*

![Direction B, Assembler blocked, with the nameplate, corner plates and glass gauge](game-screens/history-direction-b.png)

*Direction B: nameplate, material corner plates, glass gauge.*

![Direction C, Assembler blocked, as an isometric block diorama](game-screens/history-direction-c.png)

*Direction C: isometric block diorama.*

### Space Elevator concepts

The first elevator mockup drew the tower as a stack of iron and copper blocks; the owner rejected it on 2026-12-16
("I don't understand what you're trying to represent ... very ugly / cheap"). Round 2 drew the real model. Mockups:
`tools/screens_elev.py`, tower art `tools/elevator_art.py`, output `out/elev`, each concept ready and one item
short. They used B's nameplate and C's stamp; the pick drops both.

| Concept | Idea | Round 1 | Round 2 | Tower recognized |
|---|---|---|---|---|
| 1, Portrait | The tower full height in a sky window; the capsule in its bay; when ready, a dotted path to the top | 6 | 7 | yes |
| 2, Rail | The stage's milestones as numbered stops up the mast; the capsule at the current one; Delivered / Missing table | 5 | 6 | yes |
| 3, Capsule | Small tower, the capsule up close with one cargo bay per item | 4 | 5 | partly |

![Concept 1, Portrait, one item short](game-screens/history-elevator-1-portrait.png)

*Concept 1 "Portrait", one item short.*

![Concept 2, Rail, one item short](game-screens/history-elevator-2-rail.png)

*Concept 2 "Rail": the numbered stops the pick moves onto the portrait's mast.*

![Concept 3, Capsule, one item short](game-screens/history-elevator-3-capsule.png)

*Concept 3 "Capsule".*
