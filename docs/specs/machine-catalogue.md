# Machine catalogue · Few shared Arffornia machines for every mod category

| | |
|---|---|
| **Status** | Proposed. Agent design from the owner's vision of 2026-12-16. Spec number assigned at merge (other specs of the same burst are in flight) |
| **Milestone** | M3 · Gameplay foundations; board 4, Jalon Bêta 2 (the playable slice) |
| **Repos** | docs (this catalogue, [`machines.json`](machine-catalogue/machines.json), generator lints), Arffornia_Mods (machines, recipes), Arffornia_Assets (process sheets, models), Arffornia_Website (category display) |
| **Related** | [002](002-machine-framework.md) framework · [003](003-machine-tier-plan.md) (its machine list is superseded here) · [017](017-progression-model/spec.md), [design rules](017-progression-model/design-rules.md), [personas](017-progression-model/personas-and-playthroughs.md), [`mod-tags.json`](017-progression-model/mod-tags.json) · [022](022-spectacular-multiblocks.md) · [026](026-noyau-stage-1.md) · [028](028-first-arffornia-materials.md) · [decision log](../decisions/log.md) |
| **Inputs** | Burst 2026-12-16 research in the ops repo: `machine-inventory.md` (inventory, mod-to-category map, component families), `progression-sota.md` (principles P1-P14, lints), `slice-candidates.md` (slice mods, stage 2 blocker) |

## Summary

Brian's vision of 2026-12-16: a **few shared Arffornia machines**, each doing one real physical
process, whose products are used by **many mod categories**. Each machine **looks like** what it
does: a heavy press for hard metal parts, a delicate engraving bench for microelectronics.
**Alternative recipes** that combine mods are cheaper or yield more. They are rewarded and never
required. Mod categories are shown on the website and in the graph.

This spec is the catalogue of those machines.

1. **Nine production machines for the whole game, three of them new.** Three are shipped and have
   recipes: Smelter, Alloy Furnace, Assembler. Three are new: the **Forge Press** (heavy forming),
   the **Reaction Vat** (chemistry, including magic and farm reagents) and the **Engraving Bench**
   (precision work). Three shipped machines with no role get one: the Tunnel Kiln (firing and
   ceramics), the Settling Tank (separation, as a support machine) and the Particle Accelerator
   (exotic endgame products). The Heliostat with its turbine and the Space Elevator are support
   machines, not production.
2. **One card per machine, function first.** Each card gives the role, the real process, the
   stations, inputs and outputs, drives, the categories it serves, its stage, build cost, upgrades,
   the alternatives it enables, and a visual brief that keeps the owner's art rules.
3. **Every category maps to a machine, and every gated category except food to at least two.**
   This covers tech, energy, storage, logistics, automation, magic, agriculture, food, exploration,
   combat, transport, tools, building and decoration. Food goes through the Reaction Vat only.
   Building and decoration are never gated, so they only appear as rewards.
4. **22 component families** carry the cross-category reach: forged axle, etched signal plate,
   distilled tincture, nutrient solution and others. Each has a base route with no forced mod and
   optional multi-mod routes that pay between 1.25x and 2x.
5. **Category display.** `mod-tags.json` is fixed, colour and icon chips show on the graph rows
   and the `/mods` page, the snapshot gains a machine list with derived "serves" categories, and
   alternates are drawn as dashed edges with a gain badge.

## Goals

- As few machine types as possible, each a real process, together serving every mod category.
- Machine function fits its products, and the model and GUI show that function.
- Every Arffornia component has a base route that a single-mod player can make at its stage
  (P1, owner rule "never forced"). Multi-mod routes are optional and bounded (P3, 028: at most +100 %,
  never speed).
- Every machine runs on a neutral drive (log 2026-12-09 (2)).
- Give the three test machines a content role or a clear "support" status (gap G19).
- One data file ([`machines.json`](machine-catalogue/machines.json)) that the generator, the website
  and the guide read, so categories are derived and never hand-copied.
- Close the slice: Create + AE2 + Ars Nouveau + Farmer's Delight to the stage 2 Noyau module with no
  off-slice mod (slice blocker).

## Non-goals

- Recipe counts and final numbers. Counts below are first values for the editor and the proof run.
- Replacing pack machines. Arffornia machines make only Arffornia components; pack keystones keep
  their recipe types and take one Arffornia input (log 2026-12-08, R4).
- Speed or energy upgrades (log 2026-12-08: no buff over vanilla). Upgrades add capabilities, not speed.
- Models. Each new machine gets a process sheet, then a concept round, then Blockbench, like the
  Assembler (log 2026-12-16).
- Hidden-discovery alternates (innovation burst idea 1). They conflict with P5 (every alternate visible
  from the start). They can be decided separately.

## Rules every card follows

| Rule | Source | What it means for a machine |
|---|---|---|
| One physical operation per machine | P10, owner vision | All recipes of a machine use its process; its products span categories |
| Neutral drive, several sources | log 2026-12-09 (1)(2), 028 | Firebox, FE port and kinetic port at the drive position; same craft time on each |
| Alternates pay in another currency | P2, P4, log 2026-12-09 (3) | Another mod's input, fluid or drive; machine-only, never at the crafting table |
| Bounded gain, shown on the recipe | P3, 028 | 1.25x to 2x output per raw input; never speed; badge in JEI and the graph |
| No dead alternates | P6 | Each alternate names the situation where it wins |
| Upgrades inherit | P11, log 2026-12-08 | An upgrade station adds a recipe family; old recipes keep working; no speed |
| Lock only interesting steps | log 2026-12-09 (4) | Components are never gated themselves; the keystone that uses them is the gate |
| Never break own mechanics | R4, log 2026-11-28 | Magic altars and rituals keep their types; Arffornia parts replace inputs only in crafting-table keystones |
| Caps on scalable shapes | log 2026-11-29 | Only the kilns, the Tunnel Kiln, the Settling Tank and the accelerator scale, with caps |
| Art | log 2026-12-16 | Realistic mechanics; no glow or emissive light; no conveyor belts; low silhouette, nothing tall and busy on top; vanilla grey GUI frame with an animated process diagram, input left, output right, side tabs |
| Team ownership | log 2026-12-09 | Machines belong to a team (D9) |

