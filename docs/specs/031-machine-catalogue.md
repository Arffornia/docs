# 031 · Machine catalogue · Few shared Arffornia machines for every mod category

| | |
|---|---|
| **Status** | Proposed |
| **Milestone** | M3 · Gameplay foundations; board 4, Jalon Bêta 2 (the playable slice) |
| **Repos** | docs (this catalogue, planned [`machines.json`](031-machine-catalogue/machines.json), draft [`items.jsonl`](031-machine-catalogue/items.jsonl) and [`recipes.jsonl`](031-machine-catalogue/recipes.jsonl), lint proposals), Arffornia_Mods (machines, recipes), Arffornia_Assets (process sheets, models), Arffornia_Website (category display) |
| **Related** | [Machine lineages](031-machine-catalogue/lineages.md) · [002](002-machine-framework.md) framework · [003](003-machine-tier-plan.md) (its machine list is superseded here) · spec 029 ([docs#185](https://github.com/Arffornia/docs/pull/185)): owns the rules X1-X13, M1-M4, K1-K3, the recipe fields and the `alt_*` lints this page follows · [017](017-progression-model/spec.md), [design rules](017-progression-model/design-rules.md), [personas](017-progression-model/personas-and-playthroughs.md), [`mod-tags.json`](017-progression-model/mod-tags.json) · [022](022-spectacular-multiblocks.md) · [026](026-noyau-stage-1.md) · [028](028-first-arffornia-materials.md) · [decision log](../decisions/log.md) |
| **Inputs** | Burst 2026-12-16 research in the ops repo: `machine-inventory.md`, `progression-sota.md`, `slice-candidates.md`; item dump `ops/dumps/2026-12-16/nopack` (every item id below was checked against it) |

> **Two cards replaced on 2026-12-24.** M4 Forge Press and M5 Reaction Vat, and their products, recipes and costs, are
> replaced by spec 038, Bell Vat and Great Wheel Press (branch `docs/bell-and-wheel`). Spec 038 wins where this page
> differs. The rest of the catalogue stays proposed.

## Summary

Brian's vision of 2026-12-16: a **few shared Arffornia machines**, each doing one real physical
process, whose products are used by **many mod categories**. Each machine **looks like** what it
does: a heavy press for hard metal parts, a delicate engraving bench for microelectronics.
**Alternative recipes** that combine mods save materials. They are rewarded and never required,
and every player sees them from the start (owner 2026-12-16). Their rules, fields and lints are those
of spec 029. Mod categories are shown on the website and in the graph.

This spec has two levels of detail.

1. **Specified now: the stage 2 slice.** Two new machines, the **Forge Press** (heavy forming) and the
   **Reaction Vat** (chemistry), and the stage 2 components the four stage 2 basics need. Every item,
   recipe, alternate, drive cost and time target is given, with ids checked against the dump. This is
   what Brian playtests.
2. **Direction, not specified: stages 3 to 11.** The Engraving Bench, roles for the Tunnel Kiln,
   Settling Tank and Particle Accelerator, and the later component families. They show that the
   catalogue covers every category with few machines. Each gets its own spec before work starts.

The whole game keeps **nine production machines**: three shipped (Smelter, Alloy Furnace,
Assembler), three new (Forge Press, Reaction Vat, Engraving Bench) and three shipped test machines
that get a role. Categories use the `mod-tags.json` keys (tech, processing, power, storage,
logistics, automation, magic, farming, food, exploration, combat, mobility, tools, building,
decoration) plus `transport`, proposed in D1.

**Which file is the truth.** Shipped machines live in
`017-progression-model/machines.json` (added by spec 029) (format
`arffornia.machine-catalogue/1`, spec 029), read by the checker. This page's
[`machines.json`](031-machine-catalogue/machines.json) (format `arffornia.machine-catalogue-plan/1`)
lists planned machines, planned drives of shipped machines and the component families. The checker
does not read it. When a machine ships, its entry moves to the 017 file in the same PR.

## Goals

- As few machine types as possible, each a real process, together serving every mod category.
- Machine function fits its products, and the model and GUI show that function.
- Every Arffornia component has a base route that a single-mod player can make at its stage, from
  vanilla items, Arffornia items and the [neutral inputs](#neutral-inputs) (029 X1, X2). Multi-mod
  routes are optional and bounded by 029's gain bands (X5), never faster per output (X6).
- Every machine runs on a neutral drive, and no base recipe needs another mod's energy (owner
  2026-12-16, 029 D1, M1, M2).
- One planned-machine file ([`machines.json`](031-machine-catalogue/machines.json)) next to the
  shipped catalogue of 017, so categories are derived and never hand-copied.
- Close the slice: the [slice mod set](#slice-mod-set) reaches the stage 2 Relay Core.
- A group of friends playing 2 h evenings sees progress every evening ([time budget](#time-budget)).

## Non-goals

- Final numbers. Counts and times below are first values for the editor and the proof run.
- Replacing pack machines. Arffornia machines make only Arffornia components; pack keystones keep
  their recipe types and take one Arffornia input (log 2026-12-08).
- Speed or energy upgrades (log 2026-12-08: no buff over vanilla). Upgrades add capabilities.
- Models. Each new machine gets a process sheet, then a concept round, then Blockbench, like the
  Assembler (log 2026-12-16).
- Hidden-discovery alternates. Alternatives are visible to every player from the start (owner
  2026-12-16, 029 X10).
- Cross-mod rules and lints. Spec 029 owns them; this page only adds a few lint proposals
  ([Proof](#static-generator-and-checker)).
- Specifying stages 3 to 11 in this spec.

## Rules every card follows

Rule numbers X, M and K are those of spec 029 ([docs#185](https://github.com/Arffornia/docs/pull/185)). "This page" marks a rule 029 does not have.

| Rule | Source | What it means for a machine |
|---|---|---|
| One physical operation per machine | owner vision 2026-12-16, 029 M3, M4 | All recipes of a machine use its process; its products span categories |
| Neutral drive, several sources | log 2026-12-09 (1)(2), 2026-12-16, 029 M1, M2 | One drive position; firebox, FE port or kinetic port; same craft time on each ([Drives](#drives)) |
| Alternates pay in another currency | 029 X3, X4, log 2026-12-09 (3) | Another mod's input, fluid or drive; machine-only, never at the crafting table |
| Bounded gain, shown on the recipe | 029 X5, X6, X13 | Gain is raw cost per output, `R_base / R_alt`. Bands: 1.15-1.5 for one extra currency, 1.5-2.0 for two or more, 1.0-1.5 for `skip_step`, cap 2.0. Chain gain per 029 (`alt_chain_gain`). Never faster per output. Saving badge in JEI and the graph |
| No dead alternates | 029 X9 (`why`) | Each alternate names the situation where it wins |
| Upgrades inherit | this page, log 2026-12-08 | An upgrade station adds a recipe family; old recipes keep working; no speed |
| Lock only interesting steps | log 2026-12-09 (4) | Components are never gated themselves; the keystone that uses them is the gate |
| Never break own mechanics | R4, log 2026-11-28 | Magic altars and rituals keep their types; Arffornia parts replace inputs only in crafting-table keystones |
| Caps on scalable shapes | log 2026-11-29 | Only the kilns, the Tunnel Kiln, the Settling Tank and the accelerator scale, with caps |
| Art | log 2026-12-16 and 2026-12-17 | Realistic mechanics; no glow or emissive light; no conveyor belts in tier-1 machines; low silhouette, nothing tall and busy on top; screens follow the game screens direction (direction A with B's glass tank gauge, owner 2026-12-17, [docs#190](https://github.com/Arffornia/docs/pull/190)); the earlier "vanilla grey frame, animated diagram" direction is superseded |
| Team ownership | log 2026-12-09 | Machines belong to a team (D9). A team may build as many of each machine as it can pay for; there is no per-team cap |
| Player-facing names only | this spec | The C1-C22 family numbers are design labels. Players see item names, never a C-number |

### Neutral inputs

A base route may use these without counting as a forced mod. They are what 028 already ships on.

| Input | Why it is neutral |
|---|---|
| Ore ingots by `c:` tag: `c:ingots/tin`, `c:ingots/zinc` (plus `create:zinc_ingot`, missing from the dump's tag), `c:ingots/lead`, `c:ingots/silver` | Any mod's ore smelted in a vanilla furnace gives them (028 open paths: Mekanism, Create, Railcraft, Project Red, IE, Occultism ores). The player needs the ore, not the mod's mechanic |
| `create:shaft`, `create:cogwheel` | Already in shipped 028 recipes (bushed hub, steel gear). Create is the pack's tutorial mod; these are crafting-table items |
| Flagship ingredients of 026: `create:crushed_raw_osmium` (Relay Core), `mekanism:clump_osmium` (Matrix Core) | Owner decision 2026-12-09 (Noyau N2/N7) |
| The stage 1 basics as shipped: drive core, osmium lattice, charged lens | Known limit, out of scope: they already need Create andesite alloy and iron sheet, Mekanism osmium, and AE2 certus or a Mystical Agriculture prosperity shard (026). Stage 2 recipes take them as finished items. Re-deriving them is a follow-up for 026 |

"No forced mod" in this spec means **no forced mod mechanic**: a base route never needs another mod's
machine, power or ritual. Neutral inputs are allowed. In 029 terms, base inputs from a mod not open
at the stage raise `base_forces_mod` (warning) unless they are decided inputs. Which neutral inputs
become decided inputs is 029 D11.

### Drives

One drive position per machine (028). The player places one drive block there.

**Swapping a drive needs no Wrench.** The controller checks the drive position when a craft starts;
the Wrench is only used to form the structure once. A craft in progress finishes on the old drive's
budget. Task 3 adds a GameTest for this.

**Craft time is the same on every drive** (200 t, 10 s, for every stage 2 recipe). Drives differ only
in what they cost per craft and what they need around them:

| Drive block | Available | Cost per 200 t craft | Its niche |
|---|---|---|---|
| `arffornia:firebox` | stage 1 | vanilla burn rate: 1 coal or charcoal = 8 crafts | No infrastructure. The bootstrap and the "I just placed it" choice. Neutral |
| `arffornia:energy_input_port` | stage 1 | 2,000 FE (10 FE/t) | Any mod's FE, delivered by cable from anywhere. Neutral (029 `fe`) from the first stage where FE generators of two mods are reachable: stage 2 on the 16 Dec dump |
| `arffornia:kinetic_input_port` | after Water power | 32 RPM minimum; load 4 SU per RPM, so 128 SU at 32 RPM | Free running cost once a Create line exists. Needed by alternatives with `drive: {type: rotation}`. Create only, so never neutral |
| `arffornia:source_coupling` (new, small) | after the slice, Ars Nouveau only | 200 Source from an adjacent jar | 029 drive `source`, built after the slice (029 D5 A, item b4). Magic flux as a drive (log 2026-12-09 (1)). A plain brass pipe coupling, no glow |
| `arffornia:steam_inlet` (new, small) | stage 3, direction | 2,000 mB `c:steam` (10 mB/t) | Any mod's steam; the "steam hammer" story. Not a 029 drive type yet: adding `steam` is part of its stage 3 spec |

Drive keys follow 029: `firebox`, `fe` (the energy port), `rotation` (the kinetic port), `source`.

**Kinetic is cheapest for a Create player, on purpose.** A water wheel line costs nothing per craft.
That is the reward for running Create (log 2026-12-09 (3)), and it does not make the other drives
dead: the firebox and FE stay the only drives for a player without Create, and every base recipe
runs on them. The firebox on the stage 2 machines needs an owner decision ([Q8](#decisions-needed)).

**Recipe field `drive`** (029: `drive: {type, min_rpm?}`, types `firebox`, `fe`, `rotation`,
`source`). A base recipe never has one: an Arffornia machine never requires another mod's energy in its
base recipe (owner 2026-12-16, 029 D1), checked by `base_needs_drive` (error). An alternative may.
Brian's example, "a machine that needs Create rotation plus another mod's material", has no stage 2
recipe yet: [Q9](#decisions-needed) proposes one to spec 029.

### Fluids, byproducts and what the player sees at stage 2

A stage 2 player may have no pipe mod. Every machine therefore works with buckets alone.

| Concern | Rule |
|---|---|
| Fluid in | Each fluid tank has a bucket slot pair in the GUI (full bucket in, empty out). **Water is free:** a water source block next to the fluid port fills the water tank, like an infinite source |
| Fluid out | A bucket slot in the output column; or the fluid port block at a named position on the structure, which any pipe (Create, Mekanism, Pipez) can pull from |
| Fluid count | No stage 2 recipe takes more than one input fluid. The Reaction Vat has one input tank (water) and one output tank; the Forge Press one input tank (water). The framework screen shows only tank 0 today (`MachineBlockEntity.menuTank`), so task 3 adds an input and an output tank on the screen, each with its bucket slots |
| Byproducts | Only the Forge Press makes one at stage 2: **mill scale**, on hearth recipes. Its sink: Smelter, 4 mill scale + 1 charcoal → 1 iron ingot (iron oxide reduced by carbon). The byproduct slot has a "void" toggle in the status tab, so a full slot never stops the machine unless the player chose to keep it |
| Item out | The output slot also pushes into a container next to the item port |
| Recipe display | JEI and the Routes tab list the **base route first**, then every alternative. All are visible to every player from the start (owner 2026-12-16, 029 X10). An alternative whose currency is not reachable yet is shown greyed with the stage that opens it. None is hidden or folded away. The website graph shows the same |

### How a machine and an upgrade become available

- A machine's **controller block** has a crafting-table recipe wrapped in `arffornia:staged`, gated by
  the team reaching the machine's stage. If the lock only supports milestone gates today, task 3 adds
  a stage gate. Arffornia machines open with their stage and are never a generator gate (028).
- An **upgrade station** is one structure block at a named position of the multiblock, with its own
  staged recipe. Placing it and re-forming with the Wrench adds its recipe family. GameTest: every
  older recipe still runs with the upgrade present (upgrades inherit).
- Forming the Forge Press and the Reaction Vat is each a small **first-use milestone** of the
  Arffornia graph: deliver one forged axle, then one jar of nutrient solution (unlock by doing,
  ADR 0017). These are the
  mid-stage 2 reward beats.

## The catalogue at a glance

| # | Machine | Process (real technology) | Makes | Stage | Scope |
|---|---|---|---|---|---|
| M1 | Smelter | Kiln heat: pyrolysis, cementation, crucible melts | wood tar, blister and crucible steel, galena; iron back from mill scale | 1 | shipped (+1 recipe) |
| M2 | Alloy Furnace | Linked kilns, one metal each, joined by channels | gunmetal; later bearing bronze, constantan, superalloys | 1 | shipped |
| M3 | Assembler | Walking beam: hearth, tilt hammer, lever press, tar and wax pots | light parts: hubs, gears, wire, thermopile, detector, voltaic pile, Gramme dynamo, polymer plate, energy lattice | 1 | shipped (+4 base recipes) |
| M4 | **Forge Press** | Reheat hearth, rolling stand, hydraulic press, quench trough | heavy metal parts: axles, soft iron rings, press-fit machine core packs; later plates, frames, springs | 2 | **specified** |
| M5 | **Reaction Vat** | Copper digester, fermenting tub, pot still, filter pan | reagents: vinegar, nutrient solution, tinctures, steeped growth matrix; later glue, varnish, rubber | 2 | **specified** |
| M6 | Engraving Bench | Lapping wheel, pantograph engraver, etching tray | precision parts: signal plates, lenses, cut gems | 3 | direction |
| M7 | Tunnel Kiln | Continuous firing on kiln cars | ceramics: insulators, refractories, lens blanks | 3 | direction (shipped test machine) |
| M8 | Settling Tank | Gravity separation | clarified fluids, slag, salt cake | 3 | direction, optional (shipped test machine) |
| M9 | Particle Accelerator | Beam ring with detectors | exotic products | 8-11 | direction (shipped mechanics) |
| S1 | Heliostat Field + Steam Turbine | Concentrated solar heat to steam | FE and `c:steam` (drive, not parts) | 6 | shipped test machine |
| S2 | Space Elevator | Delivery, not production | milestones, Noyau modules | from start | shipped |

At stage 2 a player meets five production machines (M1-M5), three drive blocks and no upgrade
station.

## Stage 2, specified

### Stage 2 basics: machine base recipes

The basics and their ids in [`basics.json`](017-progression-model/basics.json) do not change, and
deliveries keep asking for them (log 2026-11-28: 1-2 basics plus 1 intermediate of the mod). Each
basic gets a **machine base recipe**, as spec 029 plans (b2, b5, D11 A: "move the hand basics into
machines"). The polymer plate is 029's own example E7 and is copied here unchanged; the other three
follow its pattern. The shipped crafting recipe becomes a machine alternative where it fits a 029
band, else it is dropped ([Q3](#decisions-needed)).

| Basic (id unchanged) | Machine base recipe, 200 t | Shipped recipe (fate per Q3) | Machines a player needs |
|---|---|---|---|
| `arffornia:polymer_plate` | **M3** lever press, 029 E7: 3 paper + 100 mB wood tar → 1 | 2 IF plastic + 1 iron plate (029 E7 B: moved into the Assembler, on hold until 029 a3b) | M1 (tar), M3 |
| `arffornia:energy_lattice` | **M3** lever press: 2 voltaic pile + 2 osmium lattice → 1 | AE2 energy cell + Oritech battery + 2 osmium lattice | M2, M3, M5 |
| `arffornia:machine_core_pack` | **M4** press-fit: 1 Gramme dynamo + 1 steel gear + 2 drive core → 1 | Oritech machine core + Oritech motor + 2 drive core | M1, M2, M3, M4 |
| `arffornia:growth_matrix` | **M5** tub (steep): 2 nutrient jar + 2 crops (same crop list as today) + 1 charged lens → 1 | 4 inferium essence + 2 IF fertiliser + 2 crops + 1 charged lens | M5 |

Osmium lattice, drive core and charged lens are stage 1 basics, unchanged (026). Every persona builds
the Forge Press and the Reaction Vat at stage 2: they are the shared stage 2 machines, as the
Assembler is at stage 1. What is never forced is another mod's mechanic.

### New items (stage 2)

Draft rows: [`items.jsonl`](031-machine-catalogue/items.jsonl), recipes in
[`recipes.jsonl`](031-machine-catalogue/recipes.jsonl). Every base recipe is 200 t. An alternative
takes at least its base's time per output (029 X6, `alt_speed`), so a bigger batch takes longer.

| Id | English | French | Machine and base recipe |
|---|---|---|---|
| `forged_axle` | Forged axle | Essieu forgé | **M4** hearth → rolls → press → quench: 2 crucible steel ingot + 100 mB water → 1, + 1 mill scale |
| `soft_iron_ring` | Soft iron ring | Anneau de fer doux | **M4** hearth → rolls (ring rolling, slow-cooled, no quench): 4 iron ingot → 1, + 1 mill scale |
| `mill_scale` | Mill scale | Calamine | M4 byproduct; **M1**: 4 mill scale + 1 charcoal → 1 iron ingot |
| `gramme_dynamo` | Gramme dynamo | Dynamo de Gramme | **M3**, base machine (no upgrade): 1 soft iron ring + 4 waxed wire + 1 gunmetal ingot → 1 |
| `vinegar` (fluid), `vinegar_bucket` | Vinegar | Vinaigre | **M5** hopper → tub → filter: 4 sugar + 1,000 mB water → 1,000 mB |
| `voltaic_pile` | Voltaic pile | Pile voltaïque | **M3**: 2 copper ingot + 1 zinc ingot (`c:ingots/zinc` or `create:zinc_ingot`) + 2 paper + 250 mB vinegar → 1 |
| `nutrient_jar` | Nutrient jar | Bocal nutritif | **M5** hopper → digester → tub → filter: 2 bone meal + 1 rotten flesh + 2 glass bottle + 500 mB water → 2 |
| `distilled_tincture` | Distilled tincture | Teinture distillée | **M5** hopper → digester → still: 4 `#minecraft:small_flowers` + 2 glass bottle + 500 mB water → 2 |
| `brine` (fluid), `brine_bucket` | Brine | Saumure | **M5**, only for the brine pile alternative: 2 `mekanism:salt` + 1,000 mB water → 1,000 mB |
| `forge_press_controller`, `reaction_vat_controller` | controllers | contrôleurs | crafting table, staged at stage 2 |

**Count:** 7 new items, 2 fluids with their 2 buckets, 2 blocks. Shipped machines gain 5 base
recipes: M1 iron from mill scale (1); M3 Gramme dynamo, voltaic pile, polymer plate, energy lattice
(4). The `source_coupling` block comes after the slice (029 D5).

Why these processes:

- **Soft iron ring.** Gramme's 1871 ring core was soft iron wire: soft iron loses little to
  hysteresis. Hardened steel would be wrong, so the ring is rolled and slow-cooled, not quenched.
- **Polymer plate.** Paper bonded with wood tar on the Assembler's lever press, like Pertinax (1910s);
  the canvas core of 029 E7 A is Tufnol. Spec 029 owns the recipe.
- **Machine core pack.** The gear and the dynamo are press-fitted onto their shafts: the Forge Press's
  hydraulic press, without the hearth.
- **Voltaic pile on vinegar.** Volta's 1800 pile used brine or dilute acid between copper and zinc
  discs. Vinegar from fermented sugar is the base; brine is the Mekanism alternate.
- **Tincture.** A plant digest distilled in a pot still: an alchemist's tool, which gives the magic
  player a product of their own on the vat.

### Stage 2 alternates

Gain follows spec 029: `R_base / R_alt`, raw cost per output, priced with 029's raw cost `R`. The
band depends on the count of extra currencies (another mod's item or fluid, or a drive other than the
firebox). Gains are **to compute with `alternatives.py` ([docs#187](https://github.com/Arffornia/docs/pull/187))**
before Mods task 4 starts, and each recipe is retuned into its band then. Only the two 029 E7 rows
have computed values, from 029. Times scale with the batch (`alt_speed`).

| Recipe | Replaces | With | Extra currencies | Target band (029) | Gain | Mods | Wins when |
|---|---|---|---|---|---|---|---|
| `assembler/polymer_plate_canvas` (029 E7 A) | 1 of 3 paper | 1 `farmersdelight:canvas` + 2 paper + 100 mB tar → 2 in 400 t | 1 | 1.15-1.50 | 1.17 (029) | farmersdelight | A Farmer's Delight straw farm. Canvas-cored Tufnol |
| `assembler/polymer_plate_plastic` (029 E7 B) | paper and tar | 2 `industrialforegoing:plastic` + 1 `#c:ingots/iron` → 1 | 1 | 1.15-1.50 | 1.40, pack 0.77 (029); on hold until 029 a3b | industrialforegoing | Not in the slice |
| `forge_press/forged_axle_mod_steel` | 2 crucible steel per axle | 4 `#c:ingots/steel` → 3 in 600 t | 1 (`why: skip_step`) | 1.00-1.50 | to compute (docs#187); priced at the cheapest steel filler (`alt_cheap_filler`) | mekanism, immersiveengineering, oritech or railcraft | A steel mod already runs; skips the Smelter steps |
| `assembler/voltaic_pile_canvas` | 2 of 4 paper | 1 `farmersdelight:canvas` + 2 paper, 4 copper, 2 zinc, 500 mB vinegar → 3 in 600 t | 1 | 1.15-1.50 | to compute (docs#187). **Retuned** from 4 canvas to the 029 E7 A pattern: canvas costs 4 straw, so 4 canvas fell below the band | farmersdelight | Canvas holds more electrolyte; thinner cells |
| `assembler/voltaic_pile_brine` | 250 mB vinegar | 200 mB brine | 1 | 1.15-1.50 | to compute (docs#187). **Flag:** only the electrolyte gets cheaper, so the gain is likely below 1.10 (`alt_gain_band` warning). Retune or drop | mekanism | Mekanism salt is plentiful from its evaporation; saves sugar |
| `reaction_vat/nutrient_jar_compost` | bone meal + rotten flesh | 1 `farmersdelight:organic_compost`, 3 out in 300 t | 1 | 1.15-1.50 | to compute (docs#187) | farmersdelight | A Farmer's Delight compost line |
| `reaction_vat/nutrient_jar_essence` | bone meal | 2 `mysticalagriculture:fertilized_essence`, 3 out in 300 t | 1 | 1.15-1.50 | to compute (docs#187); essence comes from a multiplier recipe, so `alt_cheap_filler` re-prices it | mysticalagriculture | A Mystical Agriculture farm |
| `reaction_vat/tincture_sourceberry` | flowers | 4 `ars_nouveau:sourceberry_bush` (the berry item), 3 out in 300 t | 1 | 1.15-1.50 | to compute (docs#187) | ars_nouveau | Berry bushes around the Ars base |
| `reaction_vat/tincture_essence` | 4 flowers | 1 Ars essence (air, earth, fire, water, abjuration, conjuration, manipulation), 3 out in 300 t | 1 | 1.15-1.50 | to compute (docs#187); essences cost Source and a gem, so it may land low | ars_nouveau | A player with spare Source |

Canvas and brine are separate pile recipes, so they never combine in one craft. The Gramme dynamo has
no stage 2 alternate; that is allowed (029 X9 asks a `why` of each alternative, not an alternative for
each component). Rows that need Mekanism (brine pile, mod steel axle) or Mystical Agriculture
(essence nutrient) are in the slice only if [Q10](#decisions-needed) keeps those mods.

**Renewable inputs.** A farm makes its drops for free after setup. Spec 029 has no separate cap for
them: the one-currency band (at most 1.5) already bounds a single farm input, and only a second
currency can reach 2.0. The base route stays complete for everyone else.

### M4 · Forge Press (new, specified)

| Field | Value |
|---|---|
| **Role** | **Heavy, hard metal parts** that hold load, pressure or wear, and press-fit assemblies. Brian's "heavy hammer" |
| **Process** | Hot forging and rolling: a billet is reheated, rolled, pressed in dies, then quenched. Bramah's hydraulic press (1795), Nasmyth's steam hammer (1839). Cold press-fitting of gears and rotors onto shafts |
| **Stations** | 1 reheat hearth (the drive shows here), 2 two-high rolling stand, 3 four-column hydraulic press with die set, 4 quench trough. Transfer: a low tong carriage on a floor rail, no belt |
| **Stations per recipe** | Each recipe has a `stations` field; the part visits only those and the GUI diagram animates only those. Axle: all four. Ring: hearth, rolls. Machine core pack: press only |
| **I/O** | 3 items + 1 fluid (water) → 1 item + 1 byproduct (mill scale, voidable) |
| **Drives** | firebox (fires a small boiler for the pump), FE (electric pump), kinetic (pump shaft); `steam_inlet` at stage 3 |
| **Stage, cost** | 2. 8 crucible steel ingot, 2 steel gear, 2 bushed hub, 1 crusher jaw (the die), 24 bricks, 1 firebox. A second press costs the same, about 20 minutes of Smelter and Assembler time for a stage 2 team |
| **Products (stage 2)** | forged axle, soft iron ring, machine core pack |
| **Products (direction)** | forged gear blank (C2 alternate), pressure plate (C9), steel angle (C10), spring steel (C11) |
| **Upgrades (direction)** | stage 4 closed-die set: precision forgings; stage 6 steam hammer head: large forgings. No speed |
| **Visual brief** | Low and heavy, about 5 x 3 x 3. Dark iron press columns no taller than the hearth chimney. The hearth shows fire through its door as a texture, not emissive. The rolling stand shows its gear train on the side. The quench trough is a water texture with a steam puff particle on each stroke. Read from the front: fire, roll, press, cool. GUI: the part moves through its stations, with a pressure gauge in the status tab |

### M5 · Reaction Vat (new, specified)

| Field | Value |
|---|---|
| **Role** | **Chemicals and reagents**: electrolytes, solutions, tinctures. The bridge machine for farming, food and magic. Magic and farm materials are better inputs, never required ones |
| **Process** | Wet chemistry from 1680 to 1850: Papin's steam digester, fermenting tub, pot still with worm condenser, filter pan |
| **Stations** | 1 charging hopper with millstone, 2 copper digester with stirrer and lever safety valve, 3 wooden fermenting tub, 4 pot still with a flat worm condenser in a water trough, 5 filter pan. Per-recipe `stations` as on M4 |
| **I/O** | 3 items + 1 fluid (water) → 1 item + 1 fluid. One input tank, one output tank, each with bucket slots. No byproduct at stage 2 |
| **Drives** | firebox (under the digester), FE (heater), kinetic (stirrer); `source_coupling` after the slice (029 D5); `steam_inlet` at stage 3 |
| **Stage, cost** | 2 (the magic branch opens at stage 2, log 2026-11-28). 16 copper ingot, 4 gunmetal ingot, 2 bushed hub, 1 thermopile (temperature gauge), 4 glass, 16 bricks, 1 firebox |
| **Products (stage 2)** | vinegar, brine (alternate), nutrient jar, distilled tincture, growth matrix |
| **Products (direction)** | animal glue, tannin, varnish (stage 3); rubber, propellant (stage 4); photoresist (stage 5) |
| **Upgrades (direction)** | stage 4 autoclave lid (vulcanising); stage 5 photoresist line |
| **Visual brief** | Low copper and wood apparatus, about 4 x 3 x 3. Squat pot still, not a column. Condenser coil flat in a trough. Wooden tub with iron hoops. Copper with patina, dark wood, brick base. Fluids are matte textures, seen through one small sight glass. Steam puffs from the safety valve. GUI: hopper → digester (temperature needle) → tub (bubbles) → still → drip into the output flask |

### Shipped machines at stage 2

| Machine | Change |
|---|---|
| M1 Smelter | +1 recipe: iron from mill scale. Products and drives as shipped |
| M2 Alloy Furnace | none. Batch is shipped behaviour: `maxBatch = kilns / max(2, ingredient count)` (`AlloyFurnaceBlockEntity`). Gunmetal has 3 ingredients, so 4 kilns run 1 batch of 8 ingots and 6 kilns run 2. It is the throughput cap of a scalable shape (log 2026-11-29), not a per-craft chore |
| M3 Assembler | +4 base recipes: Gramme dynamo, voltaic pile, polymer plate, energy lattice (+ alternates). The winding jig (stage 4, direction) adds enamelled and HV coils, not the first dynamo |

### Time budget

First estimates for a team that starts stage 2 with stage 1 done, to check in the playtest. Craft
time is 10 s; one machine of each kind; "evening" is a 2 h group session of 2-4 players.

| Step | Target | How it is reached |
|---|---|---|
| Build the Forge Press | 20-30 min | 8 crucible steel = 8 Smelter crafts (blister then crucible); 2 steel gears and 2 hubs on the Assembler; bricks |
| Build the Reaction Vat | 15-20 min | copper and gunmetal from stage 1 stock, one thermopile |
| First part after forming | under 5 min | The first-use milestone asks for one item; the base recipe uses stock items |
| One Relay Core (2 polymer plate, 2 energy lattice, 2 machine core pack, 1 growth matrix) | about 26 machine crafts | M3: 2 plates, 2 lattices, 4 piles, 2 dynamos, 2 gears, 2 wire = 14; M4: 2 rings + 2 core packs = 4; M5: 1 vinegar + 1 nutrient + 1 growth matrix = 3; M1: 3 blister steel + 1 tar = 4; M2: 1 gunmetal batch (8 ingots, 2 used) = 1 |
| Stage 2 module (about 63 Relay Cores, 026) | about 4.4 machine-hours: M3 about 147 min, M1 about 40 min, M4 about 42 min, M5 about 32 min, M2 about 3 min | With machines running in parallel, one Assembler bounds the wall clock at about 2 h 30 min; a second Assembler brings it near 1 h 15 min |
| Stage 2 for a 4-player group | 2 evenings, with a second Assembler | Evening 1: both machines built and first-use milestones (two reward beats). Evening 2: run the basics on two Assemblers while members do their mod milestones. Fits the 4 h stage 2 pacing (log 2026-11-28); with one Assembler the basics spill into a third evening |

Raw gathering (iron, sugar, bones) is not in these figures. Task 6 replaces them with the throughput
register's numbers.

## Direction: stages 3 to 11 (not specified)

These show the catalogue's reach. Each machine gets its own spec, with item ids and recipes, before
work starts. Numbers are placeholders.

### M6 · Engraving Bench (stage 3)

Precision parts: etched signal plates (C3), ground lenses (C19), cut gem facets (C20), escapements
(C11). Process: a cast-iron lap with slurry, a pantograph that copies a master template at reduced
scale, an acid tray. Small, about 3 x 2 x 3: a workshop bench, not a factory; AE2's inscriber is the
reference for delicate work. Alternates: AE2 charged certus substrate (target 1.5), Project Red silicon
(`projectred_core:silicon`, 1.5x), AE2 certus or Ars source gem lens blanks (1.5x).

**Master templates.** The first template has no bootstrap loop: the Forge Press presses a blank
master plate, then the Bench engraves it freehand with a diamond stylus and **no template input**.
Later copies use a template and are cheaper. This is a crafted variant of a one-off exploration gate (the research said
"found once with a locator"). Templates are items; gifts between teams are not controlled (log
2026-12-09), so teams may trade them. That is accepted: a template only saves one freehand craft.

### M7 Tunnel Kiln, M8 Settling Tank, M9 Particle Accelerator

| Machine | Direction |
|---|---|
| M7 Tunnel Kiln | Ceramic insulators (C21), refractories, lens blanks. Stage 3 instead of 022's stage 5: insulators are first needed there; 022 is amended when this is specified. Kiln cars on rails, never a belt. Drive: FE today; the firebox at the entry depends on Q8 |
| M8 Settling Tank | Optional doubler: no component needs it. Clear brine and salt cake from M5 brine; slag from lava for slag wool. Its doubling counts in the chain gain (029 `alt_chain_gain`), so it applies only to byproduct outputs with no other alternate |
| M9 Particle Accelerator | Exotic products for stages 8-11 (spec 022). FE only: an endgame energy is a fair gate at stage 8 |

### Component families (direction beyond stage 2)

| # | Component | Machine | Stage | Base route | Alternates |
|---|---|---|---|---|---|
| C2 | Steel gear | M3 (shipped), M4 blank | 2 | shipped 028: 3 blister steel + `create:cogwheel` (neutral) | forged gear blank from M4: 1.5x per blister steel (another machine) |
| C3 | Etched signal plate | M6 | 3 | galena + gunmetal plate (both need lead and tin, neutral) | AE2 charged certus 1.5x; Project Red silicon 1.5x |
| C5 | Animal glue | M5 | 3 | bones + water | `farmersdelight:ham` (bone-in) 1.5x |
| C6 | Tannin | M5 | 3 | bark from logs | `farmersdelight:tree_bark` 1.5x |
| C7 | Varnish | M5 | 3 | wood tar + vinegar | IE creosote 1.5x |
| C9 | Pressure plate, riveted shell | M4 + M3 riveting station | 3 | crucible steel plate | `#c:ingots/steel` 1.5x |
| C10 | Structural frame | M4 + M3 riveting station | 3 | forged steel angle + rivets | `#c:ingots/steel` 1.5x. Not machine frames of IF, Ender IO or Oritech: those are keystones that would consume C10 (`alt_circular`, proposed below) |
| C11 | Spring and escapement | M4 (hearth → coil on the rolling stand → quench) + M6 | 3 | spring steel + gunmetal wheel | `create:precision_mechanism` 1.5x |
| C14 | Magnetised needle and core | M1 lodestone coil + M3 | 3 | iron + lodestone | Create zinc bimetal 1.25x |
| C15 | Rubber seal | M5 autoclave + M3 | 4 | vulcanised plant latex | IF latex, Tree Tap, Productive Trees resin 1.5x |
| C16 | Propellant charge | M5 + M2 | 4 | charcoal + gunpowder, gunmetal casing | Mekanism sulfur 1.5x |
| C18 | Photoresist | M5 | 5 | varnish + silver salts (`c:ingots/silver`, neutral) | IE silver 1.25x |
| C19 | Ground lens | M7 blank + M6 | 3 | glass blank, lapped | AE2 certus, Ars source gem, MA prosperity shard 1.5x |
| C20 | Cut gem facet | M6 | 3 | diamond or emerald | Ars source gem, Forbidden Arcanus crystal 1.5x |
| C21 | Ceramic insulator | M7 | 3 | clay + quartz | IE coke-oven brick furniture 1.5x |
| C22 | Exotic products | M9 | 8-11 | spec 022 | none |

The stage 2 families (C1 forged axle, C4 Gramme dynamo, C8 voltaic pile, C12 nutrient solution,
C13 tincture, C17 polymer plate) are specified above.

## Categories to machines

The generator derives each machine's **serves** set from the **main tag** of each graph that consumes
its products, not from every tag of a mod (Create alone has five). The table counts **base routes
only**; alternates do not add coverage.

| Category | Base-route machines | Families | Example consumers | Gate kind |
|---|---|---|---|---|
| tech, processing | M1, M2, M3, M4, M7 | C1, C2, C9, C10, C21 | Mekanism enrichment chamber, IE metal press, Oritech machines | keystone input |
| power | M3, M4, M7 | C1, C4, C8, C21 | Create windmill bearing, Mekanism heat generator, Extreme Reactors | keystone input |
| storage | M3, M6 | C3, C8, C10 | AE2 drive and controller, RS controller | keystone input |
| logistics | M5, M6 | C3, C15, C17 | XNet, Integrated Dynamics, fluid pipes | keystone input |
| automation | M3, M4, M6 | C2, C3, C11, C17 | CC: Tweaked, Create mechanical crafter, Modular Routers | keystone input |
| magic | M5, M6 | C13, C20 | Ars scribe's table, Iron's inscription table, Occultism bowls | crafting-table keystones only; rituals and altars keep their milestone lock (R4) |
| farming | **M5 only** | C12 | Mystical Agriculture infusion inputs, IF sower, IE cloche | keystone input |
| food | **M5 only** | C12 | Farmer's Delight rich soil line | milestone gates on the farm chain, never on the cooking pot |
| exploration | M1, M6, M7 | C14, C19, C21 | Stellaris rockets, compasses | keystone input |
| combat | M2, M5 | C16 | Mekanism turrets, spell gear | keystone input |
| transport (new tag) | M3, M4 | C1, C15 | Create bogey, Railcraft locomotive | keystone input |
| mobility, tools | M4, M6 | C11, C14, C20 | Iron Jetpacks, Mining Gadgets | end-use: unlock or reward only |
| building, decoration | none | C7 as reward | | never gated |

Farming and food rely on one machine. That is honest and acceptable: the Reaction Vat is the
chemistry machine, and farm products are chemistry. The Settling Tank and the Create harvester were
counted before; they no longer are (one is optional, the other is a Create graph).

## Alternatives across the catalogue

Target bands are 029's, by count of extra currencies.

| Pattern | Example | Currency paid | Target band |
|---|---|---|---|
| Another mod's better input | Ars essence in the tincture | imbuement chamber runs (Source, gems) | 1.15-1.5 |
| Another mod's renewable input | Farmer's Delight compost in the nutrient jar | a compost line | 1.15-1.5 |
| A drive plus a second mod's input (`drive`) | canvas polymer plate on a Create-driven Assembler ([Q9](#decisions-needed), proposed to 029) | a Create line and a Farmer's Delight straw farm | 1.5-2.0 |
| Later machine, cheaper old part | stage 5 photo-etched plate instead of stage 3 engraving | a stage 5 upgrade | 1.0-1.5 (`skip_step`; a relief beat, rule C2; may open later than its base, 029 X11) |

The base-route stage never changes with or without alternates; the proof shows the same stages both
ways (028 method).

## The slice on this catalogue

### Slice mod set

Decided (log 2026-12-16): `create`, `ae2`, `ars_nouveau`, `farmersdelight`, plus their required
libraries. **Carry-ins pending [Q10](#decisions-needed):** `mekanism` and `mysticalagriculture`.
Shipped stage 1 content needs them (osmium lattice, gunmetal tin, the Matrix Core flagship, a
prosperity shard route for the charged lens), so the slice cannot reach the Relay Core without at
least Mekanism today. Two slice alternatives need Mekanism: `assembler/voltaic_pile_brine` and
`forge_press/forged_axle_mod_steel`; one needs Mystical Agriculture: `reaction_vat/nutrient_jar_essence`.
Nothing else may be needed to reach the Relay Core.

| Stage | Machines | What the slice shows |
|---|---|---|
| 1 | M1, M2, M3 (shipped) | Seed Core as today (026) |
| 2 | **M4 Forge Press, M5 Reaction Vat** | The four basics on their machine base recipes; the Relay Core. Ars: tincture from essences or sourceberries. Farmer's Delight: canvas polymer plate (029 E7 A), canvas piles, compost nutrient. If Q10 keeps them: Mystical Agriculture essence nutrient; Mekanism brine piles and mod steel axles. Brian's combo only if Q9 is accepted |

M6 and the `source_coupling` drive (029 D5) are not in the slice proof.

## Showing mod categories on the website and in the graph

What exists on Website `main` today: `/mods` has tag chips and search (`resources/js/mods.ts`, built
from `mod-tags.json` by `RefreshModCatalog`). The graph viewer has a tag filter bar and groups rows
by a graph's main tag (`packages/progression-graph/src/tags.ts`). Machines and components carry no
category, there is no colour per category, and alternates are not drawn.

| # | Proposal | Where | Effort |
|---|---|---|---|
| D1 | **Fix the tag data.** Drop `botania`, `bloodmagic` and `ars_additions` (not in the pack). Tag the about 45 untagged content mods (machine inventory, section 2.4). Add `transport` for carts, trains and rockets, separate from `mobility` for the player. Keep the key `farming`, shown as "Agriculture" in labels | docs `mod-tags.json`, then `RefreshModCatalog` | S |
| D2 | **One colour and one pixel icon per category**, defined once in the UI framework tokens (018). Icons carry the meaning so colour is never alone. Muted hues that sit in the vanilla panel of the game screens direction | Website `packages/progression-graph`, ArfKit tokens | S |
| D3 | **Graph rows**: a category stripe and icons on each row header. **Nodes**: a thin left stripe in the graph's main category colour | Website graph package | S |
| D4 | **Machines in the snapshot**: a `machines` list from the 017 `machines.json` (029 `machines` field). Each milestone with `gate_mode: machine` shows a machine badge. **Serves** is derived from consuming graphs' main tags | docs generator, Website | M |
| D5 | **Routes panel** per component: base route first, then each alternate with mod chips, drive and gain badge. Dashed edges only in that panel, so the spine stays readable (log 2026-12-08) | Website graph package | M |
| D6 | **A `/machines` page** from the unified guide source (021): one card per machine. Each `/mods` card gains "Arffornia parts it uses" | Website, guide | M |
| D7 | **In game**: JEI gain badge and alternate mods in the tooltip; the Routes side tab as in [Fluids, byproducts and what the player sees](#fluids-byproducts-and-what-the-player-sees-at-stage-2). No category colours in game | Mods | S |

Category is a filter and a reading aid, never a gate: no "magic score" and no category quota.

## Proof and evaluation

### Static (generator and checker)

Spec 029's checker (`scripts/alternatives.py`, `progression_check.py`) runs these on the stage 2
recipes. This page adds no rule to them.

| 029 lint | Level | What it proves here |
|---|---|---|
| `base_needs_drive` (X1, X2, M2) | error | No base recipe has a `drive` |
| `alt_only_route` (X1) | error | The base-only pass still completes every milestone and module: no stage 2 basic depends on an alternative |
| `base_forces_mod` (X2) | warning | Base inputs come from mods open at the stage or decided inputs; flags neutral inputs that are not decided inputs yet (029 D11) |
| `alt_gain_band`, `alt_gain_tier` (X5) | error above 2.0, warning outside the band | Each alternative of the [stage 2 table](#stage-2-alternates) sits in its band |
| `alt_cheap_filler` (X13), `alt_chain_gain` | warning | Tag inputs (`#c:ingots/steel`, Ars essences) priced at the cheapest filler; chain gains in bound |
| `alt_speed` (X6) | error | Alternatives take at least the base's time per output |
| `alt_handcraft` (X3) | error | No alternative is a crafting-table recipe |
| `alt_same_currency` (X4), `alt_why_missing` (X9) | warning | No pointless or unexplained alternative |
| `alt_loop` (X8) | error | No positive loop added by an alternative |
| `machine_forces_mod`, `machine_unmapped` (M1) | error | The Forge Press and Reaction Vat accept a neutral drive, once they ship into the 017 catalogue |

**Proposed additions to 029.** Not in 029 or its checker; each needs Brian's agreement on 029's lint
list before it is built.

| Proposal | Level | What it proves | Relation to 029 |
|---|---|---|---|
| `alt_circular` | error | No alternative consumes a keystone that consumes the component it makes | `alt_loop` catches such a cycle only when it multiplies items; this catches the non-multiplying case |
| `alt_dominated` | warning | An alternative worse than its base on every axis (raw input, energy, machine count, mods) | Close to `alt_gain_band`'s lower warning (below 1.10); keep only if that misses cases |
| `machine_serves_narrow` | warning | A machine whose derived serves set has fewer than 3 categories once the catalogue is full | Close to 029 M4 `machine_single_category`; merge into it |
| `category_orphan` | warning | A tagged category with gated keystones but no Arffornia component consumer | Close to 029 K1 `category_no_component`; merge into it |
| **Mono-category runs** | warning until the slice playtest, then error | For each category: the mods whose **main** tag is that category, plus neutral inputs, plus the 026 flagship-ingredient mods. Passes when every component that category's deliveries need has a base route at its stage. It does not ask to reach a later stage: the flagships name specific mods by owner decision | Complements 029b's skip-one-mod report (which removes one mod at a time) |
| Slice run | error | `progression-check --mods <slice mod set>` completes to the Relay Core; with every mod present, the stages are the same | New `--mods` filter |

### Personas (017)

The agent that makes a machine never grades it. A separate evaluator sees only screenshots and
on-screen text and must say what the player does next and where.

| Persona | Machine | Pass when |
|---|---|---|
| Newcomer | M4, M5 | From the GUI diagram alone they say what the machine does and which drive block to place; they fill the vat with buckets only; first part within 5 minutes of forming; they never see a C-number; unreachable alternates show greyed with their opening stage and do not confuse them |
| Modded veteran | M4, M5 | They find the alternate for their favourite mod in JEI and the Routes tab, and the gain is worth a setup |
| Magic-only player | M4, M5 | Ars, the neutral inputs and the stage 1 basics as shipped: every stage 2 basic is made, and at least two of their crafts use Ars (sourceberry tincture, essence tincture) |
| Farm-only player | M5, M4 | Farmer's Delight (plus Mystical Agriculture if Q10 keeps it), the neutral inputs and the stage 1 basics as shipped: same test, with compost nutrient, canvas polymer plate and canvas piles |
| Team player | M4, M5 | Four members: each has a stage 2 job that feeds the basics (press, vat, Assembler, their own mod's alternate input). Fails if one member only waits |
| 2 h group | all stage 2 | Stage 2 done in 2 evenings of 2 h; each evening ends with a delivered milestone (the first-use milestones, then basics) |
| Min-maxer | all | No chain gain above 029's bound (`alt_chain_gain`); no route skips a stage |
| Builder | M4, M5 | Each machine reads as its process from 10 blocks away, low silhouette, no glow; 7/10 or more from the evaluator before Brian sees it |

### GameTests (Mods)

| Test | Proves |
|---|---|
| Form with each drive | firebox, FE, rotation (kinetic port) |
| Drive swap | replace the drive block, the next craft runs with no Wrench |
| Base on the firebox | every base recipe runs with no other mod loaded |
| Alternate counts | each alternate gives its count in its scaled time; the base still runs without its mod |
| `drive` | an alternative with `drive: {type: rotation}` (the Q9 combo, else a test recipe) refuses firebox and FE and falls back to the base (029 drive check) |
| Drive cost | one craft uses 2,000 FE or 1/8 coal; the kinetic port loads 4 SU per RPM |
| Buckets | vat filled and emptied with buckets only; water source refills the water tank |
| Two tanks on screen | the vat screen shows the water input and the fluid output with their levels; each bucket slot pair fills or empties its own tank |
| Byproduct void | with the void toggle on, a full mill scale slot does not stop the press |
| Upgrades inherit | (stage 3+) with an upgrade station placed, every older recipe still runs |

## Decisions needed

| # | Question | Recommendation |
|---|---|---|
| Q1 | **Open, for Brian.** Three new machines (Forge Press, Reaction Vat, Engraving Bench) for the whole game, with only the first two specified now? | Yes. Tradeoff: three process sheets and three models at the Assembler's bar; the Bench waits for its own spec |
| Q2 | **Open, for Brian.** Names: Forge Press / Reaction Vat / Engraving Bench, or historical names (Hydraulic Press / Steam Digester / Pantograph Engraver)? | Function words; the history goes in the guide |
| Q3 | **Open, for Brian; follows 029 D11.** Machine base recipes for the four stage 2 basics: polymer plate per 029 E7 on the Assembler, energy lattice on the Assembler, machine core pack on the Forge Press, growth matrix on the Reaction Vat? | Yes, as 029 D11 A and b2 recommend. Move each shipped recipe into the same machine as an alternative where it fits a 029 band, else drop it. It removes the forced IF, Oritech and AE2 inputs. Tradeoff: 5 more machine crafts per Relay Core, so a second Assembler is needed to keep stage 2 in two evenings. The proof must be regenerated |
| Q4 | **Decided 2026-12-16** ([decision log](../decisions/log.md)). May a recipe need another mod's energy? | An Arffornia machine never requires another mod's energy in its base recipe; it may in an alternative recipe (029 D1). Field `drive` on alternatives only; `base_needs_drive` keeps base recipes free |
| Q5 | **Open, for Brian; follows 029 D5.** `source_coupling` as a drive, Ars only? | Yes, after the slice, as 029 D5 A recommends: same speed, 200 Source per craft, built with 029 item b4. Not in Mods task 3 |
| Q6 | **Open, for Brian.** Tunnel Kiln at stage 3 and the Settling Tank as an optional doubler? | Yes, in their own spec later |
| Q7 | **Open, for Brian.** Category display, starting with D1-D3? | Yes. D1-D3 are small; D4-D6 follow the machine data |
| Q8 | **Open, for Brian.** The firebox on the stage 2 machines (Forge Press, Reaction Vat). 028 Q4 and log 2026-12-09 make it the neutral drive of the stage 1 machines only, and rule (4) says never add an Arffornia coal machine to gate something | Yes. These machines gate nothing a pack coal path already makes; the firebox is a drive block, not a new coal machine. Without it, a player with no Create and no Mekanism heat generator has no neutral power at stage 2. Tradeoff: coal stays useful longer than 028 planned. Alternative: FE as the only neutral drive from stage 2, which forces an FE mod |
| Q9 | **Open, for Brian and spec 029.** Brian's combo "Create rotation plus another mod's material in one step" has no stage 2 recipe now that the polymer plate follows 029 E7. Add it back as a third polymer plate alternative, `assembler/polymer_plate_canvas_kinetic`: 029 E7 A with `drive: {type: rotation}` and a larger batch, two currencies, band 1.5-2.0? | Yes, proposed to 029 as E7 C, not defined here: 029 owns E7. Tradeoff: two canvas alternatives on one component; `alt_same_currency` (X4) must pass because the drive is a second currency |
| Q10 | **Open, for Brian.** Slice mod set: add Mekanism and Mystical Agriculture to the four decided mods? | Yes for Mekanism: shipped stage 1 needs it (osmium lattice, Matrix Core flagship, a tin source for gunmetal). Mystical Agriculture only if the charged lens needs its prosperity shard in the slice (026 lists AE2 certus as the other route); else drop it and the essence nutrient. Log the answer as a row amending the 2026-12-16 slice decision |

## Work breakdown

| # | Task | Repo | Acceptance | Effort |
|---|---|---|---|---|
| 1 | D1: fix `mod-tags.json` (drop 3, tag about 45, add `transport`) and refresh `/mods` | docs, Website | No tagged mod absent from the lockfile; all content mods tagged; `/mods` shows the transport chip | S |
| 2 | Process sheets for M4 and M5, then one concept round each | Assets | Owner picks one per machine; separate evaluator 7/10 or more first | M each |
| 3 | Framework: per-recipe `stations`, drive swap without re-form, an input and an output tank on the machine screen (today it shows tank 0 only, `MachineBlockEntity.menuTank`), bucket slots per tank and water-source refill, byproduct void toggle, stage gate on controller recipes | Mods | GameTests in the table above, including "Two tanks on screen". The Source drive is 029 b4, after the slice. The `drive` field, recipe mode and JEI greying come from 029 a4 and a6 | M |
| 4 | Forge Press: multiblock, the stage 2 recipes of [`recipes.jsonl`](031-machine-catalogue/recipes.jsonl), JEI, Ponder, guide, first-use milestone | Mods | Starts after `alternatives.py` has computed the stage 2 gains and the recipes are retuned into their 029 bands. Forms with each drive; base recipes on the firebox alone; alternates per the table | L |
| 5 | Reaction Vat: same, plus the M1 and M3 recipes (mill scale, dynamo, pile, polymer plate per 029 E7, energy lattice) | Mods | Same | L |
| 6 | Basics' base recipes (Q3), slice snapshot proof and throughput numbers for the time budget | docs | `progression-check --mods <slice mod set per Q10>` reaches the Relay Core; full graph still `clean`; time budget rows replaced by register numbers | M |
| 7 | Run 029's checker on the stage 2 recipes (overrides, as for 029 E1-E8); then, if Brian agrees, the proposed additions: `alt_circular`, `alt_dominated`, mono-category runs, `--mods` filter, and `machine_serves_narrow` and `category_orphan` merged into 029's `machine_single_category` and `category_no_component` | docs | Gains computed and the [stage 2 table](#stage-2-alternates) updated, 0 error; each added lint has a failing and a passing fixture | M |
| 8 | Machine GUIs for M4 and M5 in the game screens direction (docs#190: A with B's glass tank gauge) and the Routes tab | Mods | `mc-ux-gate` pass at GUI scales 2-4, FR and EN | M each |
| 9 | D2-D5: colours, row stripes, machine badges, routes panel | Website | Playwright screenshots, FR and EN; evaluator reads a category and an alternate from the graph alone | M |
| 10 | Bookkeeping at merge: mark 003's machine list superseded. The 2026-12-16 vision is already logged ("Progression vision" in the [decision log](../decisions/log.md), with spec 029), as is Q4; add a row only if it must say that the vision supersedes 2026-12-08 "many big machines". Log the answers to the open questions | docs | Rows in the decision log; 003 banner | S |
| 11 | Later specs: Engraving Bench with templates; Tunnel Kiln and Settling Tank roles (amends 022's Tunnel Kiln stage); D6-D7 | docs | One spec each | M each |
