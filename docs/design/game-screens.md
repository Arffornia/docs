# Game screens: art direction (draft)

| | |
|---|---|
| **Status** | Draft, waiting for the owner's pick (2026-12-16) |
| **Scope** | NeoForge 1.21.1 machine screens and the Space Elevator screens in Arffornia_Mods |
| **Mockups** | Arffornia_Assets `ingame-ui-mockup/screens-2026-12/` (generator `tools/screens.py`, PNGs at GUI scale 3) |
| **References** | Arffornia_Assets `ingame-ui-mockup/references-2026-12/` (local only, not committed: third-party images), `patterns.md`, `sources.md` |
| **Builds on** | PR Arffornia/Arffornia_Mods#240 (vanilla frame + process diagram, `VanillaGui`, `client/screen/diagram/`) |

## Why

The owner rated the current machine screens 2 to 5 out of 10: "cheap, not modern, not impressive". The
2026-12-16 ruling stands (decisions log: direction C "Schéma vanilla" chosen): game screens use the vanilla frame,
side tabs, input left, process in the middle, output right. Tabs stay on the left edge, where `MachineScreen` puts
them today. This page says how to make that frame rich and alive without leaving Minecraft.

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

The letters below are new: they name three treatments inside the chosen "Schéma vanilla" direction, not the
letters of the 2026-12-16 log row. Nothing here reopens that decision.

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

Recommendation: A as the base, B's nameplate and glass gauge without the corner plates, C's "ready" stamp. Known
blockers for 8, all cheap:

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
| Space Elevator: ready stamp, launch button state, stock count line | 1 day |
| Per new machine: its `MachineDiagram` drawing and step states | about 1 day each |
| Direction C `ModelView` (not recommended) | 4 to 6 extra days |

## Open questions

- Which direction (owner).
- Space Elevator: keep top tabs (Objectif, Chantier) or move them to the left edge like machines.