### Drives

One drive port per machine (028). The player picks the block and can swap it; the Wrench re-forms
the structure. Same craft time on every drive.

| Drive block | Available | Neutral? | Note |
|---|---|---|---|
| `arffornia:firebox` | stage 1 | yes | vanilla fuel; the only Arffornia coal block, never a gate |
| `arffornia:energy_input_port` | stage 1 | yes (any mod's FE) | 10 FE/t at stage 1, scales with stage |
| `arffornia:kinetic_input_port` | after Water power | no (Create) | 32 RPM, 4 SU/RPM |
| `arffornia:steam_inlet` (new, small) | stage 3 | no (any `c:steam`) | Arffornia Heliostat, Mekanism, IE or Create steam; Forge Press and Reaction Vat only. It is the "steam hammer" story |
| `arffornia:source_coupling` (new, small) | stage 2, only with Ars Nouveau | no (Ars) | Draws Source from a jar through a brass flange. Magic flux as a fourth drive (log 2026-12-09 (1)). It looks like a plain pipe coupling, with no glow |

**New framework field: `requires_drive`.** A recipe may name the drive it needs. Base recipes never
use it. An alternate may, for example `requires_drive: kinetic`. This is Brian's own example, "a
machine that needs Create rotation plus a fluid from another mod". The breadth is paid in setup
(P4): the player builds a Create shaft line once and gains on every craft. The lint
`alt_only_route` (below) proves that no base recipe depends on it.

## The catalogue at a glance

| # | Machine | Process (real technology) | Makes | Stage | Status | Serves (categories) |
|---|---|---|---|---|---|---|
| M1 | Smelter | Kiln heat: pyrolysis, cementation, crucible melts | materials: wood tar, blister and crucible steel, galena, magnetised iron | 1 | shipped | tech, energy, storage, exploration |
| M2 | Alloy Furnace | Linked kilns, one metal each, joined by channels | alloys: gunmetal, later bearing bronze, constantan, superalloys | 1 | shipped | tech, energy, transport, combat |
| M3 | Assembler | Walking beam: hearth, tilt hammer, lever press, tar and wax pots | light parts: hubs, gears, wire, thermopile, detector, voltaic pile, dynamo, seals | 1 | shipped, model in progress | all but decoration |
| M4 | **Forge Press** | Reheat hearth, rolling stand, hydraulic press, quench trough | heavy metal parts: axles, bearing races, frames, pressure plates, springs, laminates | 2 | new | tech, energy, transport, storage, exploration, combat, tools, agriculture |
| M5 | **Reaction Vat** | Copper digester, fermenting tub, pot still, filter pan | chemicals and reagents: glue, tannin, varnish, brine, nutrient solution, tinctures, rubber | 2 | new | magic, agriculture, food, tech, logistics, combat |
| M6 | **Engraving Bench** | Lapping wheel, pantograph engraver, etching tray | precision parts: etched signal plates, ground lenses, cut gems, escapements | 3 | new | storage, logistics, automation, magic, energy, exploration |
| M7 | Tunnel Kiln | Continuous firing on kiln cars | ceramics: insulators, refractories, lens blanks, heat-shield tiles | 3 | shipped test machine, role given here | energy, tech, exploration, building (rewards) |
| M8 | Settling Tank | Gravity separation | clarified fluids, slag, precipitates | 3 | shipped test machine, support role | tech, agriculture |
| M9 | Particle Accelerator | Beam ring with detectors | exotic products | 8-11 | shipped mechanics, no recipes | endgame of every category |
| S1 | Heliostat Field + Steam Turbine | Concentrated solar heat to steam | FE and `c:steam` (drive, not parts) | 6 | shipped test machine | energy |
| S2 | Space Elevator | Delivery, not production | milestones, Noyau modules | from start | shipped | every mod |

Three new machine types for the whole game. The [planned machines](#what-this-replaces) of 003,
002 and plan v2 are absorbed into these or dropped.

## Machine cards

Each card uses the same fields. "Stations" are the visible process steps, in order; the GUI diagram
animates them. Costs are first values for the editor. They are built from the previous stage's
Arffornia items, so each machine rewards the stage before it.

### M1 · Smelter (shipped)

| Field | Value |
|---|---|
| **Role** | Turns raw matter into Arffornia **materials** by heat |
| **Process** | Beehive kiln and cementation furnace: pyrolysis of wood, carburising iron in charcoal, small crucible melts |
| **Stations** | crown hopper, firing chamber, tap and fluid port |
| **I/O** | 3 items → 1 item + 1 fluid (4,000 mB) |
| **Drives** | firebox, FE, kinetic (the bellows) |
| **Serves** | tech (steel), energy (thermopile metals), storage (galena for the detector), exploration (magnetised iron for compass needles, C14) |
| **Stage, cost** | 1; as shipped |
| **Upgrades** | stage 3 **lodestone coil**: magnetising recipes (C14) |
| **Alternatives it enables** | `crucible_steel_coke` (IE or Railcraft coke, 1.5x), shipped |
| **Visual brief** | As shipped (Smelter redo, docs#66): brick beehive, flames visible through the door, smoke from the chimney like the launcher animation |

### M2 · Alloy Furnace (shipped)

| Field | Value |
|---|---|
| **Role** | Makes **alloys** from several metals |
| **Process** | One kiln per metal, molten channels joining them in a crucible |
| **Stations** | 2-4 kilns, channels, alloy crucible |
| **I/O** | one metal per kiln → 1 alloy; batch cap 2 |
| **Drives** | firebox, FE or kinetic per kiln |
| **Serves** | tech, energy (constantan), transport (bearing bronze), combat (gun bronze casings, C16) |
| **Stage, cost** | 1; as shipped |
| **Upgrades** | stage 7 **induction kiln** (FE or steam only, a later energy is a fair gate at stage 7): refractory superalloys for turbine blades and rocket nozzles |
| **Alternatives it enables** | bearing bronze with Create zinc or Mekanism tin, whichever the player has; both are base-equivalent ore ingots by tag, so no mod is forced |
| **Visual brief** | As shipped; the owner asked for an own model later (no glow in the channels: dull orange melt texture, not emissive) |

### M3 · Assembler (shipped)

| Field | Value |
|---|---|
| **Role** | Joins up to 4 items and 1 fluid into a light **part** |
| **Process** | Walking beam (concept C3, log 2026-12-16): brick hearth, cam tilt hammer, lever press, tar and wax pots |
| **Stations** | load, hearth, tilt hammer, lever press, pots, output chute |
| **I/O** | 4 items + 1 fluid → 1 item + 1 byproduct |
| **Drives** | firebox, FE, kinetic; `source_coupling` from stage 2 |
| **Serves** | every category except decoration: it closes most families |
| **Stage, cost** | 1; as shipped |
| **Upgrades** | stage 2 **riveting station** (for frames from M4); stage 4 **winding jig** (coils, dynamos) |
| **Alternatives it enables** | `thermopile_constantan`, `crystal_detector_certus` (shipped); magebloom fibre in waxed wire (Ars, 1.5x); Farmer's Delight canvas in the voltaic pile (2x, see slice) |
| **Visual brief** | As decided: C3, low, six stations left to right, two beams lift and advance the part |

### M4 · Forge Press (new)

| Field | Value |
|---|---|
| **Role** | Makes **heavy, hard metal parts** that hold load, pressure or wear. This is Brian's "heavy hammer" |
| **Process** | Hot forging and rolling: a billet is reheated, rolled to section, pressed in dies, then quenched. History: Bramah's hydraulic press (1795) and Nasmyth's steam hammer (1839). The press also does **hot-press lamination** (phenolic laminate, 1910s Micarta and Tufnol), which is the same press with a flat platen |
| **Stations** | 1 reheat hearth (firebox shows here), 2 two-high rolling stand, 3 four-column hydraulic press with die set, 4 quench and trim trough. Transfer: a low tong carriage on a floor rail, no belt |
| **I/O** | 3 items + 1 fluid (lubricant, binder or quench oil) → 1 item + 1 byproduct (mill scale) |
| **Drives** | firebox (it fires a small boiler that drives the pump), FE (electric pump), kinetic (pump shaft), `steam_inlet` (direct steam, stage 3+) |
| **Serves** | energy (turbine and windmill shafts, boiler plate), transport (axles, bogies, rails), storage (frames, tank shells), tech (machine frames, dies), exploration (rocket hull plate), combat (turret armour), tools (springs), agriculture (plough shares and harvester blades) |
| **Stage** | 2 (needed for the stage 2 basics: laminate, dynamo ring) |
| **Build cost** | 16 crucible steel, 4 steel gears, 4 bushed hubs, 2 crusher jaws (as dies), 24 bricks, 1 firebox |
| **Products** | C1 forged axle and bearing race, C2 forged gear blank, C9 pressure plate, C10 structural frame (riveted on M3), C11 spring steel, C17 phenolic laminate, C4 Gramme ring core |
| **Upgrades** | stage 4 **closed-die set**: precision forgings (crankshafts, turbine discs); stage 6 steam hammer head (no speed: it unlocks large forgings) |
| **Alternatives it enables** | **Laminate x2**: kinetic drive + animal glue from M5 (`requires_drive: kinetic`), for a Create + Farmer's Delight player. **Hardened race 1.5x**: Mekanism or IE steel billets instead of crucible steel. **Axle 1.5x**: steam drive with IE creosote as quench oil |
| **Visual brief** | Low and heavy, about 5 x 3 x 3. Dark iron press columns no taller than the hearth chimney. The hearth glows only through its door as fire texture (not emissive). The rolling stand shows its gear train on the side. The quench trough is a water texture with a steam puff particle on each stroke. Read from the front: fire, roll, press, cool. GUI diagram: billet moves hearth → rolls → press stroke → trough, with a pressure gauge in the status tab |

### M5 · Reaction Vat (new)

| Field | Value |
|---|---|
| **Role** | Makes **chemicals and reagents**: binders, finishes, solutions and tinctures. It is the bridge machine for magic, agriculture and food. Magic and farm materials are better inputs for it, never required ones |
| **Process** | Wet chemistry from 1680 to 1850: Papin's steam digester (pressure cooking), fermenting tub, pot still with worm condenser, filter pan |
| **Stations** | 1 charging hopper with millstone, 2 copper digester with stirrer and lever safety valve, 3 wooden fermenting tub, 4 pot still with a horizontal worm condenser in a water trough, 5 filter pan and drain |
| **I/O** | 3 items + 2 fluids → 1 item + 1 fluid + 1 byproduct |
| **Drives** | firebox (under the digester), FE (heater), kinetic (the stirrer), `steam_inlet`, `source_coupling` |
| **Serves** | magic (tinctures for altars and apparatus, by crafting-table keystones only), agriculture (nutrient solution, compost tea), food (fermentation), tech (varnish, rubber, brine for cells), logistics (seals), combat (propellant) |
| **Stage** | 2 (the magic branch opens at stage 2, log 2026-11-28) |
| **Build cost** | 24 copper, 8 gunmetal, 4 bushed hubs, 1 thermopile (temperature gauge), 8 glass, 16 bricks, 1 firebox |
| **Products** | C5 animal glue, C6 tannin, C7 varnish, C8 brine, C12 nutrient solution, C13 distilled tincture, C15 rubber (stage 4), C16 propellant, C18 photoresist (stage 5) |
| **Upgrades** | stage 4 **autoclave lid**: vulcanising and polymer recipes (rubber, Bakelite resin); stage 5 **photoresist line** for M6 |
| **Alternatives it enables** | **Tincture 2x** from Ars essences or Source berries; 1.5x from Theurgy mercury or Occultism spirit fire products, later. **Nutrient 1.5x** from Farmer's Delight compost or Mystical Agriculture fertilised essence. **Glue 1.5x** from Farmer's Delight ham bones. **Rubber 1.5x** from IF latex or Tree Tap. **Brine 2x** with Mekanism salt and `requires_drive: kinetic` (stirred dissolution) |
| **Visual brief** | Low copper and wood apparatus, about 4 x 3 x 3. The still is a squat pot, not a column. The condenser coil lies flat in a trough. Wooden tub with iron hoops. Copper with patina, dark wood, brick base. No coloured glowing liquids: fluids are matte textures, visible through one small sight glass. Steam puffs from the safety valve. GUI diagram: hopper → digester (temperature needle) → tub (bubbles) → still → drip into the output flask |

### M6 · Engraving Bench (new)

| Field | Value |
|---|---|
| **Role** | Makes **precision parts**: microelectronics, optics and fine mechanisms. This is the delicate counterpart to the Forge Press, with AE2's inscriber as the reference for "delicate work" |
| **Process** | Lapping and engraving: a cast-iron lap with abrasive slurry grinds crystals and lenses; a pantograph copies a master template onto a plate at reduced scale; an acid tray etches the lines. History: Holtzapffel ornamental turning, the pantograph engraver (1830s), photo-etching (1850s), printed circuits (1940s) |
| **Stations** | 1 lapping wheel, 2 pantograph with stylus and master plate, 3 etching tray under a low fume hood, 4 inspection loupe and output tray |
| **I/O** | 2 items + 1 template (not consumed) + 1 fluid (slurry or etchant) → 1 item |
| **Master templates** | Made once on M4 and M6, and copied on M6 (P12). They are never random loot |
| **Drives** | firebox (a small engine on a line shaft), FE, kinetic, `source_coupling` |
| **Serves** | storage (AE2, Refined Storage, Sophisticated controllers), logistics (XNet, Integrated Dynamics, LaserIO), automation (CC: Tweaked, RFTools, Project Red), magic (cut gem foci, by alternative only), energy (heliostat mirrors, solar cells), exploration (compass and navigation optics) |
| **Stage** | 3 (stage 3 preview in the slice). Stage 1-2 detectors stay on the Assembler (028) |
| **Build cost** | 8 gunmetal, 2 forged axles (M4, the spindles), 2 steel gears, 1 diamond (the stylus point), 4 glass panes, 1 crystal detector |
| **Products** | C3 etched signal plate, C19 ground lens, C20 cut gem facet, C11 escapement (with M4 spring) |
| **Upgrades** | stage 5 **photo-etching frame**: printed boards from M5 photoresist. Stage 8+: the accelerator's ion beam does the next step, on M9 |
| **Alternatives it enables** | **Signal plate 2x** on an AE2 charged certus substrate, or 1.5x on a Project Red silicon wafer. **Lens 1.5x** from AE2 certus or Ars source gem blanks. **Plate 1.5x** with `requires_drive: kinetic` and a Mekanism or Oritech laser block as the engraving head (shown as a mechanical laser housing, no beam) |
| **Visual brief** | Small, about 3 x 2 x 3: a workshop bench, not a factory. Brass pantograph arms, a grey cast-iron lap, a ceramic tray, a glass hood no higher than one block above the bench. Fine detail at bench height, empty top. GUI diagram: stylus traces the master while the cutter repeats it smaller, then the plate dips in the tray |

### M7 · Tunnel Kiln (shipped test machine, role given here)

| Field | Value |
|---|---|
| **Role** | **Firing in bulk**: ceramics, refractories, glass blanks |
| **Process** | Continuous tunnel kiln (1750s Hoffmann-type and 1900s car kilns); length is residence time |
| **Stations** | entry with kiln cars on a rail, 3-24 firing segments, exit |
| **I/O** | 1 item per lot → 1 item (spec 022); the role adds recipes |
| **Drives** | FE today; add the firebox at the entry (inventory proposal) |
| **Serves** | energy (C21 ceramic insulators for HV and reactors), tech (refractory linings), exploration (heat-shield tiles for Stellaris rockets), building (glazed tiles as rewards, never gates) |
| **Stage** | 3 (spec 022 said 5, plan v2 said 3; 3 is where insulators are first needed) |
| **Upgrades** | stage 5 **sintering segment**: carbide and cermet parts |
| **Alternatives** | slag wool from M8 slag, 1.5x insulator output with IE coke-oven bricks as kiln furniture |
| **Visual brief** | Kiln cars on rails, not a belt (owner rule). Brick vault, low. Fire shows only at the inspection ports |

### M8 · Settling Tank (shipped test machine, support role)

| Field | Value |
|---|---|
| **Role** | **Separation by gravity**: a bulk buffer that splits a fluid into clear fluid plus sediment |
| **Products** | slag from lava (shipped) for slag wool (M7) and cement; clear brine and salt cake from M5 brine; settled starch |
| **Serves** | tech, agriculture |
| **Stage** | 3, optional: no component needs it. It doubles the output of two M5 byproducts. This answers G19 without a forced step |
| **Visual brief** | As shipped (glass faces). No glowing lava: a dull texture |

### M9 · Particle Accelerator (shipped mechanics)

| Field | Value |
|---|---|
| **Role** | **Exotic products** for stages 8-11, one product family per detector type (spec 022) |
| **Serves** | the endgame of every category: Stellaris rockets, AE2 quantum, Mekanism SPS inputs, magic capstones |
| **Drives** | FE only. An endgame energy is a fair gate at stage 8, and FE is any mod's FE |
| **Content** | recipes are still missing; they come from the website datapack (spec 022) |
| **Visual brief** | As spec 022, after the 2026-12-16 no-glow fix (docs#174) |

### Support machines

| Machine | Role in this catalogue |
|---|---|
| Heliostat Field + Steam Turbine (stage 6) | Makes FE and `c:steam`. Its steam feeds the `steam_inlet` of M4 and M5: the steam-hammer alternative for a solar player |
| Space Elevator | Takes deliveries; not a production machine |
| Firebox | The neutral drive; shared by every production machine |

## Component families

These are the products that carry the cross-category reach. Each family is one real technology. A
**base** route uses vanilla items and Arffornia materials only. **Alternates** are optional and
bounded, with the winning situation named (P6). "Consumers" are example keystones, to be checked
against the dump in the proof run.

| # | Component | Machine | Stage | Base route (no forced mod) | Alternates (gain, winning situation) | Consumers by category |
|---|---|---|---|---|---|---|
| C1 | Forged axle, bearing race | M4 | 2 | crucible steel billet, forged | Mekanism or IE steel billet (1.5x, a steel mod already runs) | energy: Create windmill bearing, IE windmill; transport: Create bogey, Railcraft loco; tech: Oritech motor; agriculture: Create harvester |
| C2 | Forged gear blank | M4 → M3 | 2 | crucible steel | Create cogwheel core (1.5x, Create player) | tech: Mekanism crusher, IE press; automation: Create mechanical crafter; tools: Mining Gadgets |
| C3 | Etched signal plate | M6 | 3 | galena + gunmetal plate | AE2 charged certus (2x); Project Red wafer (1.5x) | storage: AE2 controller, RS controller; logistics: XNet controller, ID logic programmer; automation: CC computer, RFTools crafter |
| C4 | Gramme dynamo | M4 ring + M3 winding | 2 | crucible steel ring + waxed wire + gunmetal | constantan or electrum wire (IE, Crafts & Additions, 1.5x) | energy: every mod's generators; tech: replaces Oritech core in the Machine Core Pack |
| C5 | Animal glue | M5 | 2 | bones + water, digested | Farmer's Delight ham bones (1.5x) | tech: laminate binder (C17); building: rewards |
| C6 | Tannin | M5 | 2 | oak or spruce bark from logs | Farmer's Delight tree bark, Ars Delight barks (1.5x) | agriculture: leather and canvas treatment; logistics: belts of other mods stay untouched, tannin only feeds C10 straps |
| C7 | Varnish | M5 | 2 | wood tar + fermented sugar alcohol | IE creosote (1.5x); Ars archwood sap (1.5x) | tech: enamelled wire (C4 upgrade), laminate; decoration: varnished planks as rewards |
| C8 | Brine and voltaic pile | M5 (brine) + M3 (pile) | 2 | copper + zinc-tagged discs + canvas or wool + brine | Mekanism salt with kinetic stirring (2x brine) | energy: Energy Lattice base route (replaces the Oritech battery); storage: AE2 energy cell input |
| C9 | Pressure plate, riveted shell | M4 + M3 | 2 | crucible steel plate | Mekanism or IE steel; PneumaticCraft compressed iron (1.5x) | energy: boilers (Create steam engine, Mekanism boiler), Extreme Reactors turbine; tech: PneumaticCraft pressure chamber; exploration: Stellaris hull; combat: Mek turret armour |
| C10 | Structural frame | M4 + M3 | 2 | forged steel angle + rivets | IF machine frame, Ender IO chassis, Oritech core as inputs (1.25x) | storage: AE2 drive housing, Sophisticated controller, Functional Storage controller; tech: IF frames; logistics: XNet controller |
| C11 | Spring and escapement | M4 spring + M6 escapement | 3 | spring steel + gunmetal wheel | Create precision mechanism (1.5x) | automation: CC turtle, Modular Routers, SFM; tools: Building and Mining Gadgets; mobility: Iron Jetpacks (end-use: reward only) |
| C12 | Nutrient solution | M5 | 2 | bone meal + water + rotten flesh, fermented | Farmer's Delight organic compost, Mystical Agriculture fertilised essence (1.5x) | agriculture: Mystical Agriculture infusion altar inputs via crafting keystones, IF plant sower, Create: Integrated Farming, IE cloche; replaces IF fertiliser in the Growth Matrix |
| C13 | Distilled tincture | M5 | 2 | plant matter + water, distilled | Ars essences or Source berries (2x); Theurgy mercury, Occultism spirit fire (1.5x, later) | magic: crafting-table keystones of Ars (imbuement chamber, scribe's table), Iron's inscription table, Occultism bowls, Forbidden Arcanus; combat: spell gear |
| C14 | Magnetised needle and core | M1 + M3 | 3 | iron + lodestone (vanilla) | Create zinc for a bimetal core (1.25x) | exploration: Nature's and Structure Compass, Stellaris navigation; mobility: Simple Teleporters; tech: Crafts & Additions motor |
| C15 | Rubber seal and gasket | M5 + M3 | stage 1 tar seal, stage 4 rubber | wood tar + leather, then vulcanised plant latex from M5 | IF latex, Tree Tap, Productive Trees resin (1.5x) | logistics: Mekanism and Pipez fluid pipes, PneumaticCraft tube; transport: tank carts; exploration: Stellaris oxygen gear |
| C16 | Propellant charge and casing | M5 + M2 | 4 | charcoal + saltpetre + sulfur, with a gunmetal casing | Mekanism sulfur, Theurgy niter (1.5x) | combat: Mekanism turrets; exploration: Stellaris booster |
| C17 | Phenolic laminate | M4 | 2 | wood tar resin + string or wool layers | Farmer's Delight canvas (1.5x); kinetic drive + M5 glue (2x, does not stack with canvas) | tech: Polymer Plate base route (replaces IF plastic); logistics: cable insulation; automation: CC case |
| C18 | Photoresist | M5 | 5 | varnish + light-sensitive salts (silver from ore) | IE or Oritech silver (1.25x) | feeds M6 printed boards |
| C19 | Ground lens | M7 blank + M6 lap | 3 | glass blank, lapped | AE2 certus, Ars source gem, Mystical Agriculture prosperity (1.5x) | tech: Mekanism and Oritech lasers, IF laser drill; energy: heliostat, Solar Generation; exploration: compasses; magic: Iron's and Ars optics (alternative only) |
| C20 | Cut gem facet | M6 | 3 | diamond or emerald, faceted | Ars source gem, Forbidden Arcanus arcane crystal (1.5x) | magic: foci and staves by crafting keystones; tools: Mining Gadgets lens |
| C21 | Ceramic insulator | M7 | 3 | clay + quartz | IE coke-oven brick furniture (1.5x); M8 slag wool | energy: Extreme Reactors casing, IE HV relay, Mekanism fission; tech: furnace linings |
| C22 | Exotic products | M9 | 8-11 | per spec 022 | none | every endgame |

C5-C8 are inputs to other families. The families a player sees as **delivery basics** are C1, C3,
C4, C8, C9, C10, C12, C13, C17 and C19. Counting only those, there are 10 player-facing families,
not 22. Deliveries still ask for 1-2 basics plus 1 intermediate of the mod (log 2026-11-28).

## Categories to machines

The categories are the 15 tags of `mod-tags.json` plus `transport` (proposed below). Every gated
category except food is served by at least two machines. No category depends on a single mod's
route. The [`machines.json`](machine-catalogue/machines.json) consumer lists give the same coverage.

| Category | Machines | Component families | Example consumers in the pack | Gate kind |
|---|---|---|---|---|
| tech / processing | M1, M2, M3, M4, M7 | C1, C2, C9, C10, C21 | Mekanism enrichment chamber, IE metal press, Oritech machines | keystone input |
| power (energy) | M2, M3, M4, M7, S1 | C1, C4, C8, C9, C21 | Mekanism heat generator, Create windmill, Powah generators, Extreme Reactors | keystone input |
| storage | M3, M4, M6 | C3, C8, C10 | AE2 drive and controller, RS controller, Sophisticated controller | keystone input |
| logistics | M3, M5, M6 | C3, C10, C15, C17 | XNet, Integrated Dynamics, LaserIO, fluid pipes | keystone input |
| automation | M3, M4, M6 | C2, C3, C11 | CC: Tweaked, Create mechanical crafter, Modular Routers, SFM | keystone input |
| magic | M5, M6 (M3 via `source_coupling`) | C13, C19, C20 | Ars imbuement chamber and scribe's table, Iron's inscription table, Occultism bowls | crafting-table keystones; rituals and altars keep their milestone lock only (R4) |
| farming (agriculture) | M4, M5, M8 | C1, C6, C12 | Mystical Agriculture infusion inputs, IF sower, IE cloche, Create harvester | keystone input |
| food | M5 | C5, C6, C12 | Farmer's Delight rich-soil and compost line, Sushi Go | milestone gates on the farm chain, never on the cooking pot (slice report) |
| exploration | M1, M4, M6, M7 | C9, C14, C19, C21 | Stellaris rockets, compasses | keystone input |
| combat | M2, M4, M5 | C9, C13, C16 | Mekanism turrets, spell gear | keystone input |
| transport (new tag) | M2, M4, M3 | C1, C9, C15 | Create bogey, Railcraft locomotive, Steve's Carts assembler | keystone input |
| mobility | M4, M6 | C11, C14 | Iron Jetpacks, teleporters | end-use: unlock or reward only (log 2026-12-09) |
| tools | M4, M6 | C2, C11, C20 | Mining and Building Gadgets | end-use: unlock only |
| building | M7, M5 | C7, C21 | glazed tiles, varnished planks | rewards; MineColonies catalyst |
| decoration | (none needed) | C7 as reward | | never gated |

## Alternatives across the catalogue

The rule from P1-P6 and 028, in one table. Every alternate is visible from the start, dimmed until
its machine and inputs are reachable (P5).

| Pattern | Example | Currency paid | Gain |
|---|---|---|---|
| Another mod's better input | AE2 charged certus in the signal plate | an AE2 setup (charger) | 2x |
| Another mod's fluid | Ars Source berries in the tincture | an Ars farm | 2x |
| A specific drive (`requires_drive`) | laminate on a Create-driven press with M5 glue | a Create shaft line plus an M5 | 2x |
| Two mods in one machine | Create rotation + Farmer's Delight bones (glue) + Arffornia tar (laminate) | three setups | 2x, capped: no stacking (P3) |
| Later machine, cheaper old part | stage 5 photo-etched plate instead of stage 3 engraving | a stage 5 upgrade | 1.5x signal plates (P8 relief beat) |

The base-route stage never changes with or without alternates; the proof shows the same stages
both ways (028 method).

## The slice on this catalogue

The playable slice is Create + AE2 + Ars Nouveau + Farmer's Delight, with Mekanism and Mystical
Agriculture carried in by the tutorial. On this catalogue it needs:

| Stage | Machines | New basics it unblocks (slice blocker) |
|---|---|---|
| 1 | M1, M2, M3 (shipped) | Seed Core as today (026) |
| 2 | **M4 Forge Press, M5 Reaction Vat** | Polymer Plate base = C17 laminate; Energy Lattice base = C8 voltaic pile; Machine Core Pack base = C4 dynamo + steel gear; Growth Matrix base = C12 nutrient solution. The Oritech and IF recipes stay as alternates |
| 3 preview | M6 Engraving Bench | C3 etched plate for AE2; C19 lens |

Brian's example combo ("Create rotation plus another mod's fluid") is shown in the slice as the
laminate on a Create-driven Forge Press fed animal glue from the Reaction Vat, which is made from
Farmer's Delight bones. Ars shows its alternate on the tincture (2x) and as the `source_coupling`
drive.

## Showing mod categories on the website and in the graph

What exists on Website `main` today: `/mods` has tag chips and search (`resources/js/mods.ts`, built
from `mod-tags.json` by `RefreshModCatalog`). The graph viewer has a tag filter bar and groups rows
by a graph's main tag (`packages/progression-graph/src/tags.ts`). Graphs carry `tags` in the
snapshot. Machines and components carry no category, there is no colour per category, and
alternates are not drawn.

| # | Proposal | Where | Effort |
|---|---|---|---|
| D1 | **Fix the tag data.** Drop `botania`, `bloodmagic` and `ars_additions` (not in the pack). Tag the about 45 untagged content mods (list in the machine inventory, section 2.4). Add `transport` for carts, trains and rockets, separate from `mobility` for the player. Keep the key `farming`, but show it as "Agriculture" / "Agriculture" in labels | docs `mod-tags.json`, then `RefreshModCatalog` | S |
| D2 | **One colour and one pixel icon per category**, defined once in the UI framework tokens (018). Icons carry the meaning so colour is never alone, which matters for colour-blind players. Muted hues that sit in the vanilla grey frame, no neon | Website `packages/progression-graph`, ArfKit tokens | S |
| D3 | **Graph rows**: a category stripe and icons on each graph's row header. **Nodes**: a thin left stripe in the graph's main category colour. The tag filter bar uses the same chips. The cost stays low: no per-node text | Website graph package | S |
| D4 | **Machines in the snapshot**: a `machines` list from [`machines.json`](machine-catalogue/machines.json) (key, name, stage, drives). Each milestone with `gate_mode: machine` shows a small machine badge. The **serves** categories are **derived** by the generator, from the tags of the graphs whose keystones or deliveries consume the machine's products, so they never drift | docs generator, Website types and view | M |
| D5 | **Alternates in the graph**: the per-component "routes" panel lists the base route and each alternate, with mod chips, the drive it needs and the gain badge ("+50 %"). Alternates appear as dashed edges only in that panel, so the spine stays readable (log 2026-12-08: show the machine only if it stays readable) | Website graph package | M |
| D6 | **A `/machines` page** with one card per machine: what it does in one line, stage, drives, products, and "serves" chips. The text comes from the unified guide source (021), so the in-game book and the website say the same thing. Each `/mods` card gains "Arffornia parts it uses" | Website, guide | M |
| D7 | **In game**: the JEI category of each machine shows the gain badge and the mods of an alternate in the tooltip. A "Routes" side tab in the machine GUI lists the alternates the player can reach. There are no category colours in game, which keeps the vanilla frame | Mods | S |

Category is a filter and a reading aid, never a gate: no "magic score" and no category quota.

## Proof and evaluation

### Static (generator and checker)

| Check | Level | What it proves |
|---|---|---|
| `alt_only_route` (P1) | error | Every component a milestone or module needs has a base route with one mod plus Arffornia machines at its stage; no base recipe has `requires_drive` |
| `alt_gain_band` (P3) | warning above 2x, error above 3x | Alternates stay in 1.0x-2.0x; no two alternates stack on one step |
| `alt_handcraft` (P4) | error | No alternate is a crafting-table recipe |
| `alt_same_currency` (P2), `alt_dominated` (P6) | warning | No dead or pointless alternates |
| `machine_serves_narrow` (new) | warning | A machine whose derived "serves" set has fewer than 3 categories once the catalogue is full |
| `category_orphan` (new) | warning | A tagged category with gated keystones but no Arffornia component consumer |
| **Mono-category personas** (new run) | error | For each category, a snapshot run with only that category's mods plus Arffornia reaches stage 3. This is the "never forced" proof |
| Slice run | error | The slice snapshot completes to the Relay Core with only slice mods; with off-slice mods present, the stages are the same |

### Personas (017)

The agent that writes a machine never grades it. A separate evaluator sees only screenshots and
on-screen text and must say what the player does next and where.

| Persona | Machine | Pass when |
|---|---|---|
| Newcomer | M4, M5 | From the GUI diagram alone, they say what the machine does and which drive block to place; first part within 5 minutes of forming |
| Modded veteran | M4, M5, M6 | They find the alternate for their favourite mod in JEI and the Routes tab, and the gain is worth a setup (not trivial, not mandatory) |
| Team player | M5 | Two members on different mods (Ars and Farmer's Delight) both feed the same vat with useful inputs |
| Min-maxer | all | The proof of no stacking above 2x holds; no route skips a stage |
| Builder | M4, M5, M6 | Each machine reads as its process from 10 blocks away, low silhouette, no glow; scored at 7/10 or more by the evaluator before Brian sees it |

### GameTests (Mods)

Each machine forms with each drive; each base recipe runs on the firebox with no other mod; each
alternate gives its count and the base still runs without it; `requires_drive` refuses other drives.

## What this replaces

| Earlier machine | Source | Now |
|---|---|---|
| Constructor | 003, 002 | Assembler (M3) and pack presses |
| Foundry | 003 | Alloy Furnace (M2) |
| Manufacturer ("heavy parts") | 003 | Forge Press (M4) |
| Refinery, Blender | 003, 002 | Reaction Vat (M5), making only Arffornia chemicals; the pack refineries stay |
| Conflux Altar | plan v2 | Reaction Vat with magic reagents as alternates, plus `source_coupling` (keeps principle (2) and no glow) |
| Steam Digester, Hydraulic Press, Engraver | slice report | merged into M5, M4 and M6 |
| Quantum Encoder, Converter | 003 | Particle Accelerator (M9); ore conversion is dropped (exploit risk) |
| Packager | 003 | dropped: the pack has many bottlers |
| Crusher, Centrifuge, Miner (concepts) | Assets | dropped: pack machines do this; the crusher jaw part serves them |
| Boiler | plan v2 | dropped as a machine; the firebox and `steam_inlet` cover it |
| 026 generic parts (Drive Core... Matrix Core) | 026 | re-derived from families stage by stage (Q1) |

## Decisions needed

| # | Question | Recommendation |
|---|---|---|
| Q1 | Three new machines (Forge Press, Reaction Vat, Engraving Bench) for the whole game? | Yes. Build order: Reaction Vat and Forge Press at stage 2 (the slice needs both), Engraving Bench at stage 3. Tradeoff: three process sheets and three models at the Assembler's bar |
| Q2 | Names: Forge Press / Reaction Vat / Engraving Bench (function words) or historical names (Hydraulic Press / Steam Digester / Pantograph Engraver)? | Function words: the player reads what the machine does; the history goes in the guide |
| Q3 | Re-derive the stage 2 basics (Polymer Plate, Energy Lattice, Machine Core Pack, Growth Matrix) with base routes on M3, M4, M5, keeping the Oritech and IF recipes as alternates? | Yes. It unblocks the slice and removes forced mods. It changes the full graph, so the proof must be regenerated |
| Q4 | `requires_drive` on alternates (Create rotation as a paid setup)? | Yes, alternates only; `alt_only_route` keeps the base routes free |
| Q5 | `source_coupling` as a fourth drive, Ars only, from stage 2? | Yes, as a drive with the same speed. Other magic fluxes get a coupling only when their mod joins the slice |
| Q6 | Tunnel Kiln at stage 3 (insulators, lens blanks), and the Settling Tank as an optional doubler with no required step? | Yes. It closes G19 without adding a tedious step |
| Q7 | Category display D1-D7, starting with D1-D3 (data fix, colours, row stripes)? | Yes. D1-D3 are small and useful now; D4-D6 follow the machine data |

## Work breakdown

| # | Task | Repo | Acceptance | Effort |
|---|---|---|---|---|
| 1 | D1: fix `mod-tags.json` (drop 3, tag about 45, add `transport`) and refresh `/mods` | docs, Website | No tagged mod absent from the lockfile; all content mods tagged; `/mods` shows the transport chip | S |
| 2 | Process sheets for M4 and M5 (stations, real logic, mechanical transfer), then one concept round each | Assets | Owner picks one per machine; separate evaluator 7/10 or more first | M each |
| 3 | `requires_drive`, `steam_inlet`, `source_coupling` in the machine framework | Mods | GameTests: a `requires_drive` recipe refuses other drives; couplings form only with their mod present | M |
| 4 | Forge Press: multiblock, recipes C1, C2, C4 ring, C9, C10, C17, JEI, Ponder, guide | Mods | Forms with each drive; base recipes run on the firebox alone; alternates per the table | L |
| 5 | Reaction Vat: multiblock, 2 fluid tanks, recipes C5-C8, C12, C13, JEI, Ponder, guide | Mods | Same | L |
| 6 | Stage 2 basics re-derived (Q3) and the slice snapshot proof | docs | Slice reaches the Relay Core with slice mods only; full graph still `clean` | M |
| 7 | Lints `alt_*`, `machine_serves_narrow`, `category_orphan`, mono-category persona runs | docs | `make progression-check` reports them; a seeded bad alternate fails | M |
| 8 | Engraving Bench and master templates (C3, C19, C20, C11) | Mods, Assets | As 4 | L |
| 9 | Tunnel Kiln and Settling Tank recipes (C21, slag wool) and the firebox on the kiln | Mods | Recipes in JEI; G19 closed | M |
| 10 | D2-D5: colours, row stripes, machine badges, routes panel | Website | Playwright screenshots, FR and EN; evaluator reads a category and an alternate from the graph alone | M |
| 11 | D6-D7: `/machines` page from the guide source, JEI gain badge, Routes tab | Website, Mods | Screenshots, FR and EN | M |
| 12 | Machine GUIs for M4, M5, M6 in the vanilla frame with the animated diagram (G7 layout) | Mods | `mc-ux-gate` pass at GUI scales 2-4 | M each |
