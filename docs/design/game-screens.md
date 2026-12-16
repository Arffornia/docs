# Game screens: art direction

| | |
|---|---|
| **Status** | Decided 2026-12-17: machine screens use direction A with B's glass tank gauge; the Space Elevator screen uses concept 1 "Portrait" with concept 2's numbered ladder 1 to 6 ([decision log](../decisions/log.md)). Open questions at the end |
| **Scope** | NeoForge 1.21.1 machine screens and the Space Elevator screens in Arffornia_Mods |
| **Mockups** | Arffornia_Assets `ingame-ui-mockup/screens-2026-12/` (generator `tools/screens.py`, PNGs at GUI scale 3) |
| **References** | Arffornia_Assets `ingame-ui-mockup/references-2026-12/` (local only, not committed: third-party images), `patterns.md`, `sources.md` |
| **Builds on** | PR Arffornia/Arffornia_Mods#240 (vanilla frame + process diagram, `VanillaGui`, `client/screen/diagram/`) |

## Why

The owner rated the current machine screens 2 to 5 out of 10: "cheap, not modern, not impressive", and on
2026-12-16 asked for a new art direction from a state-of-the-art review of mod GUIs (decision log; that row
supersedes direction C "Schéma vanilla"). This page is that direction. It keeps the vanilla grammar the owner liked
in C: vanilla frame, side tabs on the left edge where `MachineScreen` puts them today, input left, process in the
middle, output right. It says how to make that frame rich and alive without leaving Minecraft.

## What the best mod GUIs do

Sources: Mekanism 10, Oritech, Thermal, Modern Industrialization, GregTech CEu Modern, AE2, Immersive Engineering,
Tinkers' Construct, Sophisticated Storage, Create 6 (stock keeper, factory gauge), vanilla furnace, brewing stand,
smithing table. Details per mod in `references-2026-12/patterns.md`.

| Pattern | Who does it best | What we take |
|---|---|---|
| Same bevel grammar everywhere | AE2, IE, GTM, Create: they change the hue or material, never the 1 px light top-left / dark bottom-right bevel and the notched black outline | Every Arffornia widget keeps the vanilla bevel; only fills change |
| Name tab above the frame | Oritech: the machine's block icon and name on a tab over the top edge | Nameplate in the title row (direction B), block icon tab optional |
| Colour = function on tabs and slots | Mekanism, Thermal: tab border colour per function; slot outlines per role (input, output, energy) | Blue input, orange output, red energy, used on port lists and slot edges only, never alone (always with a word or icon) |
| Flyout panels | Thermal, Mekanism, Sophisticated: a tab opens a panel that overlaps the world, one at a time | Status, ports, upgrades, recipes open as flyouts on the left; JEI keeps the right |
| Gauges with numbers in the tooltip | Mekanism, Oritech, Tinkers melter: tall graduated tanks, banded energy column, amount and rate on hover | Fluid gauge with quarter ticks; energy column in 3 px rungs; tooltip: name, amount / capacity, port side |
| Ghost items | Smithing table, Thermal, Mekanism assemblicator | An empty slot the recipe needs shows its item at 30 % |
| Process art tied to the recipe | MI (one progress strip per process), AE2 inscriber (the recipe drawn as a flow), brewing stand | The machine itself, drawn and animated from the craft progress |
| Material per machine family | GTM bronze for steam, steel for HV; IE riveted steel; Create wood, brass, paper | A family palette (below) |
| Calm density | Oritech and Mekanism show 3 to 5 numbers; the rest is in tooltips and flyouts | At most one status line in the title row; numbers in tooltips |

What none of them do, and what Arffornia can own: show the machine's real steps (the 2026-12-16 ask) at the quality
of a mod that draws its GUI as a set piece.

## Principles

1. Vanilla grammar first: grey panel, black notched outline, 18 px slots, vanilla bitmap font, player inventory at
   the bottom, furnace flame and arrow sprites. A player knows where to click before reading anything.
2. One hero: the process window. The machine is drawn in the middle at 1 texel per GUI px, from vanilla block
   textures, animated from the craft progress. Everything else is quieter.
