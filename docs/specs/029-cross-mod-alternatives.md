# 029 · Cross-mod alternative recipes and multi-mod Arffornia machines

| | |
|---|---|
| **Status** | Partly implemented as of 2026-12-24: some alternatives exist as Assembler recipes. The recipe fields and the display do not. Accepted, reversible on the rows an agent settled. D1 and D4 are decided (owner, 2026-12-16: option A). D2, D3 and D5 to D13 follow their recommendation: agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible. Examples re-checked on the 16 Dec dump with the checker of [docs#187](https://github.com/Arffornia/docs/pull/187) (2026-12-17) |
| **Milestone** | M3 · Gameplay foundations; board 4, Jalon Bêta 2. Part **029a** serves the playable slice; part **029b** follows the slice playtest |
| **Repos** | Arffornia_Mods (recipe fields, machine logic, JEI), docs (generator, proof, lints, schema), Arffornia_Website (graph viewer, also bundled by the launcher's native Stages page and the in-game CEF graph) |
| **Related** | Owner vision of 2026-12-16 (logged the same day) · power and locks principle 2026-12-09 · "stages cost Arffornia items made by assembly chains that take inputs from several mods" 2026-11-08 · Relay Core and Matrix Core osmium 2026-12-09 ([decision log](../decisions/log.md)) · cross-mod synergy idea [docs#152](https://github.com/Arffornia/docs/issues/152) · machine mapping [docs#155](https://github.com/Arffornia/docs/issues/155) · [017](017-progression-model/spec.md) with [generator](017-progression-model/generator.md), [completability](017-progression-model/completability.md), [design rules](017-progression-model/design-rules.md), [mod tags](017-progression-model/mod-tags.json) · [026](026-noyau-stage-1.md) (basics, N1-N8) · [028](028-first-arffornia-materials.md) (Assembler, three combos) · research of 2026-12-16 in `ops/burst-2026-12-16/` |
| **Out of scope, specced elsewhere** | Which new machines exist and how they look (machine catalogue). The playable slice (mods, stages, snapshot). This spec gives the rules and data formats they must follow |

## Summary

Brian wants players to be **rewarded, never forced**, for running more mods. Today that idea has three
recipes (spec 028 combos), no field in the model, no proof and no display. This spec makes it a system:

1. **Every Arffornia component has one base recipe** (target; three shipped stage 1 bases take a Create or lead input, kept as decided inputs by D11). It runs on the firebox and needs no other mod's
   drive. Its material inputs follow 2026-11-08 and 026 N2: they may come from several mods, but only
   from mods the player can have opened by that stage. The generator prices every count on it, so a
   player who never uses an alternative still finishes each stage on budget.
2. **Alternatives are extra machine recipes** of the same component that spend a different currency:
   another mod's material, another mod's drive (Create rotation), or a byproduct. They never run at
   the crafting table, never make more per tick or per unit of energy, and save a **fixed, moderate
   share of materials**: 13 % to 33 % for one extra currency, 33 % to 50 % for two or more, never more
   than 50 % (gain 2.0x), measured in raw cost per output so batch sizes cannot dodge it.
3. **A multi-mod machine** is an Arffornia machine whose alternatives draw on several mods, for
   example "Create rotation **plus** another mod's oil". The requirement sits on the alternative
   recipe only, never on the machine or a base recipe (D1, decided 2026-12-16).
4. **Players stay in control.** Each machine has a recipe mode (Auto, Base only, one pinned recipe)
   and a short log of its last crafts, so a team's shared stock is never spent without a choice. Until the new
   machine screens ship (item a6b), the choice is what the team feeds the machine: an alternative runs only when
   its extra mod's input is already inside.
5. **The proof learns alternatives, drives and Arffornia machines.** A base-only pass proves no
   milestone depends on an alternative. Twenty-six new lints (listed in [Lints](#lints)) check gain
   bands, loops, speed per output, roles and category coverage.
6. **The graph shows it.** The snapshot gains optional `machines`, `components` and display
   `categories`. Cards show the machines a milestone needs and an alternatives badge. A Routes panel
   lists the base recipe and each alternative with its saving, power and the categories of its extra
   mods. JEI and the machine screen say the same in game, in English and French.

## Goals

- Breadth pays and is felt: a player running the alternatives of a stage spends **10 % to 40 % fewer
  raw materials** on its Arffornia components (target 25 %) and **at least 5 % fewer on the whole
  stage** (target 8 % or more). The generator report prints both, with component volumes.
- Nothing is forced: every milestone and every Noyau module is completable with base recipes only.
  This is proven on every proposal, not assumed.
- No alternative is overpowered or dead: each one has a computed gain inside its band, priced at the
  cheapest way the pack fills its inputs, and a stated reason to exist.
- Each ingredient is a real part of the product (structure, motion, energy, binding...). The mod it
  comes from fits that role.
- Magic and agriculture players get a way to play, not only an ingredient role: from stage 2, each
  stage band has an alternative whose power or every extra currency is Magic or Agriculture (029b).
- Players see the machines, the alternatives and the mod categories on the website graph, in the
  in-game graph, in the launcher and in JEI.
- Data formats precise enough that Mods, docs and Website work can start in parallel.

## Non-goals

- The machine catalogue itself: which new machines (heavy forming, precision engraving, chemistry)
  exist, their models and process sheets. This spec only gives the catalogue file format and the rules
  a machine must pass.
- The playable slice (Create, AE2, Ars Nouveau, Farmer's Delight). The slice uses 029a. Its mods,
  milestones and snapshot are another document.
- Final counts. All numbers below are first values for the playtest; values marked *est.* are hand
  estimates that `alternatives.py` replaces with computed values.
- Speed or energy upgrades. Owner rule 2026-12-08 ("no buff over vanilla") stands, per output item.
  See X6 and D8.
- Alternatives for other mods' recipes. Pack machines and their recipes are never replaced
  (2026-12-08). Alternatives exist only for Arffornia components, in Arffornia machines.
- Magic-looking Arffornia machines. Arffornia machines stay mechanical (owner art rules). Magic enters
  through Magic currencies and the Source drive, not through a glowing magic machine.
- A global quality or tier system on items. Bonuses scoped to one machine are liked; global ones are
  divisive (Factorio Foundry against quality).

## Vocabulary

| Term | Meaning |
|---|---|
| Component | An `arffornia:` item made by an Arffornia machine and consumed by keystones, deliveries or a Noyau module (spec 028 parts, spec 026 basics) |
| Base recipe | The one recipe of a component that every player can run. `route.kind: base`. Shown to players as "Works for everyone" |
| Alternative | Another recipe of the same component in an Arffornia machine. `route.kind: alternative`, names its base |
| Currency | What an alternative spends that the base does not: a mod's item or fluid, a drive, a raw resource family |
| Drive | What powers a machine, shown to players as "power": `firebox` (vanilla fuel), `fe` (any mod's electricity), `rotation` (Create), `source` (Ars Nouveau, 029b), or none for passive machines |
| Neutral drive | `firebox`; `fe` from the first stage where FE generators of two or more mods are reachable; none for passive machines |
| Open mod at stage n | A mod with at least one milestone at stage n or earlier in the generated graph, or the Arffornia namespace, or vanilla |
| Decided input | An input that an owner decision names on purpose (gunmetal's tin and zinc, the Relay Core's crushed osmium, the Matrix Core's osmium clump). Listed in `machines.json` `decided_inputs` with the decision date |
| Serves | The mods whose keystones consume a component, and their display categories. Computed from the recipe graph, never typed by hand |
| Pack items | Spec 026 rule N5, unchanged: the vanilla and other-mod items consumed by the Arffornia recipes behind a part. Used for stage budgets and module counts only |
| Raw cost, `R(x)` | The pricing used for gains and breadth. Defined in [Raw cost](#raw-cost) |
| Gain | `R_base(output) / R_alt(output)`, per output item. Shown to players as the saving `1 − 1/gain` ("Saves 33 % materials") |
| Stage band | Three consecutive stages: 1-3, 4-6, 7-9, 10-12 |
| Content mod | A mod with a generated graph of at least 5 milestones in the current snapshot (libraries, APIs and cosmetic mods have none) |
| Multi-mod machine | An Arffornia machine with alternatives that draw on two or more non-Arffornia mods. Not a machine type: a property of its recipe set |

## Player experience

**Lina, newcomer, plays Create only.** She builds the Assembler with a firebox. JEI shows the
thermopile's base recipe first, labelled "Works for everyone", with a line "1 alternative →" under
it. The next page shows an alternative greyed out: "Saves 33 % materials · needs Immersive
Engineering (Energy) · opens at stage N", N being the stage where IE constantan is reachable. Nothing tells her she plays wrong; the greyed page says
when it becomes useful. Her stage 1 cost is priced on her route: 1,337 pack items on the 16 Dec dump with the real
machines (docs#187), the same as under spec 028 pricing.

**Marc, veteran, runs Create, Immersive Engineering and Ars Nouveau.** On the website graph, the
Heat Generator milestone card shows an Assembler icon and a small chamfered "2 alt" badge. He opens
the card. The Routes panel lists the thermopile: the base, then constantan ("Saves 33 %", Energy chip,
"first needs: an Immersive Engineering milestone, stage N"). For waxed wire he sees a magebloom fibre route ("Saves
17 %", Magic chip). A small saving, but waxed wire is asked by the hundred, so he plants magebloom
once and it pays every craft.

**A team of four.** Théo runs Create rotation into the Assembler's kinetic port. At its next craft the
Assembler switches to the quenched steel gear: the screen reads "Alternative recipe: Quenched
steel gear · saves 42 %", and the process diagram shows the cam hammer and the oil pot stations
working. Inès keeps her plant oil for a Create fuel line, so she sets the machine to "Base only" in the
machine screen; the recent-crafts list shows what the machine made in its last five crafts. The Routes panel's
"by category" view says which player's mods feed which alternative, so they split the work.

**What nobody sees:** a recipe that only works with an alternative, a loop that multiplies items, a
route that saves 75 % and makes the base pointless, a cheap duplicator that breaks a band, or a magic
input with no reason to be there. The proof and lints block those before a snapshot is published.

## Design

### Rules

Severity is the day-one severity. Warnings may be raised to errors after one release (Migration step a2).

| # | Rule | Why | Lint, severity | Part |
|---|---|---|---|---|
| X1 | Every component has exactly one base recipe, runnable on a neutral drive | Never forced (2026-12-09 (2), docs#152) | `alt_only_route` error, `base_needs_drive` error | a |
| X2 | A base recipe needs no drive other than a neutral one. Its material inputs come only from mods open at the component's stage, unless the input is a decided input. A base recipe may take inputs from several mods (2026-11-08, 026 N2) | Power is never forced (2026-12-09 (2)); materials follow the multi-mod chains the owner asked for | `base_needs_drive` error, `base_forces_mod` warning | a |
| X3 | Alternatives are `arffornia:machine` recipes only. Never a crafting table or a hand step. The 026 stage 2 and 3 basics have machine bases since Mods#243 | Ties the reward to automation (Satisfactory alternates are machine-only) | `alt_handcraft` error | a |
| X4 | An alternative spends a different currency: another mod, drive, machine or raw resource family | "Same inputs, more output" kills the base route | `alt_same_currency` warning | a |
| X5 | Gain bands, below. Hard cap 2.0, which is the spec 028 "+100 % at most" in raw cost | Moderate, fixed, printed (DSP +25 %, Foundry +50 %, Mekanism +1x per tier) | `alt_gain_band` error above 2.0, `alt_gain_tier` warning | a |
| X6 | Per output item, an alternative takes at least the base's time and energy: `time_alt / out_alt ≥ time_base / out_base`, same for `energy`. A bigger batch takes proportionally longer | Owner 2026-12-08: no speed or energy buff | `alt_speed` error | a |
| X7 | No chance outputs on an alternative | Random rewards fail design rule R1 | `alt_random_output` error | a |
| X8 | No positive loop (defined in [Loops](#loops)) | Duplication exploit | `alt_loop` error | a |
| X9 | Each alternative states one `why`; each non-neutral input carries one `role` that fits one of its source mod's display categories | No dead alternative, no "recipe bent to feed the pack" | `alt_why_missing` warning (a), `ingredient_role_mismatch` warning (b) | a, b |
| X10 | Alternatives are visible from the start, greyed until their currency is reachable. Never a random unlock | Satisfactory hard-drive RNG is the top complaint | none, display rule | a |
| X11 | An alternative may open later than its base. It must not open earlier | Relief beats; no stage shortcut | `alt_earlier_than_base` warning | a |
| X12 | Counts are priced on base routes only. The breadth saving of a stage stays in a band | Breadth is a reward; the base player is on budget | `breadth_reward_band` warning, `breadth_stage_share` warning | a |
| X13 | A gain priced with the pack's cheapest fillers, duplicators included, stays at or below 2.0 | Players buy from the cheapest source of a tag | `alt_cheap_filler` warning | a |
| M1 | Every Arffornia machine is in the catalogue with a neutral drive or none. Its controller and mandatory blocks have base-rule recipes | 2026-12-09 (2) | `machine_unmapped` error, `machine_forces_mod` error | a |
| M2 | A requirement on another mod's drive or fluid sits on an alternative recipe, never on a base recipe (D1, decided) | 2026-12-09 (2) | `base_needs_drive` error, `machine_forces_mod` error | a |
| M3 | A recipe's `process`, when set, is one of its machine's `processes` | Machine function fits what it makes (vision) | `machine_process_mismatch` warning | a |
| M4 | A shared machine serves at least 3 display categories by the end of its stage band | "Few shared machines, many categories" (vision) | `machine_single_category` warning | b |
| K1 | Each display category with two or more content mods in a stage band gets at least one Arffornia component in that band | Magic vanishes after stage 7 today (audit) | `category_no_component` warning | b |
| K2 | From stage 2, a stage's alternatives draw on at least 3 display categories, one of them Magic or Agriculture | Reward many categories, not only tech | `alt_coverage` warning | b |
| K3 | From stage 2, each stage band has at least one alternative whose drive is `source` or whose extra currencies are all Magic or Agriculture | A native way to play for magic and farm players | `alt_native_magic_agri` warning | b |

### Raw cost

`R(x)` prices an item in raw resources, recursively through the dump's recipes:

| Case | `R` |
|---|---|
| Raw item: no recipe in the dump (ores' raw drops, logs, crops, mob drops, mined blocks, fished items) | 1 |
| Water, lava, energy, time, drives | 0. They are the currency, not the price |
| Item with recipes | `min` over its recipes of `(Σ R(inputs) − Σ credit(other outputs)) / count(x)`, floored at 0 |
| `credit(y)` of another output `y` | `R(y)` computed without this recipe; `BYPRODUCT_FLOOR = 0.25` per item (per 1,000 mB for a fluid) when no other recipe makes `y` |
| Tag | The cheapest filler among the pack's items |
| Fluid | Per mB from its cheapest producing recipe; 1 per 1,000 mB when the dump has none |
| Excluded from the primary price | **Multiplier recipes**: recipes that return more of a resource family than they take (ore doubling, Mystical Agriculture seeds and essence, cloners, budding crystal growth). `alt_cheap_filler` re-prices with them included |
| World resources | An item the world gives (ores, raw drops, logs, crops, mined blocks) costs 1 even when a recipe also makes it |
| Byproduct-only items | An item no recipe makes on purpose costs `BYPRODUCT_FLOOR` (0.25), not a share of the craft |
| Credit cap | A recipe's byproducts pay for at most half of it (`CREDIT_CAP = 0.5`), and a recipe with more than 4 outputs (a lossy read of sequenced assembly or loot) prices nothing. Without these guards the full pack's recycling and ore lines credit each other around cycles until every price is 0 |
| Cycles and depth | Recursion stops at depth 8 or on a cycle; the item there counts as raw (1). An Arffornia component inside another one is priced by a walk of its own |
| Stage | Target: only recipes active at the component's stage (machine stage and milestone locks included). **Not done yet** in `alternatives.py`: `R` takes the whole pack, see the known limit below |

**Known limit on the full pack (16 Dec dump).** The multiplier test misses ore-dust lines: an iron
ingot prices at 0.02 through Ender IO and IE powdered iron, paper at 0.13. Gains of recipes that eat
iron or paper are then off. The examples below give both the design gain (hand prices, the fixture of
`make progression-alt-check`) and the pack gain; a retune is accepted only when both sit in the band.
Fixing this and the stage filter is work item a3b. Diagnosis of 2026-12-21, two causes:

- An ore line split over several recipes (slurry, clumps, nickel byproducts) multiplies the metal without any
  single recipe looking like a multiplier. A floor of one raw ore per ingot fixes iron and gold.
- A cycle cut counts any item as 1, so a storage block that unpacks into 9 ingots prices each at 0.11
  (constantan, coal coke; certus from its 4-crystal block).

The floor alone is not enough: with it, `thermopile_constantan` prices at 2.01 on the pack, above the cap, because
constantan is still 0.11. A price pass that never cuts a cycle (cheapest first from the raw items) is needed, then a
retune of the examples. Paper is really cheap in the pack (Mekanism sawdust), so the first draft of E7 B was dropped. None of this
changes completability: `R` feeds gains only.

Pack items (026 N5) stay the budget unit. `R` is used only for gains, chain gain and breadth.

### Gain bands and tuning

`gain = R_base(output) / R_alt(output)`, per output item, both priced with `R`.

| Extra currencies of the alternative | Target band (`alt_gain_tier` warning outside) | Player saving | Hard limits (`alt_gain_band`) |
|---|---|---|---|
| 1 (one mod's input, or one drive) | 1.15 to 1.50 | 13 % to 33 % | error above 2.00; warning below 1.10 |
| 2 or more (multi-mod) | 1.50 to 2.00 | 33 % to 50 % | error above 2.00; warning below 1.10 |
| `why: skip_step` substitution | 1.00 to 1.50 | 0 % to 33 % | error above 2.00; warning below 1.00 |

Further numbers:

| Quantity | Rule | Lint, severity |
|---|---|---|
| Authored `route.gain` | within 0.10 of the computed gain | `alt_gain_mismatch`, warning |
| Cheap-filler gain | Gain with multiplier recipes included, at most 2.0 | `alt_cheap_filler`, warning |
| Chain gain of a delivered basic or flagship: `R_base / R_best`, where `R_best` takes the best route at every step | at most 3.0 | `alt_chain_gain`, warning above 3.0, error above 4.0 |
| Component breadth saving of stage `n`: `1 − L_best(n) / L_base(n)` over the Arffornia components the stage delivers and its module, weighted by the counts the stage asks | 0.10 to 0.40, target 0.25. Stage 1 is exempt from the lower bound (few alternatives open there) | `breadth_reward_band`, warning |
| Whole-stage breadth saving: the same over every item the stage's milestones and module consume | at least 0.05, target 0.08. Below 0.08 the tuner raises component volume or gain inside the cap | `breadth_stage_share`, warning |
| Output counts | whole numbers; round the recipe, never the gain | none |
| Alternatives per component | at most 3, of which at most 1 per extra mod | `alt_crowded`, info |

Rounding a recipe into its band: pick the smallest whole counts that put the gain inside the band.
Scale the batch of the base (two base crafts' inputs, three outputs) rather than invent fractional
yields, and scale `time` and `energy` with the batch (X6).

Design guidance, not a lint: prefer currencies the player probably already makes (`abundant_input`,
`spare_drive`, `byproduct_use`). An alternative whose currency needs a whole new mod setup is shown
with that setup's first milestone (Routes panel), so the player can judge whether it pays.

### Loops

`alt_loop` is a linear program per strongly connected component of the compact graph that contains
an alternative. Variables are recipe run counts `x_r` in `[0, 1]`. Free sources (water, lava, energy,
drives) may be consumed freely; every other item's net production `Σ_r x_r · net_r(i)` must be `≥ 0`.
Maximise the total net production over all non-free items. An optimum above `1e-6` is a loop: the
lint names the recipes with `x_r > 0`. Solved with `scipy.optimize.linprog` (added to the docs dev
shell). Tested on a synthetic two-recipe duplication (must fail) and on the real logs, charcoal and
wood tar recipes (must pass).

### Data: recipe fields (Arffornia_Mods)

Optional fields on the `arffornia:machine` codec (`recipe/MachineRecipe.java`). A recipe without
`route` is a base recipe, so every shipped base recipe stays valid.

```json
{
  "type": "arffornia:machine",
  "machine": "arffornia:assembler",
  "process": "forming",
  "ingredients": [
    {"ingredient": {"item": "arffornia:blister_steel_ingot"}, "count": 3},
    {"ingredient": {"item": "create:cogwheel"}, "count": 2, "role": "motion"}
  ],
  "fluid_ingredients": [{"tag": "c:plantoil", "amount": 100, "role": "heat"}],
  "results": [{"id": "arffornia:steel_gear", "count": 2}],
  "energy": 4000,
  "time": 400,
  "drive": {"type": "rotation", "min_rpm": 64},
  "route": {
    "kind": "alternative",
    "base": "arffornia:assembler/steel_gear",
    "gain": 1.72,
    "why": "spare_drive"
  },
  "neoforge:conditions": [
    {"type": "neoforge:mod_loaded", "modid": "create"},
    {"type": "neoforge:or", "values": [{"type": "neoforge:mod_loaded", "modid": "createaddition"},
                                     {"type": "neoforge:mod_loaded", "modid": "immersiveengineering"}]}
  ]
}
```

| Field | Type | Meaning |
|---|---|---|
| `drive` | optional object `{type, min_rpm?}` | The recipe runs only when the machine's drive is this one. `type`: `firebox`, `fe`, `rotation`, `source`. `min_rpm` only with `rotation`, default 32. Absent: any drive. Only on alternatives (`base_needs_drive`) |
| `process` | optional string | The station or operation the recipe uses; must be in the machine's `processes` (M3) |
| `role` | optional string on an item or fluid ingredient entry | Required on each non-neutral input of an alternative. Roles below |
| `route.kind` | `base` or `alternative` | Default `base` when `route` is absent |
| `route.base` | recipe id | The base recipe of the same main result. Required for an alternative; must exist and have the same `machine` |
| `route.gain` | number, ratio, two decimals | The authored gain (1.5 means "saves 33 %"). Checked against the computed value. The mod orders and displays from it |
| `route.why` | enum | `better_material` (a real better material, e.g. constantan), `byproduct_use` (turns another mod's byproduct into value), `skip_step` (removes a step of the base chain), `spare_drive` (uses a power the player already runs), `abundant_input` (a resource another mod makes in bulk) |

Names: an alternative's display name is the lang key `arffornia.route.<namespace>.<path with / as .>`,
for example `arffornia.route.arffornia.assembler.steel_gear_quenched` = "Quenched steel gear" /
"Engrenage d'acier trempé", in `en_us.json` and `fr_fr.json`.

**Canonical forms**, one per layer, covered by a codec test in Mods and a schema test in docs:

| Value | Recipe JSON (Mods) | Snapshot (docs, website) |
|---|---|---|
| Item | `{"item": "ns:path"}` | `{"item": "ns:path", "count": n}` |
| Item tag | `{"tag": "ns:path"}` | `{"item": "#ns:path", "count": n}` |
| Fluid or fluid tag | `{"fluid": "ns:path", "amount": mB}` or `{"tag": "ns:path", "amount": mB}` in `fluid_ingredients` | `{"fluid": "ns:path" or "#ns:path", "amount": mB}` |
| Role | `"role"` on the ingredient entry | `"role"` on the input object |
| Gain | `route.gain`, ratio, two decimals | `gain`, ratio, two decimals |
| Saving shown | computed `1 − 1/gain`, rounded to whole percent | same |

**Roles** and the display categories a source mod must have, any of its categories
(`ingredient_role_mismatch` warns otherwise):

| Role | Real meaning | Allowed source categories |
|---|---|---|
| `structure` | carries load: frames, plates, shells | Tech, Decoration, Exploration |
| `motion` | moves: shafts, gears, bearings, a rotation drive | Tech, Energy, Logistics, Transport |
| `energy` | stores or converts energy: cells, thermocouples, coils | Energy, Tech, Magic |
| `control` | senses or decides: detectors, circuits, processors | Tech, Storage, Logistics |
| `storage` | holds matter or data | Storage |
| `binding` | joins: glue, resin, infusion | Magic, Agriculture, Food |
| `organic` | grown matter: fibre, bark, oil, compost | Agriculture, Food, Magic |
| `heat` | gives or takes heat: fuel, coke, quench oil, Source heat | Energy, Tech, Magic, Agriculture |
| `optics` | bends or cuts light: crystals, lenses | Tech, Storage, Magic |

### Machine behaviour (Arffornia_Mods)

Shipped behaviour (`machine/RecipeProcessor.java` on main): a recipe in progress keeps priority
(`progress > 0 && isPreferred`), then recipes with more ingredients, then bigger output, then id. The
preference only holds during a craft, so the order is re-evaluated at every craft boundary.

New behaviour:

| Topic | Rule |
|---|---|
| Recipe mode | Per machine, saved in `MachineData` and synced: **Auto** (default, D12), **Base only**, **Pinned** (one recipe of this machine, chosen on the machine screen). Until the new screen exists (a6b), the mode stays Auto and has no player control; a team avoids an alternative by not feeding the machine its extra input. Changed through a serverbound packet; the server checks that the player belongs to the machine's team (2026-12-09 D9) and that the recipe id belongs to this machine type |
| Order in Auto | The in-progress recipe first (unchanged). Then alternatives by authored `route.gain` descending, then the base, then the shipped tie-breaks. The gain is read from the recipe; the mod never computes it |
| Partial inputs | Auto runs an alternative only when the buffer holds a full craft of its inputs at batch 1 (`RecipeProcessor` batches crafts with `largestBatch`; the alternative is chosen per batch) and its drive matches. It never reserves or waits for missing alternative inputs; it runs the base instead |
| Override at the boundary | When an alternative becomes runnable during a base craft, the base craft finishes and the alternative runs from the next craft. A test covers both directions |
| Two fluids | The Assembler has one input tank that cannot be drained: leftover oil would block every wood tar recipe, and the reverse. Before any alternative uses a second fluid (E6), the Assembler gets a second input tank, each tank bound to the fluid it holds, and a fluid already in one tank never enters the other. A GameTest runs E6, then a wood tar recipe, with 50 mB of oil left, and checks that tar alone fills one tank only |
| Drive check | A recipe whose `drive` does not match is skipped. `KineticDrive` exposes the current RPM (`currentRpm()`), not only `MIN_RPM`; `min_rpm` is checked against it. The selection reruns on a drive change (type, or RPM crossing a recipe's `min_rpm`), not only on an inventory change. If the drive stops matching mid-craft, the alternative is abandoned: its progress is lost, no input is, since inputs are taken only when a craft completes, and the base starts if it can run. A stopped drive with no other power stays `NO_ENERGY` and keeps its progress, as today |
| Status | `MachineStatus` stays `RUNNING` while an alternative runs: animation, sound and tests read that value as "working". A separate synced flag, `runningAlternative`, drives the display. Screen: mode buttons, the running recipe's name and saving, and the last 5 crafts (recipe name, count, game time) kept in the block entity |
| Diagram and sound (029b) | The animated process diagram highlights the stations the recipe uses (the cam hammer at speed, the oil pot), by motion and shading only, no glow. An alternative plays a distinct vanilla-based sound cue at craft start |

### Data: machine catalogue (docs)

New file `docs/specs/017-progression-model/machines.json`, read by `recipe_graph.py`, the generator and
the website. It replaces the name guess that maps `arffornia:machine` to `machine_casing` (docs#155).
It lists all seven `MachineTypes` on main.

```json
{
  "format": "arffornia.machine-catalogue/1",
  "machines": {
    "arffornia:smelter": {"name": {"en": "Smelter", "fr": "Fonderie"}, "controller": "arffornia:smelter_controller",
      "processes": ["heat_treatment", "distillation"], "stage": 1, "drives": ["firebox", "rotation"], "status": "shipped"},
    "arffornia:alloy_furnace": {"name": {"en": "Alloy Furnace", "fr": "Four à alliages"}, "controller": "arffornia:alloy_crucible",
      "processes": ["alloying"], "stage": 1, "drives": ["firebox", "fe", "rotation"], "status": "shipped"},
    "arffornia:assembler": {"name": {"en": "Assembler", "fr": "Assembleur"}, "controller": "arffornia:assembler_controller",
      "processes": ["joining", "forming", "coating"], "stage": 1, "drives": ["firebox", "fe", "rotation"], "status": "shipped"},
    "arffornia:settling_tank": {"name": {"en": "Settling Tank", "fr": "Bassin de décantation"}, "controller": "arffornia:settling_tank_controller",
      "processes": ["separation"], "stage": null, "drives": [], "status": "shipped"},
    "arffornia:tunnel_kiln": {"name": {"en": "Tunnel Kiln", "fr": "Four tunnel"}, "controller": "arffornia:tunnel_kiln_entry",
      "processes": ["firing"], "stage": 5, "drives": ["fe"], "status": "shipped"},
    "arffornia:particle_accelerator": {"name": {"en": "Particle Injector", "fr": "Injecteur de particules"}, "controller": "arffornia:injector_controller",
      "processes": ["exotic"], "stage": null, "drives": ["fe"], "status": "shipped"},
    "arffornia:accelerator_detector": {"name": {"en": "Accelerator Detector", "fr": "Détecteur d'accélérateur"}, "controller": "arffornia:spectrometer_core",
      "processes": ["exotic"], "stage": null, "drives": [], "status": "shipped"}
  },
  "decided_inputs": [
    {"item": "arffornia:gunmetal_ingot", "inputs": ["#c:ingots/tin", "#c:ingots/zinc"], "decision": "2026-12-15 spec 028 A1"},
    {"item": "arffornia:relay_core", "inputs": ["create:crushed_raw_osmium"], "decision": "2026-12-09 N2/N7"},
    {"item": "arffornia:matrix_core", "inputs": ["mekanism:clump_osmium"], "decision": "2026-12-09 N2/N7"}
  ]
}
```

Controller ids other than the three stage 1 machines, `stage: null` values and the item ids of
`decided_inputs` are filled from the code by item a1, which fails if any of them does not exist.

| Field | Rule |
|---|---|
| `processes` | The operations of the machine's process sheet: `heat_treatment`, `distillation`, `alloying`, `joining`, `forming` (hammer, press), `coating` (tar and wax pots, quench), `engraving` (scribe, lap, etch), `chemistry` (mix, ferment), `firing` (kiln), `separation`, `exotic` (accelerator). The Assembler's accepted process sheet (2026-12-16) has a tilt hammer and a lever press (forming) and tar and wax pots (coating) |
| `drives` | The drive blocks the structure accepts, checked against `MultiblockStructureProvider` by a Mods test. Must contain a neutral drive, or be empty for a passive machine (no energy buffer). FE alone is allowed only from the stage where it is neutral, and for `exotic` (FE is the endgame gate, spec 022). Else `machine_forces_mod` |
| `stage` | Integer, the stage its base recipes open. `MachineRecipe.stage` is a string key (`arffornia:stage/<n>` or `arffornia:milestone/<key>`): a check reads `<n>`, or the stage of that milestone, before comparing |
| `status` | `shipped`, `planned`. A planned machine may carry proposal recipes through `RECIPES=` overrides |

The French names are proposals for the i18n pass. The Smelter takes no FE: its structure accepts
only a firebox or a kinetic port (`MultiblockStructureProvider`, "It takes no electricity").

### Data: display categories (docs)

Brian's categories are not the 15 tags. `mod-tags.json` gains a `categories` block that maps tags to
eleven display categories, in priority order. A mod's primary category is the first that matches its
tags, unless it has an explicit `primary`. Role checks (`ingredient_role_mismatch`) use **all** of a
mod's mapped categories, not only the primary.

```json
"categories": {
  "magic":       {"tags": ["magic"],                         "en": "Magic",       "fr": "Magie"},
  "agriculture": {"tags": ["farming"],                       "en": "Agriculture", "fr": "Agriculture"},
  "food":        {"tags": ["food"],                          "en": "Food",        "fr": "Cuisine"},
  "combat":      {"tags": ["combat"],                        "en": "Combat",      "fr": "Combat"},
  "exploration": {"tags": ["exploration"],                   "en": "Exploration", "fr": "Exploration"},
  "transport":   {"tags": ["mobility", "transport"],         "en": "Transport",   "fr": "Transport"},
  "energy":      {"tags": ["power"],                         "en": "Energy",      "fr": "Énergie"},
  "storage":     {"tags": ["storage"],                       "en": "Storage",     "fr": "Stockage"},
  "logistics":   {"tags": ["logistics", "automation"],       "en": "Logistics",   "fr": "Logistique"},
  "decoration":  {"tags": ["decoration", "building"],        "en": "Decoration",  "fr": "Décoration"},
  "tech":        {"tags": ["tech", "processing", "tools"],   "en": "Tech",        "fr": "Technologie"}
},
"primary": {"mysticalagriculture": "agriculture", "create": "tech", "ae2": "storage",
            "industrialforegoing": "tech", "mekanism": "tech"}
```

A new tag `transport` (carts, trains, rockets) joins the 15. The tag fixes of the machine inventory
(drop `botania`, `bloodmagic`, `ars_additions`; tag about 45 untagged content mods, including
`createaddition: ["tech", "power"]`) are a separate mechanical PR this spec depends on.

The mod gets the categories through a generated file: `scripts/export_categories.py` writes
`src/main/resources/assets/arffornia/categories.json` in Arffornia_Mods (mod id → categories, category
→ glyph and colour). A docs CI step fails when the Mods copy differs from a fresh export.

### Proof: what `recipe_graph.py` and `progression_check.py` learn

| Change | Where | Detail |
|---|---|---|
| Machine from the catalogue | `recipe_graph.py` machine lookup | `arffornia:machine` needs `machines[recipe.machine].controller`. A machine missing from the catalogue is `machine_unmapped` (error). Closes docs#155 |
| Drives as sources | `recipe_graph.py`, new `DRIVES` table | Pseudo-items `drive:firebox` (once `arffornia:firebox` is makeable), `drive:fe` (any FE generator item in the dump's energy producers list plus a curated list), `drive:rotation` (any of `create:water_wheel`, `create:large_water_wheel`, `create:windmill_bearing`, `create:steam_engine`, `create:hand_crank`, plus `arffornia:kinetic_input_port`), `drive:rotation@N` for `N > 32` (needs `drive:rotation` plus `create:cogwheel` and `create:large_cogwheel`: RPM comes from gearing, not from the source), `drive:source` (029b: `ars_nouveau:source_jar` plus a sourcelink). A recipe with `drive` needs that pseudo-item |
| Machine stage | `recipe_graph.py` | `MachineRecipe.stage`, when set, makes the recipe active only once that stage is open. Today it is enforced in game and invisible to the proof (audit risk 5) |
| Route fields | `compact` output | Each Arffornia recipe node carries `kind`, `base`, `drive`, `process`, `mods` (non-neutral source mods of its inputs and drive) |
| Base-only pass | `check --base-only`, and a second pass in `progression_check.py` | Alternatives removed. Every milestone, unlock and module must still pass. A difference from the full pass is `alt_only_route` (error), naming the item and the alternative it relied on |
| Gain pass | new `scripts/alternatives.py`, called by `progression_check.py` | Computes `R`, gain, cheap-filler gain, chain gain, both breadth savings and the `alt_*` lints. Writes them into `arffornia.progression-check/1` with the existing badge rules |
| Opening stage | `alternatives.py` | Each alternative's opening stage: the first stage where all its inputs, its drive and its machine are reachable. Feeds `alt_earlier_than_base`, the "opens at stage N" display and the coverage lints |
| Skip-one-mod pass (029b) | `progression_check.py --skip-each-mod`, off by default, on in CI on fixtures | For each non-Arffornia mod with a graph, removes its items and recipes and reports the milestones and modules that fail. **Warning**, report only; decided inputs are listed as "by decision". It does not turn design rule P1 into an error |

### Generator changes (`progression_gen.py`)

| Change | Detail |
|---|---|
| Pricing | Pack items (N5) of a component use its base recipe. The 026 basics have machine bases since Mods#243 |
| Report | Per stage: count asked of each component, `L_base`, `L_best`, component breadth saving, whole-stage breadth saving, and each alternative's opening stage. Written to the generator report and the persona report |
| `machines` per milestone | Every Arffornia machine in the base route of its delivered components and of its unlocks' Arffornia inputs, sorted by first stage. Not truncated: the display caps |
| Top-level `machines` | Copied from the catalogue, plus `makes` (component ids) and `serves` (display categories, computed) |
| Top-level `components` | Every component delivered by a milestone or a module, with its routes. Below |
| Graph `categories` | Display categories from the graph's tags; `primary` first. The `tutorial` graph gets none and loses its `mod_id` (audit Q7) |
| Arffornia namespace | Still excluded from gating: Arffornia machines open with their stage (spec 028). They appear as `machines`, not as milestones (D6) |
| Emission flag | `--emit-029` writes the new fields. Off until the reader release of Migration step b3 is out on the website and in the launcher |

### Snapshot schema (optional fields, `schema_version` stays 1)

`progression-model.schema.json` has `additionalProperties: false`, so a reader with the old schema
rejects any new field. The fields are therefore added in two releases: first the readers (website and
launcher) ship the schema with the optional fields, still rejecting unknown ones; only then does the
generator emit them (`--emit-029`). Old snapshots stay valid under the new schema.

```json
"machines": {
  "arffornia:assembler": {
    "name": {"en": "Assembler", "fr": "Assembleur"},
    "icon_item": "arffornia:assembler_controller",
    "processes": ["joining", "forming", "coating"], "stage": 1, "drives": ["firebox", "fe", "rotation"],
    "makes": ["arffornia:thermopile", "arffornia:steel_gear", "arffornia:waxed_wire"],
    "serves": ["energy", "tech", "storage"]
  }
},
"components": {
  "arffornia:thermopile": {
    "serves": ["energy"],
    "routes": [
      {"recipe": "arffornia:assembler/thermopile", "kind": "base", "machine": "arffornia:assembler",
       "inputs": [{"item": "arffornia:waxed_wire", "count": 2}, {"item": "#c:ingots/iron", "count": 1},
                  {"item": "arffornia:gunmetal_ingot", "count": 1}],
       "output": 1, "stage": 1, "drive": null, "mods": [], "raw_cost": 3.5},
      {"recipe": "arffornia:assembler/thermopile_constantan", "kind": "alternative", "machine": "arffornia:assembler",
       "name_key": "arffornia.route.arffornia.assembler.thermopile_constantan",
       "inputs": [{"item": "arffornia:waxed_wire", "count": 4},
                  {"item": "#c:ingots/constantan", "count": 2, "role": "energy"},
                  {"item": "arffornia:gunmetal_ingot", "count": 2}],
       "output": 3, "stage": 2, "drive": null, "mods": ["immersiveengineering"], "categories": ["energy", "tech"],
       "first_milestone": "immersiveengineering:coke_oven", "raw_cost": 2.33, "gain": 1.5, "why": "better_material"}
    ]
  }
}
```

On a milestone: `"machines": ["arffornia:smelter", "arffornia:alloy_furnace", "arffornia:assembler"]`.
On a graph: `"categories": ["energy", "tech"]`. `first_milestone` is the earliest milestone that makes
the alternative's currency reachable (its setup cost), empty when none does so alone. The milestone id above is illustrative.

### Display

UI words: "power" for drive, "recipe" for route, "Works for everyone" for the base, "Saves N %
materials" for the gain. Badges are chamfered, never pill-shaped (2026-11-29 site direction).

**Website graph** (`Arffornia_Website/packages/progression-graph/src`, `view.ts`, `tags.ts`,
`i18n.ts`, `types.ts`). The same package runs on the website, in the launcher's native Stages page
and in game (CEF), so this is one change shipped three times.

| Element | What it shows | Rule | Part |
|---|---|---|---|
| Machine badges | Up to 3 machine icons on the card, `+N` beyond; tooltip "Needs: Assembler, Smelter" | From `milestone.machines`, uncapped in data. Honors 2026-12-08: shown because it stays small | a |
| Alternatives badge | Chamfered "2 alt" on a card when its delivered components have alternatives | Greyed when none is reachable at the card's stage | a |
| Routes panel | In the milestone drawer, per delivered component: the base first (solid, "Works for everyone"), then alternatives (dashed border), each with machine icon, inputs, power icon, a chamfered saving badge "Saves 33 %", the category chips of its extra mods, the `why` sentence, "opens at stage N" and "first needs: <milestone>" | Click a category chip to filter the graph by it | a |
| Category chips | The 11 display categories, each with its glyph and colour, and counts. Raw tags stay searchable | Never colour only: a glyph per category. ArfKit palette, contrast checked in light and dark | b |
| Card edge | A 3 px bar in the graph's primary category colour | Same on the website, launcher and CEF | b |
| Stage header | "New machines" with the icons of machines whose `stage` is this stage | Machines are not graph nodes | b |
| Routes "by category" | The stage's alternatives grouped by category: "Create: quenched steel gear; Magic: magebloom wire" | A team splits roles from it | b |
| Machines tab | One row per machine: processes, stage, power, what it makes, a small matrix of categories served | "Few shared machines across categories" at a glance | b |

No dashed edges between milestones for alternatives (D6): alternatives are recipe-level, and edges
would crowd the spine.

**In game.**

| Place | What it shows | Part |
|---|---|---|
| JEI, Arffornia machine categories | The base recipe first, labelled "Works for everyone", with "N alternatives →" under it. Alternatives on the following pages with a dashed frame, the recipe name, "Saves 33 % materials", source mod names with category glyphs, and the power condition ("Needs Create rotation, 64 RPM"). JEI shows every recipe; the category's `draw` method greys an alternative and prints "Opens at stage N" when the client's synced progression state says its currency is not reachable yet | a |
| Machine screen | Mode buttons (Auto, Base only, Pinned), "Alternative recipe: Quenched steel gear · saves 42 %" or "Base recipe", last 5 crafts. The vanilla-frame screens are deprecated (owner, 2026-12-18): this goes into the "open machine" 3D screen, which rolls out to other machines only once the Smelter screen is validated ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). Its place in that layout is chosen then (item a6b) | a |
| Process diagram and sound | Stations used by the running recipe animate; distinct sound cue for an alternative. No glow, no emissive | b |
| Component tooltip (Shift) | "Works for everyone: Assembler. Alternatives: Immersive Engineering saves 33 %" (thermopile; waxed wire would read "Ars Nouveau saves 17 %") | a |
| In-game graph (CEF) and launcher | Same as the website | a, b |
| Guide page per machine | Base recipes, then a table of alternatives with their story | b |
| Ponder | The kinetic port scene's line "All run at the same speed" becomes "Most recipes need 32 RPM; some alternatives need more, geared up with cogwheels" | a |

All strings in English and French (`en_us.json`, `fr_fr.json`, website `i18n.ts`). `why` sentences:

| `why` | English | French |
|---|---|---|
| `better_material` | A better material from another mod | Un meilleur matériau d'un autre mod |
| `byproduct_use` | Turns another mod's byproduct into value | Valorise un sous-produit d'un autre mod |
| `skip_step` | Skips a step of the base chain | Évite une étape de la chaîne de base |
| `spare_drive` | Uses a power source you already run | Utilise une source d'énergie que vous avez déjà |
| `abundant_input` | Uses a resource another mod makes in bulk | Utilise une ressource qu'un autre mod produit en masse |

Saving badge: "Saves {n} % materials" / "Économise {n} % de matériaux". Base label: "Works for
everyone" / "Fonctionne pour tous".

### Shipped state (Mods main, 2026-12-21)

[Mods#243](https://github.com/Arffornia/Arffornia_Mods/pull/243) already moved the stage 2 and 3 basics into the
Assembler, base recipes included. It ships seven alternatives whose JSON carries `route`, `role` and `process`;
`MachineRecipe.CODEC` does not read these fields yet (item a4), so the game treats them as plain recipes.
Gains are `alternatives.py` on the 16 Dec dump with those recipes.

| Shipped alternative | Extra mods | Gain | Band |
|---|---|---|---|
| `energy_lattice_battery` | AE2, Oritech | 1.84 | ok |
| `growth_matrix_fertilizer` | Mystical Agriculture, Industrial Foregoing | 1.81 | ok |
| `machine_core_pack_oritech` | Oritech | 1.46 | ok |
| `mob_matrix_ferricore` | Just Dire Things | 1.31 | ok |
| `polymer_plate_plastic` | Industrial Foregoing | 1.48 | ok |
| `power_pack_battery` | Oritech, Just Dire Things | 1.92 | ok |
| `pressure_frame_compressed_iron` | PneumaticCraft, a steel mod | 1.72 | ok |

**Each of the seven needs a mod outside the playable slice.** With the slice's mods only, a player has no marked
alternative today. E3, E4, E5 and E7 A below are the ones that give the slice its cross-mod reward (item a5).
`crucible_steel_coke`, `thermopile_constantan` and `crystal_detector_certus` ship without a `route`, so the checker
reads them as base recipes until a5 annotates them.

### Examples with real items

`R` values are hand estimates (*est.*) from the shipped recipes and the 16 Dec dump, using the
[Raw cost](#raw-cost) rules. `alternatives.py` replaces them; the fixture test uses the computed
values. Shipped base recipes all take `time` 200 and `energy` 2,000.

Inputs to the estimates: iron, copper, tin, zinc ingots 1 (one raw ore, no doubling); charcoal 1 (one
log); clay ball, string, honeycomb, sugar cane, coal 1; blister steel 1.5 (2 iron + 1 charcoal → 2);
gunmetal 1.0 (6 copper + 1 tin + 1 zinc → 8); waxed wire 0.75 (copper + string + honeycomb → 4); paper
1; galena crystal 2.0; charged certus 1 (charging is energy); constantan 1 (copper + nickel → 2); coal
coke 1 (coke oven, creosote is a byproduct credited at the floor only if it has no other recipe:
taken as 0 here); magebloom fibre 1; `create:cogwheel` 0.8 (shaft from andesite alloy plus planks);
plant oil 0.001 per mB; wood tar 0.012 per mB (4 logs − 1 charcoal credit, / 250 mB); FD tree bark
0.25 (only ever a byproduct: floor); FD canvas 4 (4 straw in the pack); IF plastic 1.0.

| # | Recipe | Machine, process, power | Inputs → output, time | Currencies | `R` base → alt (design) | Gain: design, 16 Dec pack; saving | Band | Role, why | Opens *est.* | Real story |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | `smelter/crucible_steel_coke` (shipped, **time retuned**) | Smelter, heat_treatment, any | 2 blister + 1 clay + 1 `#c:coal_coke` → 3 in 300 t, 3,000 FE, against base 2 blister + 1 clay → 2 | IE or Railcraft coke | 2.00 → 1.67 | 1.20, pack 1.37; 17 % | 1: ok | coke `heat`, `better_material` | stage of the first coke oven | Huntsman fired crucibles with coke |
| E2 | `assembler/thermopile_constantan` (shipped, **retuned**) | Assembler, joining, any | today 2 wire + 1 constantan + 1 gunmetal → 2, gain 2.00, above the 1-currency band. Proposed 4 wire + 2 `#c:ingots/constantan` + 2 gunmetal → 3 in 600 t, 6,000 FE | IE | 3.50 → 2.33 | 1.50, pack 1.47; 33 % | 1: ok | constantan `energy`, `better_material` | stage of IE constantan | Iron-constantan (type J) gives about three times the voltage of copper-iron |
| E3 | `assembler/crystal_detector_certus` (shipped, **retuned**) | Assembler, joining, any | today 1 charged certus + 1 wire + 1 gunmetal → 2, gain 2.73, **error**. Proposed same inputs → 1 in 200 t: the saving is the skipped galena step, not more detectors | AE2 | 3.75 → 2.75 | 1.36, pack 1.41; 27 % | skip_step: ok | certus `control`, `skip_step` | 2 (AE2 charger, spec 028) | Pickard's silicon detector needs no galena roasting |
| E4 | `assembler/waxed_wire_magebloom` (new) | Assembler, coating, any | **Retuned 2026-12-17:** 2 copper + 1 `ars_nouveau:magebloom_fiber` + 2 honeycomb → 8 in 400 t, 4,000 FE, against base 1 copper + 1 string + 1 honeycomb → 4. The first draft (1 fibre → 6) priced 2.00 on the pack, above the band | Ars Nouveau | 0.75 → 0.63 | 1.20, pack 1.41; 17 % | 1: ok | fibre `organic`, `better_material` | 2 (magic branch, 2026-11-28) | One magebloom fibre is finer and stronger than string: it wraps two batches of wire where string wraps one |
| E5 | `smelter/wood_tar_bark` (new) | Smelter, distillation, any | 4 logs **except stripped logs** (`neoforge:difference` of `#minecraft:logs` and `#c:stripped_logs`) + 2 `farmersdelight:tree_bark` → 1 charcoal + 375 mB tar in 300 t, 3,000 FE, against base 4 logs → 1 charcoal + 250 mB | Farmer's Delight | 0.0120 → 0.0093 per mB | 1.29, pack 1.33; 22 % | 1: ok | bark `organic`, `byproduct_use` | stage of FD's cutting board | Birch-bark tar is the oldest glue; bark is the tar-rich part, a byproduct of stripping logs |
| E6 | `assembler/steel_gear_quenched` (new, the JSON above; loads when Create and one plant oil mod are present, since `neoforge:tag_empty` checks item tags only) | Assembler, forming, **rotation 64 RPM** | 3 blister + 2 `create:cogwheel` + 100 mB `#c:plantoil` → 2 in 400 t, 4,000 FE, against base 3 blister + 1 cogwheel → 1 | Create rotation + Create Crafts & Additions or IE oil | 5.30 → 3.10 | 1.72, **pack 1.36** (below the 2-currency band: iron priced at 0.02, see the known limit); 42 % | 2: design ok, pack re-check after a3b | cogwheel `motion`, oil `heat`, `spare_drive` | stage where `drive:rotation@64` is reachable | Brian's example on stations that exist: Create rotation spins the cam-lifted tilt hammer fast enough to forge near-net blanks, and the coating pot quenches them in plant oil instead of tar, so less steel is trimmed |
| E7 | Polymer Plate (base shipped by Mods#243; A is new, item a5) | Assembler, forming (lever press), any | **Base, shipped:** 3 paper + 100 mB wood tar → 1 in 200 t (paper phenolic laminate, Pertinax 1910s). Alt A, **retuned 2026-12-17**: 1 `farmersdelight:canvas` + 2 paper + 100 mB tar → 2 in 400 t (canvas-cored Tufnol; the first draft, 3 canvas → 2, priced 0.58: canvas is 4 straw in the pack). Alt B, **shipped** as `polymer_plate_plastic`: 2 `industrialforegoing:plastic` + 1 iron ingot + 2 paper → 2 in 400 t. The first draft of B (2 plastic + 1 iron → 1) is dropped | A: Farmer's Delight. B: Industrial Foregoing | 4.20 → A 3.60, B 3.00 | A 1.17, pack 1.21; 14 %. B (dropped draft, still in the #187 fixture) 1.40, **pack 0.77** (paper prices 0.13 in the pack). That row prices the dropped draft of B; the shipped B has pack gain 1.48 and design gain 1.68, above the 1.50 band: it is on the retune list of a3b | 1: ok | A canvas `organic`, `better_material`; B plastic `structure`, `abundant_input` | A: FD stage; B: IF stage | Canvas-reinforced phenolic sheet (Tufnol) was the first engineering plastic |
| E8 | `smelter/blister_steel_source` (029b, needs the Source drive) | Smelter, heat_treatment, **source** | 4 iron + 2 charcoal → 5 in 500 t, against base 2 iron + 1 charcoal → 2 | Ars Nouveau Source | 1.50 → 1.20 | 1.25, 20 % | 1: ok | Source `heat`, `spare_drive` | 2 or later | A sealed Source-fed heater holds an even cementation heat, so less iron scales off. The coupling is a mechanical jar housing, no glow |

Pack gains are `alternatives.py` on the 16 Dec dump with these recipes as overrides and the generated
tree as the model (2026-12-17). The design gains are the same script on the fixture
`scripts/fixtures/029-alternatives` with hand prices: 0 error, 0 warning there.

`#c:plantoil` is a fluid tag of the pack: Immersive Engineering 12.4.2 puts `immersiveengineering:plantoil`
in it and Create Crafts & Additions 1.5.1 puts `createaddition:seed_oil` (read from the jars,
2026-12-17). The recipe dump has item tags only, so the checker cannot see fluid tags and counts
`#c:plantoil` as a mod-only currency; the dump should export fluid tags (work item a3b).

E6 is the "Create rotation plus another mod's fluid" machine Brian described, on a shipped machine and
its accepted stations. A heavy forming machine from the catalogue would inherit it.

Coverage (*non vérifié*, computed by `alternatives.py` in item a3): stage 1 can only have the
alternatives whose currency opens at stage 1, at most E1, E2 and E6 (Energy and Tech). K2 does not
apply at stage 1. For the slice's stage 2, E3 (Storage), E4 (Magic), E5 (Agriculture; E7 A
needs canvas, a stage 2 milestone of the demo) and E2 or E6 (Energy, Tech) give at least three categories with
Magic and Agriculture, so `alt_coverage` would pass there. K3 at stage 2 needs E8 or an alternative
whose only extra currencies are Magic or Agriculture: E4 and E5 qualify.

Exploit checks on the examples: E5 excludes stripped logs, so the bark of the very logs it consumes
cannot ride along for free; its bark is priced at the byproduct floor, not 0. Tag inputs (E1 coke, E2
constantan, E6 plant oil) are re-priced at the pack's cheapest fillers, duplicators included, by
`alt_cheap_filler`. E6 spends plant oil and needs the 64 RPM drive; a team that keeps its oil for something else sets "Base only" (the cogwheels per gear are the same on both routes).

## Testing

| Check | How | Where | Part |
|---|---|---|---|
| Codec | Round-trip of `drive`, `process`, `role` and `route`, with and without, in JSON and stream codecs; the canonical forms table | Mods unit test | a |
| Absent mod | A recipe JSON whose mod is absent is dropped by its conditions; its base still loads and runs | Mods GameTest | a |
| Base still runs | Per alternative: the base runs on a firebox in a world without the alternative's mod items | Mods GameTest | a |
| Drive condition | A test recipe with E6's drive runs with rotation at 64 RPM; at 32 RPM or on a firebox the machine falls back to the base; a drop from 64 to 32 RPM mid-craft switches to the base and loses no input. `currentRpm()` is read, not `MIN_RPM` | Mods GameTest | a |
| Order | With both recipes runnable in Auto, the alternative runs; status is `RUNNING` and `runningAlternative` is set | Mods GameTest | a |
| Sticky override | An alternative becoming runnable during a base craft runs from the next craft; the reverse too | Mods GameTest | a |
| Partial inputs | With half an alternative's inputs, Auto runs the base and leaves the alternative inputs untouched | Mods GameTest | a |
| Recipe mode | Base only never runs an alternative; Pinned runs only its recipe; a player outside the team cannot change the mode (packet rejected) | Mods GameTest | a |
| Speed per output | `alt_speed` fails a fixture alternative with more output in the same time; E1 to E7 pass | `scripts/test_alternatives.py` | a |
| No loop | `alt_loop` LP: a synthetic two-recipe duplication fails; the real logs, charcoal and wood tar recipes pass | `scripts/test_alternatives.py` | a |
| Each lint | One failing and one passing synthetic fixture per lint code | `scripts/test_alternatives.py` | a, b |
| Raw cost | Byproduct credit, floor, multiplier exclusion, tag cheapest filler, cycle cut, on synthetic recipes | `scripts/test_alternatives.py` | a |
| Gain values | E1 to E7 as a fixture built from the shipped recipe JSONs and a small dump extract: computed gains equal the fixture's expected values within 0.01; E2 and E3 as shipped fail their band. The expected values are written from the tool's first run and reviewed against the *est.* column, not copied from it | `scripts/test_alternatives.py` | a |
| Drive pseudo-items | `drive:rotation@64` is reachable only once cogwheel and large cogwheel are | `scripts/test_recipe_graph.py` | a |
| Machine mapping | An Assembler recipe needs `assembler_controller` (docs#155); all seven machine types are in the catalogue | `scripts/test_recipe_graph.py` | a |
| Catalogue drives | Each machine's `drives` equals the drive blocks its structure accepts | Mods unit test over `MultiblockStructureProvider` | a |
| Base-only proof | `make progression-check DUMP=…` runs both passes; verdict `clean`, 0 `alt_only_route`. A fixture where a milestone is reachable only through an alternative fails with `alt_only_route` | docs, manual on each dump, CI on fixtures | a |
| CI without a dump | New target `make progression-alt-check`: the 028 `recipes.jsonl` plus a `029` fixture through `alternatives.py` | docs CI, part of `make check` | a |
| Personas, static | Per stage: `L_base` (newcomer, no alternative), `L_best` (veteran, all alternatives), both breadth savings, component counts. Report written to the slice's exec plan folder `docs/exec-plans/active/<slice>/personas-<dump>.md` and committed | docs, per proposal | a |
| Personas, played | In the slice playtest: one scripted run ignoring all alternatives reaches the Relay Core; one using them spends fewer materials | Mods playthrough harness, slice work | a |
| JEI greying | With a client whose progression lacks the currency's milestone, the alternative page draws greyed with "Opens at stage N"; with it, normal | Mods client test, `mc-ui-check` screenshots | a |
| Display | Vitest on the Routes panel and badges; Playwright screenshots FR and EN, admin and non-admin, light and dark; a separate evaluator says from screenshots what the player does next | Website | a, b |
| JEI and screen | `mc-ui-check` at GUI scales 2 to 4, FR and EN | Mods | a |
| Old reader | The previous website and launcher schema rejects a snapshot made with `--emit-029`; the new one accepts it and an old snapshot | Website and docs schema tests | a |

## Lints

Twenty-six new lint codes. Part a (20): `alt_only_route`, `base_needs_drive`, `base_forces_mod`,
`alt_handcraft`, `alt_same_currency`, `alt_gain_band`, `alt_gain_tier`, `alt_gain_mismatch`,
`alt_cheap_filler`, `alt_speed`, `alt_random_output`, `alt_loop`, `alt_why_missing`,
`alt_earlier_than_base`, `alt_chain_gain`, `breadth_reward_band`, `breadth_stage_share`,
`machine_unmapped`, `machine_forces_mod`, `machine_process_mismatch`. Part b (6):
`ingredient_role_mismatch`, `machine_single_category`, `category_no_component`, `alt_coverage`,
`alt_native_magic_agri`, `alt_crowded`. Severities are in the rules and numbers tables. The checker also reports
`machine_stage_unset` (info): a machine that needs FE or another mod's drive and has neither a recipe in the dump
nor a catalogue stage, so its energy rule cannot be checked yet.

## Migration

| Step | Change | Risk |
|---|---|---|
| a1 | Catalogue file with all seven machines; `recipe_graph.py` uses it (docs#155). Re-run the generator on the 16 Dec dump and record the stage 1 figure here | The stage 1 proof changes: it now needs the real machines |
| a2 | Lints land with the severities above for one release; then warnings that held clean may be raised | Known findings on staging v6: E2 and E3 as shipped (`alt_gain_band`/`alt_gain_tier`); the 026 stage 2 and 3 basics needed Oritech, Industrial Foregoing, PneumaticCraft and Just Dire Things on the 16 Dec dump; Mods#243 fixed it |
| a3 | Mods: `drive`, `process`, `role`, `route` fields; processor order, recipe mode, `runningAlternative` flag, recent crafts; annotate E1, retune E1 time, E2 and E3 | E3 halves the certus output: existing detectors stay; new crafts give 1 |
| a4 | Mods: E4, E5, E7 A, then E6 | Each behind `neoforge:conditions` on its mod or tag |
| b1 | Mod tags: `categories` block, `transport` tag, tag fixes, categories export to Mods | Viewer chips change names; no data loss |
| b2 | Done by Mods#243: stage 2 and 3 basics (026) have machine base recipes | None left |
| b3 | Reader release: website and launcher ship the schema with the optional fields. Then the generator emits with `--emit-029` | An old reader rejects a new snapshot: never emit before both readers are deployed |
| b4 | Source drive block and E8 | Needs a mechanical, non-glowing model through the machine-model pipeline |

Part a's slice needs items a1 to a6 below (a3b, a5b and a6b can follow); the viewer's Routes panel and badges (a7) ship with step b3's
reader release, which can be pulled forward if the slice playtest wants the website view.

No player data migrates. Recipes are datapack data and reload. The recipe mode is new block entity
data with a default (Auto), so old machines load unchanged.

## Decisions needed

D1 and "alternatives are visible to every player from the start" (X10) are logged owner decisions of
2026-12-16, and D4 follows from the same row. The others were settled on their recommendation by an agent, under
the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible. The owner did not pick them.

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | **Decided 2026-12-16: A** ([decision log](../decisions/log.md)). Where does a multi-mod requirement sit? | A. On alternative recipes only: the Assembler runs on coal for everyone; with Create rotation and plant oil it also makes quenched gears cheaper (E6). B. On the machine | An Arffornia machine never requires another mod's energy in its base recipe; it may in an alternative. Amends 2026-12-09 (2) and 2026-12-08 "Create power for Create content" |
| D2 | **Decided 2026-12-21 (agent, reversible): A.** Gain bands | A. Tiered: 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0. B. Flat: 1.1 to 2.0 for all | **A.** Rewards combining more mods, keeps a single-mod bonus near the DSP and Foundry range. Tradeoff: E2 and E3 must be retuned |
| D3 | **Decided 2026-12-21 (agent, reversible): A.** Measure the +100 % cap in raw cost per output, not in output count per craft | A. Raw cost. B. Output count | **A.** Output count can be gamed with batch sizes and ignores cheaper inputs (E3 is 2.73x in raw cost while showing "x2") |
| D4 | **Decided 2026-12-16 (A)**, by the same log row as D1: another mod's energy "may" be required "in an alternative recipe". Drive-conditioned alternatives (needs rotation at 64 RPM) | A. Allowed on alternatives. B. Not at all | **A.** Base recipes never have one (`base_needs_drive` is an error) |
| D5 | **Decided 2026-12-21 (agent, reversible): A.** Ars Nouveau Source as a fourth drive | A. Model `source` in 029b with E8 and build the block after the slice. B. Not at all | **A**, in 029b only. 029a does not depend on it. The block must look mechanical (a jar housing), no glow |
| D6 | **Decided 2026-12-21 (agent, reversible): A.** How the graph shows machines and alternatives | A. Machine badges on cards and new machines in stage headers; alternatives as a badge and a Routes panel. B. Machines as nodes and dashed alternative edges | **A.** Keeps 2026-12-08 "shown only if readable". Tradeoff: alternatives are one click away, not on the canvas |
| D7 | **Decided 2026-12-21 (agent, reversible): A.** Display categories | A. The 11 categories above, mapped from tags, plus a `transport` tag. B. Show raw tags | **A.** Brian's words (agriculture, energy, transport), each with a glyph |
| D8 | **Decided 2026-12-21 (agent, reversible): A.** Alternatives never make more per tick or per energy unit | A. Keep the 2026-12-08 rule, per output item. B. Allow an energy discount | **A** for the playtest. Revisit if alternatives feel too weak |
| D9 | **Decided 2026-12-21 (agent, reversible): A.** Chain gain bound | A. Warning above 3.0, error above 4.0. B. No bound | **A.** Mekanism's x5 ore line is the upper bound players accept |
| D10 | **Decided 2026-12-21 (agent, reversible): A.** Breadth saving targets | A. Components 10 % to 40 % (target 25 %) and whole stage at least 5 % (target 8 %). B. Higher, 30 % to 60 % | **A.** Felt but not mandatory. A higher saving makes the alternatives the real game and the base a trap |
| D11 | **Decided 2026-12-21 (agent, reversible): A.** Decides whether "never forced" holds at stage 1: today `assembler/steel_gear` needs `create:cogwheel` (and loads only with Create), `galena_crystal` needs lead, gunmetal needs tin. Base recipes of shared components and the 026 basics | A. Keep 2026-11-08 and 026 N2: bases take inputs from several mods, limited to mods open at that stage and decided inputs; move the hand basics into machines. B. Make every shared base fully neutral (vanilla and Arffornia inputs only), superseding 2026-11-08, 026 N2/N3 and the 2026-12-09 osmium rows | **A.** It keeps every logged decision. B would make "never forced" literal but removes the multi-mod chains Brian asked for and changes gunmetal, the Relay Core and the Matrix Core |
| D12 | **Decided 2026-12-21 (agent, reversible): A.** Default recipe mode of a new machine | A. Auto. B. Base only | **A.** The reward is visible without a menu; teams switch to Base only when they protect stock. Tradeoff: one player's drive can redirect a shared machine until someone sets the mode |
| D13 | **Decided 2026-12-21 (agent, reversible): A.** Split the spec | A. 029a for the slice, 029b after the playtest. B. One block | **A.** The slice needs fields, processor, proof, gains and the examples the slice mods can run: E3 (AE2), E4 (Ars Nouveau), E5 and E7 A (Farmer's Delight). E1, E2, E6 and E7 B need Immersive Engineering, Create Crafts & Additions or Industrial Foregoing and ship with the full pack; categories, Source drive and coverage lints can wait for playtest feedback |

## Work breakdown

**029a, for the playable slice.**

| # | Title | Repo | Acceptance criteria | Effort | Depends on |
|---|---|---|---|---|---|
| a1 | Machine catalogue and machine mapping | docs | `machines.json` with all seven machine types and `decided_inputs`; `recipe_graph.py` uses it; unit tests (Assembler recipe needs `assembler_controller`; every machine type mapped); `machine_unmapped` error; 16 Dec dump re-run and stage 1 figure recorded here. Closes docs#155 | S | none |
| a2 | Drives, machine stage and route fields in the recipe graph; base-only pass | docs | `DRIVES` table with `drive:rotation@N`; `MachineRecipe.stage` honoured; `compact` emits `kind`, `base`, `drive`, `process`, `mods`; `check --base-only`; `alt_only_route` with its fixture | M | a1 |
| a3 | Raw cost, gains and part a lints | docs | `scripts/alternatives.py` with `R` as specified; the 20 part a lints, each with a failing and a passing fixture; LP `alt_loop`; opening stages; per-stage report with component counts and both breadth savings; E1 to E7 fixture; `make progression-alt-check` in `make check` | M | a2 |
| a3b | Raw cost on the full pack | docs, Mods | `R` is computed without cycle cuts, and an ingot never costs less than its raw ore (both causes in [Raw cost](#raw-cost); iron ingot no longer 0.02, constantan no longer 0.11 on the 16 Dec dump) and `R` takes only recipes active at the component's stage; every example and the seven shipped alternatives re-priced, with a list of the ones out of their band; the Mods recipes on that list are retuned in a follow-up Mods PR of the same item, and `alternatives.py` ends at 0 error; the recipe dump exports fluid tags | M | a3 |
| a4 | Recipe fields, machine behaviour, recipe mode | Mods | `drive`, `process`, `role`, `route` in `MachineRecipe` codecs (`role` needs a wrapper codec around `SizedIngredient.NESTED_CODEC` and one around `SizedFluidIngredient`); Auto order, partial-input rule and boundary override; Auto, Base only, Pinned with a team-checked packet; `runningAlternative` synced flag; recent crafts; selection rerun on a drive change; `KineticDrive.currentRpm()`; catalogue drives test; GameTests listed in Testing | L | none |
| a5 | Annotate and retune shipped combos; add the slice alternatives E4, E5, E7 A | Mods | E1 annotated and time retuned; E2 and E3 at the counts above; E4, E5 and E7 A behind `mod_loaded` conditions; route name lang keys FR and EN for these and the seven shipped alternatives; one GameTest per recipe; then in docs `make slice-proof` passes on a new dump of the demo pack, and `alternatives.py` on that graph reports 0 error | M | a4, a3 |
| a5b | E6, quenched steel gear (full pack, not the slice) | Mods | The Assembler holds oil and tar at once (see [Machine behaviour](#machine-behaviour-arffornia_mods)); gain inside its band on the pack; GameTest at 64 RPM and at 32 RPM | M | a3b, a4 |
| a6 | JEI, tooltip, Ponder line | Mods | "Works for everyone" base first with "N alternatives →"; alternative pages with name, saving, power line, mod glyphs (from a hand-written stub until b1); greying with "Opens at stage N"; FR and EN; `mc-ui-check` at scales 2 to 4 | M | a4 |
| a6b | Recipe mode and recent crafts on the machine screen | Mods | In the "open machine" screen of the machine; mode buttons, running recipe and saving, last 5 crafts; FR and EN; `mc-ui-check` at scales 2 to 4 | S | a4, Smelter screen validated (Mods#250) |
| a7 | Viewer: machine badges, alternatives badge, Routes panel; reader release | Website (website and launcher builds) | Schema with optional fields vendored; chamfered badges, no pill shapes; Routes panel as specified; Vitest; Playwright FR/EN, admin and non-admin; evaluator verdict on screenshots; launcher release bundles the package | M | a3 schema part |

**029b, after the slice playtest.**

| # | Title | Repo | Acceptance criteria | Effort | Depends on |
|---|---|---|---|---|---|
| b1 | Display categories and tag fixes | docs, Mods | `categories` and `primary` in `mod-tags.json`; `transport` tag; stale and missing tags fixed (`createaddition` included); generator writes graph `categories`; categories export to Mods with a CI diff check | S | none |
| b2 | Category and coverage lints, skip-one-mod report | docs | `ingredient_role_mismatch`, `machine_single_category`, `category_no_component`, `alt_coverage`, `alt_native_magic_agri`, `alt_crowded`; `--skip-each-mod` report; rows added to design-rules.md as families X, M, K | M | a3, b1 |
| b3 | Generator emission | docs | Optional `machines`, `components`, milestone `machines`, graph `categories` behind `--emit-029`, switched on after a7's reader release is deployed; schema tests; sample run recorded in generator.md | M | a7, b1 |
| b4 | Viewer: category chips, card bar, stage header, Routes by category, Machines tab | Website | As in Display, part b; same evaluation as a7 | L | b3 |
| b5 | Stage 2 basics as machine recipes | Mods | Done by Mods#243 (2026-12-17), proven by `make slice-proof` (docs#216) | done | none |
| b6 | Source drive and E8; process diagram highlights and sound | Mods, Assets | Source drive block through the machine-model pipeline (mechanical, no glow); `source` added to the Smelter's structure and to its `drives` in `machines.json`; E8 with GameTest; diagram highlights the stations a recipe uses; distinct sound cue | M | a4 |

Status 2026-12-17: a1, a2 and a3 are in [docs#216](https://github.com/Arffornia/docs/pull/216), which replaces docs#187,
with the full-pack proof in CI (`make progression-proof`). Its run on the 16 Dec dump also reports
three base recipes that take a mod not open at stage 1 in the generated tree (`base_forces_mod`):
`assembler/steel_gear` (`create:cogwheel`), `assembler/bushed_hub` (`create:shaft`) and
`smelter/galena_crystal` (`#c:ingots/lead`). Under D11 (A) they stay: Create and Mekanism open in the stage 1 tour. They are to be added to `decided_inputs`.

Order: a1, a4 start in parallel. Then a2, a3 in docs and a5, a6 in Mods; a7 when the schema part of
a3 is ready. a3b follows a3, a5b follows a3b and a4, a6b waits for the validated Smelter screen. 029b
starts after the slice playtest, with b1 first.

## Review notes

Two independent reviews (player value 6/10, implementation readiness 4.5/10) were applied on
2026-12-16. Points not taken, or taken differently:

| Critique | What was done instead, and why |
|---|---|
| Make every shared base fully neutral, or supersede 2026-11-08 | X2 now limits neutrality to drives and checks materials against open mods and decided inputs. Superseding logged owner decisions is Brian's call, so it is D11 option B, not the default |
| Make the skip-one-mod pass a proof of P1 | Kept as a warning report (029b). The owner made modules need Create and Mekanism on purpose (2026-12-09) |
| Price setup cost into the gain | Not priced: setup cost depends on what each player already runs. It is shown instead ("first needs" in the Routes panel) |
| Collapse alternatives under one line in JEI | JEI has no collapsible recipe list. The base is page one with "N alternatives →", and alternatives follow on their own pages, greyed until reachable |
| The Smelter should list FE | The structure code says the Smelter takes no electricity (firebox or kinetic port only), so `drives` stays `["firebox", "rotation"]` and a test keeps the catalogue equal to the structure |
| A magic or farm machine that makes components the magic way | Arffornia machines stay mechanical under the owner art rules, and other mods' machines are never replaced (2026-12-08). The native route is the Source drive (E8) and K3, in 029b |
| Bump `schema_version` to 2 | Fields are additive and optional, so a reader-first release keeps version 1 without a two-version reader. The launcher release is now part of a7 |
| E5 bark is "effectively required" | Its gain stays inside the 1-currency cap, so it is optional by construction. The pricing hole was real and is fixed (stripped logs excluded, byproduct floor) |
