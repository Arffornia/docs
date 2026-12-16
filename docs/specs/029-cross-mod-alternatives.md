# 029 · Cross-mod alternative recipes and multi-mod Arffornia machines

| | |
|---|---|
| **Status** | Proposed. Every open question carries a recommendation |
| **Milestone** | M3 · Gameplay foundations; board 4, Jalon Bêta 2 |
| **Repos** | Arffornia_Mods (recipe fields, machine logic, JEI), docs (generator, proof, lints, schema), Arffornia_Website (graph viewer, in game through the same package) |
| **Related** | Owner vision of 2026-12-16 · power and locks principle 2026-12-09 ([decision log](../decisions/log.md)) · cross-mod synergy idea [docs#152](https://github.com/Arffornia/docs/issues/152) · machine mapping [docs#155](https://github.com/Arffornia/docs/issues/155) · [017](017-progression-model/spec.md) with [generator](017-progression-model/generator.md), [completability](017-progression-model/completability.md), [design rules](017-progression-model/design-rules.md), [mod tags](017-progression-model/mod-tags.json) · [026](026-noyau-stage-1.md) (basics, N1-N8) · [028](028-first-arffornia-materials.md) (Assembler, three combos) · research of 2026-12-16 in `ops/burst-2026-12-16/` (graph audit, machine inventory, progression state of the art, slice candidates) |
| **Out of scope, specced elsewhere** | Which new machines exist and how they look (machine catalogue). The playable slice (mods, stages, snapshot). This spec gives both the rules and data formats they must follow |

## Summary

Brian wants players to be **rewarded, never forced**, for running more mods. Today that idea has three
recipes (spec 028 combos), no field in the model, no proof and no display. This spec makes it a system:

1. **Every Arffornia component has one base recipe.** It runs on a neutral drive (the firebox) and
   needs no mod outside the mods the component serves. The generator prices every count on it, so a
   player who never uses an alternative still finishes each stage on budget.
2. **Alternatives are extra machine recipes** of the same component that spend a different currency:
   another mod's material, another mod's drive (Create rotation), or a byproduct. They never run at
   the crafting table, never change speed or energy, and pay a **fixed, moderate gain**: 1.15x to
   1.5x for one extra currency, 1.5x to 2.0x for two or more, **2.0x hard cap**, measured in pack
   items per output so batch sizes cannot dodge it.
3. **A multi-mod machine** is an Arffornia machine whose alternatives draw on several mods, for
   example "Create rotation **plus** another mod's oil". The requirement sits on the alternative recipe
   only. The machine and its base recipes stay neutral. This reconciles the vision with log 2026-12-09
   (2): "a machine that serves mod X never requires mod Y's power".
4. **The proof learns alternatives, drives and Arffornia machines.** A base-only pass proves no
   milestone depends on an alternative. Sixteen new lints (`alt_*`, `machine_*`, `category_*`,
   `breadth_reward_band`) check gain bands, loops, roles and category coverage.
5. **The graph shows it.** The snapshot gains optional `machines`, `components` and display
   `categories`. Cards show the machines a milestone needs and an "alt" pill. A Routes panel lists
   the base route and each alternative with its gain, drive and the categories of its extra mods.
   JEI and the machine screen say the same in game, in English and French.

## Goals

- Breadth pays: a player running the alternatives of a stage spends **10 % to 40 % fewer pack items**
  on its Arffornia components than a base-only player (target 25 %).
- Nothing is forced: every milestone and every Noyau module is completable with base recipes only.
  This is proven on every proposal, not assumed.
- No alternative is overpowered or dead: each one has a computed gain inside its band and a stated
  reason to exist.
- Each ingredient is a real part of the product (structure, motion, energy, binding...). The mod it
  comes from fits that role.
- Players see the machines, the alternatives and the mod categories on the website graph, in the
  in-game graph and in JEI.
- Data formats precise enough that Mods, docs and Website work can start in parallel.

## Non-goals

- The machine catalogue itself: which new machines (heavy forming, precision engraving, chemistry)
  exist, their models and process sheets. This spec only gives the catalogue file format and the rules
  a machine must pass.
- The playable slice (Create, AE2, Ars Nouveau, Farmer's Delight). The slice uses this spec. Its
  mods, milestones and snapshot are another document.
- Final counts. All numbers below are first values for the playtest; gains marked *est.* are hand
  estimates that the tool replaces with computed values.
- Speed or energy upgrades. Owner rule 2026-12-08 ("no buff over vanilla") stands. See D8.
- Alternatives for other mods' recipes. Pack machines and their recipes are never replaced
  (2026-12-08). Alternatives exist only for Arffornia components, in Arffornia machines.
- A global quality or tier system on items. Research shows bonuses scoped to one machine are liked
  and global ones are divisive (Factorio Foundry against quality).

## Vocabulary

| Term | Meaning |
|---|---|
| Component | An `arffornia:` item made by an Arffornia machine and consumed by keystones, deliveries or a Noyau module (spec 028 parts, spec 026 basics) |
| Base recipe | The one recipe of a component that every player can run. `route.kind: base` |
| Alternative | Another recipe of the same component in an Arffornia machine. `route.kind: alternative`, names its base |
| Currency | What an alternative spends that the base does not: a mod's item or fluid, a drive, a raw resource family |
| Drive | What powers a machine: `firebox` (vanilla fuel, neutral), `fe` (any mod), `rotation` (Create), `source` (Ars Nouveau, D5) |
| Neutral input | A vanilla item or fluid, an `arffornia:` item or fluid, or a `c:` tag that a vanilla item fills or that at least two pack mods fill |
| Serves | The mods whose keystones consume a component, and their display categories. Computed from the recipe graph, never typed by hand |
| Pack items, `P(x)` | Spec 026 rule N5: the vanilla and other-mod items consumed by all the Arffornia recipes behind `x`, priced on base routes. A bucket (1,000 mB) of another mod's fluid counts 1. Water and lava count 0. A byproduct is credited at its own `P` |
| Gain | `P(output) on the base route / P(output) on the alternative`, per output item, inputs priced on base routes |
| Multi-mod machine | An Arffornia machine with alternatives that draw on two or more non-Arffornia mods. Not a machine type: a property of its recipe set |

## Player experience

**Lina, newcomer, plays Create only.** She builds the Assembler with a firebox. JEI shows the
thermopile's base recipe first, labelled "Base route". Under it a dashed recipe reads "Alternative ·
+50 % · Immersive Engineering (Energy)". She ignores it. Her stage 1 still costs the 1,337 pack items
the generator planned: the counts were priced on her route.

**Marc, veteran, runs Create, Immersive Engineering and Ars Nouveau.** On the website graph, the
Heat Generator milestone card shows an Assembler icon and a small "2 alt" pill. He opens the card. The
Routes panel lists the thermopile: base (Assembler, any drive), constantan (+50 %, Energy chip) and
nothing magic. For waxed wire he sees a magebloom fibre route (+50 %, Magic chip). He plants
magebloom because the gain is printed and the source is a farm he wanted anyway.

**A team of four.** One player runs Create rotation into the Assembler's kinetic port. The machine
screen's status tab now reads "Alternative recipe running: quenched steel gear, +67 %". Nobody had to
switch anything: the machine picks the best runnable recipe.

**What nobody sees:** a recipe that only works with an alternative, a loop that multiplies items, a
"+300 %" route that makes the base pointless, or a magic input with no reason to be there. The proof
and lints block those before a snapshot is published.

## Design

### Rules

| # | Rule | Why | Lint |
|---|---|---|---|
| X1 | Every component has exactly one base recipe, runnable on the firebox | Never forced (log 2026-12-09 (2), docs#152) | `alt_only_route`, `base_needs_drive` |
| X2 | A base recipe uses only neutral inputs, plus items of the mods it serves when it serves one mod only. A shared component (2+ mods or a module) is fully neutral | 2026-12-08: "a machine needs Create power only when it makes components for Create content" | `base_forces_mod` |
| X3 | Alternatives are `arffornia:machine` recipes only. Never a crafting table or a hand step | Ties the reward to automation, never to hand grind (Satisfactory alternates are machine-only) | `alt_handcraft` |
| X4 | An alternative spends a different currency: another mod, drive, machine or raw resource family | "Same inputs, more output" kills the base route | `alt_same_currency` |
| X5 | Gain bands, below. Hard cap 2.0, which is the spec 028 "+100 % at most" measured in pack items | Moderate, fixed, printed (DSP +25 %, Foundry +50 %, Mekanism +1x per tier) | `alt_gain_band`, `alt_gain_tier` |
| X6 | An alternative has the base's `time` and `energy`, or more. Never less | Owner 2026-12-08: no speed or energy buff | `alt_speed` |
| X7 | No chance outputs on an alternative | Random rewards are a design-rules R1 failure | `alt_random_output` |
| X8 | No positive loop: a cycle of recipes, alternatives included, never returns more of an item than it consumed | Duplication exploit | `alt_loop` |
| X9 | Each alternative states one `why` and each non-neutral input one `role`, matching its source mod's categories | No dead alternative, no "recipe bent to feed the pack" | `alt_why_missing`, `ingredient_role_mismatch` |
| X10 | Alternatives are visible from the start, dimmed until reachable. Never a random unlock | Satisfactory hard-drive RNG is the top complaint | none (display rule) |
| X11 | An alternative may open later than its base (later tech makes old parts cheaper). It should not open earlier | Relief beats; no stage shortcut | `alt_earlier_than_base` |
| X12 | Counts are priced on base routes only. The breadth saving of a stage stays in a band | Breadth is a reward, the base player is on budget | `breadth_reward_band` |
| M1 | Every Arffornia machine is in the catalogue with a neutral drive. Its controller and mandatory blocks have neutral recipes | 2026-12-09 (2) | `machine_unmapped`, `machine_forces_mod` |
| M2 | A requirement on another mod's drive or fluid sits on an alternative recipe, never on the machine or a base recipe | Reconciles the vision with 2026-12-09 (2) | `base_needs_drive`, `machine_forces_mod` |
| M3 | A shared machine serves at least 3 display categories by the end of its stage band | "Few shared machines, many categories" (vision) | `machine_single_category` |
| K1 | Each display category with full-class content mods gets at least one Arffornia component per stage band | Magic vanishes after stage 7 today (audit) | `category_no_component` |
| K2 | From stage 2, a stage's alternatives draw on at least 3 display categories, one of them Magic or Agriculture | Reward many categories, not only tech | `alt_coverage` |

### Gain bands and tuning

`gain = P_base(output) / P_alt(output)`, per output item. Fluids are priced per mB from their
producing recipe. Energy, time and drive cost are not priced: they are the currency, not the price.

| Extra currencies of the alternative | Target band (warning outside, `alt_gain_tier`) | Hard limits (`alt_gain_band`) |
|---|---|---|
| 1 (one mod's input, or one drive) | 1.15 to 1.50 | error above 2.00; warning below 1.10 |
| 2 or more (multi-mod) | 1.50 to 2.00 | error above 2.00; warning below 1.10 |
| `why: skip_step` substitution | 1.00 to 1.50 | error above 2.00; warning below 1.00 |

Further numbers:

| Quantity | Rule | Lint and severity |
|---|---|---|
| Authored `gain` (shown in JEI) | within 10 points of the computed gain | `alt_gain_mismatch`, warning |
| Chain gain of a delivered basic or flagship: `P_base / P_best`, where `P_best` takes the best route at every step | at most 3.0; error above 4.0 | `alt_chain_gain`, warning, error |
| Breadth saving of stage `n`: `1 − L_best(n) / L_base(n)` over the Arffornia components the stage delivers and its module | 0.10 to 0.40, target 0.25; stage 1 exempt below | `breadth_reward_band`, warning |
| Output counts | whole numbers; round the recipe, never the gain | none |
| Alternatives per component | at most 3, of which at most 1 per extra mod | `alt_crowded`, info |

Rounding a recipe into its band: pick the smallest whole counts that put the gain inside the band.
Scale the batch of the base (two base crafts' inputs, three outputs) rather than invent fractional
yields.

### Data: recipe fields (Arffornia_Mods)

Two optional fields on the `arffornia:machine` codec (`recipe/MachineRecipe.java`). A recipe with
neither is a base recipe, so every shipped base recipe stays valid.

```json
{
  "type": "arffornia:machine",
  "machine": "arffornia:assembler",
  "ingredients": [
    {"ingredient": {"item": "arffornia:blister_steel"}, "count": 3},
    {"ingredient": {"item": "create:cogwheel"}, "count": 2}
  ],
  "fluid_ingredients": [{"tag": "c:plantoil", "amount": 100}],
  "results": [{"id": "arffornia:steel_gear", "count": 2}],
  "energy": 2000,
  "time": 200,
  "drive": {"type": "rotation", "min_rpm": 64},
  "route": {
    "kind": "alternative",
    "base": "arffornia:assembler/steel_gear",
    "gain": 67,
    "why": "spare_drive",
    "roles": {"c:plantoil": "heat"}
  },
  "neoforge:conditions": [
    {"type": "neoforge:mod_loaded", "modid": "create"},
    {"type": "neoforge:not", "value": {"type": "neoforge:tag_empty", "tag": "c:plantoil"}}
  ]
}
```

| Field | Type | Meaning |
|---|---|---|
| `drive` | optional object `{type, min_rpm?}` | The recipe runs only when the machine's drive port holds this drive. `type`: `firebox`, `fe`, `rotation`, `source`. `min_rpm` only with `rotation`, default 32. Absent: any drive. Only on alternatives (`base_needs_drive`) |
| `route.kind` | `base` or `alternative` | Default `base` when `route` is absent |
| `route.base` | recipe id | The base recipe of the same main result. Required for an alternative; must exist and have the same `machine` or a machine of the same process |
| `route.gain` | integer, percent | The gain shown to players, `round((gain − 1) × 100)`. Checked against the computed value |
| `route.why` | enum | `better_material` (a real better material, e.g. constantan), `byproduct_use` (turns another mod's byproduct into value), `skip_step` (removes a step of the base chain), `spare_drive` (uses a drive the player already runs), `abundant_input` (a resource another mod makes in bulk) |
| `route.roles` | map, item id or tag to role | One entry per non-neutral input. Roles below |

**Roles** and the display categories a source mod must have for each (`ingredient_role_mismatch`
warns otherwise):

| Role | Real meaning | Allowed source categories |
|---|---|---|
| `structure` | carries load: frames, plates, shells | Tech, Decoration, Exploration |
| `motion` | moves: shafts, gears, bearings, a rotation drive | Tech, Energy, Logistics, Transport |
| `energy` | stores or converts energy: cells, thermocouples, coils | Energy, Tech, Magic |
| `control` | senses or decides: detectors, circuits, processors | Tech, Storage, Logistics |
| `storage` | holds matter or data | Storage |
| `binding` | joins: glue, resin, infusion | Magic, Agriculture, Food |
| `organic` | grown matter: fibre, bark, oil, compost | Agriculture, Food, Magic |
| `heat` | gives or takes heat: fuel, coke, quench oil | Energy, Tech |
| `optics` | bends or cuts light: crystals, lenses | Tech, Storage, Magic |

**Machine behaviour** (`machine/RecipeProcessor.java`). With `RecipeSelection.AUTO`, candidates are
tried in this order: alternatives by computed-at-load `gain` descending, then the base, then by id. A
recipe whose `drive` does not match the current drive block is skipped. So a machine with the right
inputs and drive runs the alternative, and falls back to the base otherwise. The machine status gains
`ALTERNATIVE` (running an alternative) for the screen's status tab.

### Data: machine catalogue (docs)

New file `docs/specs/017-progression-model/machines.json`, read by `recipe_graph.py`, the generator and
the website. It replaces the name guess that maps `arffornia:machine` to `machine_casing` (docs#155).

```json
{
  "format": "arffornia.machine-catalogue/1",
  "machines": {
    "arffornia:assembler": {
      "name": {"en": "Assembler", "fr": "Assembleur"},
      "controller": "arffornia:assembler_controller",
      "process": "joining",
      "stage": 1,
      "drives": ["firebox", "fe", "rotation"],
      "status": "shipped"
    },
    "arffornia:smelter": {
      "name": {"en": "Smelter", "fr": "Fonderie"},
      "controller": "arffornia:smelter_controller",
      "process": "heat_treatment",
      "stage": 1,
      "drives": ["firebox", "rotation"],
      "status": "shipped"
    },
    "arffornia:alloy_furnace": {
      "name": {"en": "Alloy Furnace", "fr": "Four à alliages"},
      "controller": "arffornia:alloy_crucible",
      "process": "alloying",
      "stage": 1,
      "drives": ["firebox", "fe", "rotation"],
      "status": "shipped"
    }
  }
}
```

| Field | Rule |
|---|---|
| `process` | One physical operation: `heat_treatment`, `alloying`, `joining`, `forming` (hammer, press), `engraving` (scribe, lap, etch), `chemistry` (mix, distil, ferment), `firing` (kiln), `separation`, `exotic` (accelerator). Recipes of a machine all use its operation; what it makes may serve any category |
| `drives` | Must contain `firebox`, except `exotic` (FE is the endgame gate, spec 022). Else `machine_forces_mod` |
| `stage` | The stage its base recipes open. Checked against `MachineRecipe.stage` when a recipe sets it |
| `status` | `shipped`, `planned`. A planned machine may carry proposal recipes through `RECIPES=` overrides |

The French names are proposals for the i18n pass.

### Data: display categories (docs)

Brian's categories are not the 15 tags. `mod-tags.json` gains a `categories` block that maps tags to
eleven display categories, in priority order. A graph's primary category is the first that matches
its tags, unless the mod has an explicit `primary`.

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
"primary": {"mysticalagriculture": "agriculture", "create": "tech", "ae2": "storage"}
```

A new tag `transport` (carts, trains, rockets) joins the 15. The tag fixes of the machine inventory
(drop `botania`, `bloodmagic`, `ars_additions`; tag about 45 untagged content mods) are a separate
mechanical PR this spec depends on.

### Proof: what `recipe_graph.py` and `progression_check.py` learn

| Change | Where | Detail |
|---|---|---|
| Machine from the catalogue | `recipe_graph.py` machine lookup | `arffornia:machine` needs `machines[recipe.machine].controller`. A machine missing from the catalogue is `machine_unmapped` (error). Closes docs#155 |
| Drives as sources | `recipe_graph.py`, new `DRIVES` table | Pseudo-items `drive:firebox` (makeable once `arffornia:firebox` is), `drive:fe` (any FE generator item in the dump's `c:` energy producers list plus a curated list), `drive:rotation` (any of `create:water_wheel`, `create:large_water_wheel`, `create:windmill_bearing`, `create:steam_engine`, `create:hand_crank` for `min_rpm` ≤ 32, plus `arffornia:kinetic_input_port`), `drive:source` (`ars_nouveau:source_jar` plus a sourcelink). A recipe with `drive` needs that pseudo-item |
| Machine stage | `recipe_graph.py` | `MachineRecipe.stage`, when set, makes the recipe active only once that stage is open. Today it is enforced in game and invisible to the proof (audit risk 5) |
| Route fields | `compact` output | Each Arffornia recipe node carries `kind`, `base`, `drive`, `mods` (non-neutral source mods of its inputs and drive) |
| Base-only pass | `check --base-only`, and a second pass in `progression_check.py` | Alternatives removed. Every milestone, unlock and module must still pass. A difference from the full pass is `alt_only_route` (error), naming the item and the alternative it relied on |
| Gain pass | new `scripts/alternatives.py`, called by `progression_check.py` | Computes `P` on base routes, then gain, chain gain, breadth saving and the `alt_*` lints. Writes them into `arffornia.progression-check/1` with the existing badge rules |
| Skip-one-mod pass | `progression_check.py --skip-each-mod`, off by default, on in CI on fixtures | For each non-Arffornia mod with a graph, removes its items and recipes. A Noyau module that fails is `base_forces_mod` (error) naming the mod. Turns design rule P1 into a proof for modules |

`alt_loop` is computed on the compact graph: for each strongly connected component containing an
alternative, the product of `output / input` along each cycle of the same item must be at most 1.

### Generator changes (`progression_gen.py`)

| Change | Detail |
|---|---|
| Pricing | `P` of a component uses its base recipe. Today it uses the hand recipe (spec 026 N3). Where a 026 basic has no machine base recipe yet, the hand recipe stays its base until migrated |
| `machines` per milestone | The Arffornia machines in the base route of its delivered components and of its unlocks' Arffornia inputs. Sorted by first stage, at most 4 |
| Top-level `machines` | Copied from the catalogue, plus `makes` (component ids) and `serves` (display categories, computed) |
| Top-level `components` | Every component delivered by a milestone or a module, with its routes. Below |
| Graph `categories` | Display categories from the graph's tags; `primary` first. The `tutorial` graph gets none and loses its `mod_id` (audit Q7) |
| Arffornia namespace | Still excluded from gating: Arffornia machines open with their stage (spec 028). They appear as `machines`, not as milestones (D6) |

### Snapshot schema (optional fields, `schema_version` stays 1)

Added to `progression-model.schema.json` as optional properties. Old snapshots stay valid. The
website's vendored copy is refreshed in the same release.

```json
"machines": {
  "arffornia:assembler": {
    "name": {"en": "Assembler", "fr": "Assembleur"},
    "icon_item": "arffornia:assembler_controller",
    "process": "joining", "stage": 1, "drives": ["firebox", "fe", "rotation"],
    "makes": ["arffornia:thermopile", "arffornia:steel_gear", "arffornia:waxed_wire"],
    "serves": ["energy", "tech", "storage"]
  }
},
"components": {
  "arffornia:thermopile": {
    "serves": ["energy"],
    "routes": [
      {"recipe": "arffornia:assembler/thermopile", "kind": "base", "machine": "arffornia:assembler",
       "inputs": [{"item": "arffornia:waxed_wire", "count": 2}, {"item": "minecraft:iron_ingot", "count": 1},
                  {"item": "arffornia:gunmetal_ingot", "count": 1}],
       "output": 1, "stage": 1, "drive": null, "mods": [], "pack_items": 3.5},
      {"recipe": "arffornia:assembler/thermopile_constantan", "kind": "alternative", "machine": "arffornia:assembler",
       "inputs": [{"item": "arffornia:waxed_wire", "count": 4}, {"item": "#c:ingots/constantan", "count": 2},
                  {"item": "arffornia:gunmetal_ingot", "count": 2}],
       "output": 3, "stage": 1, "drive": null, "mods": ["immersiveengineering"], "categories": ["energy", "tech"],
       "gain": 1.5, "why": "better_material", "roles": {"#c:ingots/constantan": "energy"}}
    ]
  }
}
```

On a milestone: `"machines": ["arffornia:smelter", "arffornia:alloy_furnace", "arffornia:assembler"]`.
On a graph: `"categories": ["energy", "tech"]`. Inputs reuse `itemCount`; a fluid input is
`{"fluid": "<id or #tag>", "amount": <mB>}`.

### Display

**Website graph** (`Arffornia_Website/packages/progression-graph/src`, `view.ts`, `tags.ts`,
`i18n.ts`, `types.ts`). The same package runs in game (CEF) and in the launcher, so this is one change.

| Element | What it shows | Rule |
|---|---|---|
| Category chips | The 11 display categories, each with its glyph and colour, and counts. Raw tags stay searchable | Never colour only: a glyph per category. Colours from the ArfKit palette, checked for contrast in light and dark |
| Card edge | A 3 px bar in the graph's primary category colour | Same on the website, launcher and CEF |
| Machine badges | Up to 3 machine icons on the card, `+N` beyond; tooltip "Needs: Assembler, Smelter" | From `milestone.machines`. Honors 2026-12-08: shown because it stays small |
| Stage header | "New machines" with the icons of machines whose `stage` is this stage | Machines are not graph nodes |
| Alt pill | "2 alt" on a card when its delivered components have alternatives | Dimmed when none is reachable at the card's stage |
| Routes panel | In the milestone drawer, per delivered component: the base route first (solid), then alternatives (dashed border), each with machine icon, inputs, drive icon, gain pill "+50 %", the category chips of its extra mods, the `why` sentence, and "from stage N" | Click a category chip to filter the graph by it |
| Machines tab | One row per machine: process, stage, drives, what it makes, a small matrix of categories served | Answers "few shared machines across categories" at a glance |

No dashed edges between milestones for alternatives (D6): alternatives are recipe-level, and edges
would crowd the spine.

**In game.**

| Place | What it shows |
|---|---|
| JEI, Arffornia machine categories | Base recipe labelled "Base route". Alternatives after it with a dashed frame, "Alternative · +50 %", source mod names with category glyphs, and the drive condition ("Needs Create rotation, 64 RPM") |
| Component tooltip (Shift) | "Base: Assembler. Alternatives: Immersive Engineering +50 %, Ars Nouveau +50 %" |
| Machine screen (vanilla grey frame, animated process diagram, decision 2026-12-16) | Status tab: "Alternative recipe: quenched steel gear, +67 %", or "Base recipe". The diagram is the same; no glow, no special effect |
| In-game graph (CEF) | Same as the website |
| Guide page per machine | Base recipes, then a table of alternatives with their story |

All strings in English and French (`en_us.json`, `fr_fr.json`, website `i18n.ts`). `why` sentences:

| `why` | English | French |
|---|---|---|
| `better_material` | A better material from another mod | Un meilleur matériau d'un autre mod |
| `byproduct_use` | Turns another mod's byproduct into value | Valorise un sous-produit d'un autre mod |
| `skip_step` | Skips a step of the base chain | Évite une étape de la chaîne de base |
| `spare_drive` | Uses a drive you already run | Utilise un entraînement que vous avez déjà |
| `abundant_input` | Uses a resource another mod makes in bulk | Utilise une ressource qu'un autre mod produit en masse |

### Examples with real items

Pack-item values are hand estimates (*est.*) from the 16 Dec dump's recipes. `alternatives.py`
replaces them. Waxed wire `P` 0.75, gunmetal 1.0, blister steel 1.5, wood tar 0.012 per mB, another mod's fluid 0.001 per mB (1 per bucket).

| # | Recipe | Machine, drive | Inputs → output | Currencies | Gain *est.* | Band | Role, why | Real story |
|---|---|---|---|---|---|---|---|---|
| E1 | `smelter/crucible_steel_coke` (shipped) | Smelter, any | 2 blister steel + 1 clay + 1 `#c:coal_coke` → 3, against base → 2 | IE or Railcraft | 1.20 | 1: ok | heat, `better_material` | Huntsman fired crucibles with coke |
| E2 | `assembler/thermopile_constantan` (shipped, **retuned**) | Assembler, any | today 2 waxed wire + 1 constantan + 1 gunmetal → 2, gain 2.00, above the 1-currency band. Proposed 4 waxed wire + 2 `#c:ingots/constantan` + 2 gunmetal → 3 | IE | 1.50 | 1: ok | energy, `better_material` | Iron-constantan (type J) gives three times the voltage of copper-iron |
| E3 | `assembler/crystal_detector_certus` (shipped, **retuned**) | Assembler, any | today 1 charged certus + 1 waxed wire + 1 gunmetal → 2, gain 2.73, **error**. Proposed same inputs → 1 | AE2 | 1.36 | skip_step: ok | control, `skip_step` | Pickard's silicon detector needs no galena roasting |
| E4 | `assembler/waxed_wire_magebloom` (new) | Assembler, any | 1 copper + 1 `ars_nouveau:magebloom_fiber` + 1 honeycomb → 6, against base with string → 4 | Ars Nouveau | 1.50 | 1: ok | organic, `better_material` | A finer, stronger fibre wraps thinner insulation, so the same copper makes more wire |
| E5 | `smelter/wood_tar_bark` (new) | Smelter, any | 4 logs + 2 `farmersdelight:tree_bark` → 1 charcoal + 375 mB wood tar, against base 250 mB | Farmer's Delight | 1.29 | 1: ok | organic, `byproduct_use` | Birch-bark tar is the oldest glue; bark is the tar-rich part. The bark is a byproduct of stripping logs |
| E6 | `assembler/steel_gear_quenched` (new, the JSON above) | Assembler, **rotation 64 RPM** | 3 blister steel + 2 `create:cogwheel` + 100 mB `#c:plantoil` → 2, against base 3 blister steel + 1 cogwheel → 1 | Create rotation + IE or Create Crafts & Additions oil | 1.67 | 2: ok | heat, `spare_drive` | Brian's example. The cam hammer at full speed forges near-net blanks, the oil quench stops cracking, so less steel is trimmed |
| E7 | Polymer Plate, migrated from spec 026 | Assembler lever press, any | **New base:** 3 paper + 100 mB wood tar → 1 (paper phenolic laminate, Pertinax 1910s). Alt A: 2 `farmersdelight:canvas` + 100 mB tar → 2 (Tufnol). Alt B: 2 `industrialforegoing:plastic` + 1 `#c:plates/iron` → 1, today's crafting recipe moved into the machine | A: Farmer's Delight. B: Industrial Foregoing | A 1.17; B 1.40 | 1: ok | A organic, `better_material`; B structure, `abundant_input` | Canvas-reinforced phenolic sheet was the first engineering plastic |

E6 is the "Create rotation plus another mod's fluid" machine Brian described, on a shipped machine. A
heavy forming machine from the catalogue would inherit it. E4, E5 and E7 A give the slice its magic
and agriculture rewards. Stage 1 then has alternatives from Energy/Tech (E1, E2, E6), Storage (E3),
Magic (E4) and Agriculture (E5): `alt_coverage` passes.

## Testing

| Check | How | Where |
|---|---|---|
| Codec | Round-trip of `drive` and `route`, with and without, in JSON and stream codecs | Mods unit test |
| Base still runs | Per alternative: the base runs on a firebox in a world without the alternative's mod items | Mods GameTest |
| Drive condition | E6 runs with rotation at 64 RPM; at 32 RPM or on a firebox the machine falls back to the base | Mods GameTest |
| Order | With both recipes runnable, the alternative runs; status is `ALTERNATIVE` | Mods GameTest |
| No loop | `alt_loop` on the compact graph of a dump; a synthetic positive loop fails | docs unit test, then CI |
| Each lint | One failing and one passing synthetic fixture per lint code | `scripts/test_alternatives.py` |
| Gain values | E1 to E7 as a fixture: computed gains within 0.01 of the fixture's expected values; E3 as shipped is an error | `scripts/test_alternatives.py` |
| Machine mapping | An Assembler recipe needs `assembler_controller` (docs#155) | `scripts/test_recipe_graph.py` |
| Base-only proof | `make progression-check DUMP=…` runs both passes; verdict `clean`, 0 `alt_only_route` | docs, manual on each dump, CI on fixtures |
| CI without a dump | New target `make progression-alt-check`: the 028 `recipes.jsonl` plus a `029` fixture through `alternatives.py` | docs CI, part of `make check` |
| Personas, static | From the generator: per stage, `L_base` (newcomer, no alternative), `L_best` (veteran, all alternatives), skip-one-mod pass (player who refuses a mod). Report in `/tmp/arffornia-personas.md`. Breadth saving in band, base persona completes every stage | docs, per proposal |
| Personas, played | In the slice playtest: one scripted run ignoring all alternatives reaches the Relay Core; one using them is faster | Mods playthrough harness, slice work |
| Display | Vitest on the Routes panel and badges; Playwright screenshots FR and EN, admin and non-admin, light and dark; a separate evaluator says from screenshots what the player does next | Website |
| JEI and screen | `mc-ui-check` at GUI scales 2 to 4, FR and EN | Mods |

## Migration

| Step | Change | Risk |
|---|---|---|
| 1 | Catalogue file with the three shipped machines; `recipe_graph.py` uses it (docs#155) | The stage 1 proof changes: it now needs the real machines. Re-run on the 16 Dec dump and record the result in this spec |
| 2 | Lints land as warnings for one release, except `alt_only_route`, `alt_loop`, `alt_gain_band` above 2.0, `machine_unmapped`: errors from day one | Known findings on staging v6: the 026 stage 2 and 3 basics force Oritech, Industrial Foregoing, PneumaticCraft and Just Dire Things (`base_forces_mod`); E2 and E3 as shipped |
| 3 | Mods: `drive` and `route` fields, processor order, `ALTERNATIVE` status; annotate E1, retune E2 and E3 | E3 halves the certus output: a player with a stock of detectors sees no change, new crafts give 1 |
| 4 | Mods: E4, E5, E6 | Each behind `neoforge:conditions` on its mod or tag |
| 5 | Stage 2 and 3 basics (026) get neutral machine base recipes; today's crafting recipes become alternatives in the machine (E7 is the first) | Changes counts of stages 2 and 3; re-run the generator. Coordinate with the slice, which needs the same change |
| 6 | Schema optional fields; generator emits them; website vendor refresh; viewer | An old website rejects a new snapshot (unknown properties): release the website first |
| 7 | Mod tags: `categories` block, `transport` tag, tag fixes | Viewer chips change names; no data loss |

No player data migrates. Recipes are datapack data and reload.

## Decisions needed

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | Where does a multi-mod requirement sit? | A. On alternative recipes only; the machine and its base recipes stay neutral. B. On the machine (a machine that needs Create rotation) | **A.** It is the only reading that keeps log 2026-12-09 (2). A machine can still be "the Create plus oil machine" in practice, because its best recipes need both |
| D2 | Gain bands | A. Tiered: 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0. B. Flat: 1.1 to 2.0 for all | **A.** Rewards combining more mods, which is the vision, and keeps a single-mod bonus near the DSP and Foundry range. Tradeoff: E2 and E3 must be retuned |
| D3 | Measure the +100 % cap in pack items per output, not in output count per craft | A. Pack items. B. Output count | **A.** Output count can be gamed with batch sizes and ignores cheaper inputs (E3 is 2.73x in pack items while showing "x2") |
| D4 | Drive-conditioned alternatives (needs rotation at 64 RPM) | A. Allowed on alternatives. B. Not at all | **A.** This is Brian's Create example. Base recipes never have one (`base_needs_drive` is an error) |
| D5 | Ars Nouveau Source as a fourth drive | A. Model `source` now; build the drive block with the slice. B. Later | **A.** Spec 028 already planned "magic sources as a fourth block". The block must look mechanical (a jar coupling), with no glow |
| D6 | How the graph shows machines and alternatives | A. Machine badges on cards and new machines in stage headers; alternatives as a pill and a Routes panel. B. Machines as nodes and dashed alternative edges | **A.** Keeps the 2026-12-08 rule "shown only if readable". Tradeoff: alternatives are one click away, not on the canvas |
| D7 | Display categories | A. The 11 categories above, mapped from tags, plus a `transport` tag. B. Show raw tags | **A.** Brian's words (agriculture, energy, transport), each with a glyph |
| D8 | Alternatives never change time or energy | A. Keep the 2026-12-08 rule. B. Allow an energy discount | **A** for the playtest. Revisit if alternatives feel too weak |
| D9 | Chain gain bound | A. Warning above 3.0, error above 4.0. B. No bound | **A.** Mekanism's x5 ore line is the upper bound players accept; a base-only player then pays at most 3x a breadth player on a delivered part |
| D10 | Breadth saving target per stage | A. 10 % to 40 %, target 25 %. B. Higher, 30 % to 60 % | **A.** Felt but not mandatory. A higher saving makes the alternatives the real game and the base a trap |
| D11 | Retire the 026 crafting-table basics as bases (step 5) | A. Yes, stage by stage, starting with stage 2 for the slice. B. Keep them as bases | **A.** They force 2 to 3 mods each and break X2 and the vision |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort | Depends on |
|---|---|---|---|---|---|
| 1 | Machine catalogue and machine mapping | docs | `machines.json` with the three shipped machines; `recipe_graph.py` uses it; unit test (Assembler recipe needs `assembler_controller`); `machine_unmapped` error; 16 Dec dump re-run recorded here. Closes docs#155 | S | none |
| 2 | Drives, machine stage and route fields in the recipe graph; base-only pass | docs | `DRIVES` table; `MachineRecipe.stage` honoured; `compact` emits `kind`, `base`, `drive`, `mods`; `check --base-only`; `alt_only_route`; unit tests with synthetic fixtures | M | 1 |
| 3 | Gain computation and `alt_*` lints | docs | `scripts/alternatives.py`; lints X3 to X12 with ids above; E1 to E7 fixture gives the expected gains; `make progression-alt-check` in `make check` | M | 2 |
| 4 | Machine and category lints, skip-one-mod pass | docs | `machine_forces_mod`, `machine_single_category`, `category_no_component`, `alt_coverage`, `breadth_reward_band`, `--skip-each-mod`; rows added to design-rules.md as families X, M, K | M | 3 |
| 5 | Display categories and tag fixes | docs | `categories` and `primary` in `mod-tags.json`; `transport` tag; stale and missing tags fixed; generator writes graph `categories` | S | none |
| 6 | Schema and generator output | docs | Optional `machines`, `components`, milestone `machines`, graph `categories` in the schema; generator emits them; schema tests; sample run recorded in generator.md | M | 3, 5 |
| 7 | Recipe fields and machine behaviour | Mods | `drive` and `route` in `MachineRecipe` codecs; processor order and drive check; `ALTERNATIVE` status; GameTests: base runs without alt items, drive fallback, order | M | none |
| 8 | Annotate and retune shipped combos; add E4, E5, E6 | Mods | E1 annotated; E2 and E3 at the counts above; E4 to E6 behind conditions; one GameTest per recipe; `make progression-alt-check` clean on a new dump | M | 7, 3 |
| 9 | JEI, tooltip, screen status, guide | Mods | Base and alternative labels, gain pill, drive line, category glyphs; FR and EN; `mc-ui-check` at scales 2 to 4 | M | 7 |
| 10 | Viewer: chips, card bar, machine badges, alt pill, Routes panel, Machines tab | Website | Vendored schema refreshed; Vitest; Playwright FR/EN, admin and non-admin; evaluator verdict on screenshots | L | 6 |
| 11 | Stage 2 basics with neutral machine bases (E7 first, then Energy Lattice, Machine Core Pack, Growth Matrix) | Mods, docs | Each has a neutral base and its old recipe as an alternative; skip-one-mod pass green for the stage 2 module | M | 8, slice spec |

Order: 1 and 5 and 7 start in parallel. Then 2, 3, 4 in docs and 8, 9 in Mods. Then 6 and 10. Item
11 goes with the slice.