3. Steps are numbered on the drawing and on a stepper rail at the bottom of the window; only the current step
   shows its name. Blocked: the step turns red on the drawing and on the rail, the slot or gauge to act on gets a red
   frame and a "!" badge, the title row says what to do in one short sentence.
4. Inputs left, outputs right, consumables (fuel, fluid, energy) next to the step that uses them.
5. Tabs on the left edge, 28 px apart as in `MachineScreen` today, open into flyouts. Status, ports, upgrades, recipes.
6. No glow, no light halos, no ALL CAPS, no orange text on green, no hold-to interactions.
7. Numbers live in tooltips; the panel shows at most one status line.
8. Every label is measured in FR and EN with the vanilla font and fits at GUI scales 2 to 4.

## Directions

The letters below are new: they name three treatments of the vanilla grammar, not the letters of the 2026-12-16
log rows.

Mockups: `Arffornia_Assets/ingame-ui-mockup/screens-2026-12/` (generator `tools/screens.py`, untracked). Four
screens per direction: Smelter (working), Assembler (blocked on honeycomb), electric alloy furnace with the Ports
panel open, Space Elevator (ready to launch).

| Direction | Idea | Round 1 | Round 2 | Round 3 |
|---|---|---|---|---|
| A, vanilla schematic | Vanilla panel, block icon and etched rule under the title, a drawn process window as the hero | 6 | 6 | 6.5 |
| B, family materials | A plus a nameplate on a strip of the family material and a glass gauge; corner plates | 5.5 | 6.5 | 6 |
| C, block diorama | Isometric scene built from vanilla block textures, callouts on leaders | 5 | 5.5 | 5 |

Scores come from the independent `arffornia:ux-evaluator` (screenshots, goals and six reference shots only). No
direction reached 8 in three rounds; the loop stopped as the brief requires.

**Decided 2026-12-17: A as the base, with B's glass tank gauge.** The rest of the earlier recommendation (B's
nameplate, C's "ready" stamp) is not part of the pick; see the open questions. Known blockers for 8, all cheap:

- The progress arrow must fill to the real percentage.
- The panel is 230 px wide for a 162 px inventory: cut it to about 190 px, or put the gauge and legend in the gutters.
- Right column: the overflow slot sits under the result slot on the same centre, with a marker that says "overflow".
- Waiting steps put their fire out when the machine is blocked.
- C breaks the pixel grid (block texels smaller than GUI pixels) and needs a model renderer; drop it.

Multiblock ports cannot change role: each port block (`PortKind`) has one mode, and each of its faces is either that
mode or off (`SideConfig` per part, toggled per face with the Wrench). The gear tab therefore opens a Ports panel,
one row per port (kind, position) with its on/off, not a Mekanism-style role picker per face. The mockup shows one
toggle per port; a port with mixed faces shows "partly off" and the toggle acts on the face the port exposes outside
the structure.

## Space Elevator screen

The first elevator mockup drew the tower as a stack of iron and copper blocks; the owner rejected it on
2026-12-16 ("I don't understand what you're trying to represent ... very ugly / cheap"). Round 2 draws the real
model and states what the screen must make obvious at a glance: what is asked, what is in the stock, what is
missing, and what Launch does.

Mockups: `Arffornia_Assets/ingame-ui-mockup/screens-2026-12/` (generator `tools/screens_elev.py`, tower art
`tools/elevator_art.py`, untracked), each concept ready and one item short. Scores from a fresh
`arffornia:ux-evaluator` per round (screenshots, the screen goal, the owner's quote, one in-game shot of the tower).

| Concept | Idea | Round 1 | Round 2 | Tower recognized |
|---|---|---|---|---|
| 1, Portrait | The tower full height in a sky window on the right; the capsule in its bay; when ready, a dotted path to the top | 6 | 7 | yes |
| 2, Rail | The stage's milestones as numbered stops up the mast; the capsule sits at the current one; Delivered / Missing table | 5 | 6 | yes |
| 3, Capsule | Small tower, the capsule up close with one cargo bay per item filling as delivered | 4 | 5 | partly |

**Decided 2026-12-17: concept 1 "Portrait", with concept 2's numbered ladder.** The stage's milestones are numbered
stops 1 to 6 up the mast of the portrait; the capsule sits at the current one, and the title reads "Objectif N sur 6"
with concept 2's Delivered / Missing wording.

- Left: the elevator stock (70 slots, `n cases sur 70`, "Dépose les objets ici"): the only place items count.
- Right, top: the milestone name in the title row, stage on the right (B's nameplate only if the owner adds it). One row per requirement (max 3): item
  sprite without a slot frame (it is not a drop target), name, `have / need` green when done or red, a 4 px bar.
- `Débloque :` with the first two unlocks and `+N autres`; tooltips name them.
- Launch: vanilla button with a green 1 px frame when every bar is full (C's "Prêt" stamp only if the owner adds it); disabled
  otherwise. Next to it one caption: "La capsule monte et livre l'objectif", or the single missing message
  "Il manque 12 redstone". No other red text; the matching stack in the player's inventory gets a 2 px outline.
- Right column: `TowerPortrait`, 92x208 sunken sky window, the tower as pixel art at 1 px = 1 GUI px, drawn
  from the in-game model (four splayed graphite legs with orange hazard feet, white bay with orange header and
  violet field, lattice mast, twelve hoops in violet and cyan, two wide rotor rims, cream spire). The capsule
  sits in the bay; its window fills with the cargo. Not a 3D render: same pixel grid as the GUI. The ladder: six
  numbered chips on the mast at even heights, done ones green, the current one with the capsule beside it.
- Tabs on the left edge like the machine screens (goal, build site, guide), which answers the open question.

Cost: `TowerPortrait` sprite (one hand-cleaned 64x200 texture exported from the generator, plus the capsule and
the path as code) about 1 day; the screen layout and the missing caption about 1 day on top of the existing
`SpaceElevatorScreen`. The Noyau module bar of spec 025 is not in this layout yet.

## Texture kit

All sprites are 1 px = 1 GUI px, drawn on the vanilla 4 px border nine-slice (`demo_background.png` today).

| Sprite | Size | Nine-slice | Notes |
|---|---|---|---|
| `frame` | any, min 16x16 | 4 px | Vanilla panel. Direction B adds 10x10 riveted corner plates in the family material; the border stays vanilla |
| `window` | any | 1 px | Sunken (dark top-left, white bottom-right), fill `#373737`. Holds the scene |
| `scene_<machine>` | 132x102 | no | Backdrop (the family's scene wall from the palette below), flat dark 14 px band for the stepper, parts drawn in code; molten metal uses the lava texture (tinted per metal), never a flat fill |
| `slot`, `slot_big` | 18, 26 | no | Vanilla `container/slot`; the 26 px result slot of the crafting table |
| `slot_ghost` | 18 | no | Item rendered at 30 % over the slot fill: the missing input, or the overflow output slot |
| `slot_role_<in,out,energy,upgrade>` | 20 | no | 1 px outline in the role colour, only where a slot has a role a player could confuse |
| `tab`, `tab_open` | 32x28 (24 px hit box) | no | Vanilla `advancements/tab_left_*` sprites, as `MachineScreen` uses today; open tab joins the panel |
| `flyout` | any | 4 px | Same as `frame`; overlaps the world, never the player inventory |
| `chip_<idle,active,done,blocked>` | 10x11 | no | Step number chips, placed in the scene margin with a 1 px leader to their part; never over the drawing |
| `stepper_rail` | 1 px line | no | Chips 14 px apart; the current chip opens into a pill with the step name |
| `gauge_fluid` | 14x92 | 1 px | Sunken, quarter ticks, lighter 1 px surface line so dark fluids read |
| `gauge_energy` | 14x92 | 1 px | Sunken dark red, fill in 3 px rungs |
| `badge_warn` | 10x11 | no | Red "!" badge for the stuck spot |
| `nameplate` | text + 14 | 3 px | Direction B: light plate with two rivets on a strip of the family material; status text on the same baseline |

## Family palette

| Family | Machines | Frame (direction B) | Scene wall | Field | Ink | Accent |
|---|---|---|---|---|---|---|
| Heat | Smelter, Alloy Furnace kilns | `bricks`, iron corner plates | `stone_bricks` 42 % | `#CBC4BA` | `#40322C` | `#964632` |
| Workshop | Assembler, Constructor | `spruce_planks`, iron plates | `spruce_planks` 42 % | `#CDC6BA` | `#3C3024` | `#785632` |
| Electric | tier 2+ FE machines | `iron_block` 86 %, copper plates | `polished_deepslate` 62 % | `#C4C9CE` | `#2C343E` | `#3C64A0` |
| Space | Space Elevator | `quartz_block_side`, lapis plates | sky bands | `#C8CED8` | `#283046` | `#3250A0` |

Roles (all directions): input `#3C6EC8`, output `#E08A2C`, energy `#C83228`, upgrade `#3C6EC8` chevrons, done
`#3C783C`, blocked `#B22222` frame with `#FF5555` inner line.

## Widgets

| Widget | Exists (PR #240) | Work |
|---|---|---|
| `VanillaGui.panel`, `slot`, flame, arrow | yes | none |
| `MachineDiagram` per machine, `StepState` | yes | draw into a window with a backdrop; add the stepper |
| `ProcessWindow` (inset + backdrop + floor) | no | new, small |
| `StepperRail` | no | new, small |
| `BigSlot`, `GhostSlot` | no | new, small (slot positions stay in `MachineScreenLayout`) |
| `FluidGauge` | yes (`client/screen/FluidGauge`) | ticks, surface line, tooltip with port side |
| `EnergyGauge` | no | new, small |
| `SideTab` + `Flyout` | tabs yes, flyouts no | new: one flyout at a time, JEI exclusion area |
| `PortsPanel` | no | new: lists the machine's ports from `PortKind`. Needs `SideConfig` synced to the client (today `getUpdateTag` sends only `original` and `master`) and a serverbound toggle packet that calls `cycleSide` |
| `UpgradePanel` | no | later, when upgrades exist |
| Direction B only: `MaterialFrame`, `Nameplate`, `GlassGauge` | no | new textures per family |
| Direction C only: `ModelView` (renders the multiblock's blocks in the GUI) | no | new: block model rendering in a scissored, lit-flat viewport, callouts |

## Cost

Builds on PR #240 (`VanillaGui`, `MachineDiagram` per machine, `StepState`, `FluidGauge`). Rough effort for the
recommended mix, one developer:

| Work | Effort |
|---|---|
| `ProcessWindow`, `StepperRail`, `BigSlot`, `GhostSlot`, `EnergyGauge`, filled progress arrow | 2 to 3 days |
| `SideTab` flyouts (one open at a time, JEI exclusion area) and `PortsPanel` (sync + validated toggle packet) | 3 to 4 days |
| `Nameplate` and `GlassGauge` sprites per family (heat, workshop, electric, space) | 1 day |
| Space Elevator: tower portrait, ready stamp, launch caption, stock line (see Space Elevator screen) | 2 days |
| Per new machine: its `MachineDiagram` drawing and step states | about 1 day each |
| Direction C `ModelView` (not recommended) | 4 to 6 extra days |

## Open questions

| Question | Recommendation |
|---|---|
| **Open, for Brian.** Add B's nameplate (milestone or machine name on a strip of the family material) to the A screens? | No for machine screens: A's title row is calmer. Yes for the Space Elevator, where the milestone name is the main message |
| **Open, for Brian.** C's "Prêt" stamp on the drawing when a machine or the elevator is ready? | Yes on the elevator only: one clear "ready" signal next to Launch |
| **Open, for Brian.** Previews of the custom in-game screens in the website and launcher art direction (owner ask, 2026-12-17): which screens, and where? | Show the Smelter, the Assembler and the Space Elevator as static mockups on the website guide pages and in the launcher's news, rendered from the same generator so they never drift from the game |
