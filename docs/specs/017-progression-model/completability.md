# Completability of the current tree

| | |
|---|---|
| **Status** | First pass of initiative [#28](https://github.com/Arffornia/docs/issues/28), for Brian's review |
| **Input** | Recipe dump of the pack (Provisioning `main`, 328 mods, [Mods#59](https://github.com/Arffornia/Arffornia_Mods/pull/59)) and [`current-tree-2026-07-31.json`](current-tree-2026-07-31.json) |
| **Tool** | [`scripts/recipe_graph.py`](https://github.com/Arffornia/docs/blob/main/scripts/recipe_graph.py), `make progression-check DUMP=<dir>` (about 3 minutes on the full pack) |

The lint of [spec 017](spec.md) checks the shape of the tree. This check replays the tree on the
real recipes of the pack: for every milestone, can a player make the items it asks to deliver to
the Space Elevator with the stages open at that point? Since [ADR 0017](../../decisions/0017-milestones-complete-in-the-space-elevator.md)
delivery is the only way to complete a milestone; owning or crafting its unlock never counts.

## Summary

- **111 of 194** milestones are completable with their own prerequisites only.
- **65** are completable, but only through a milestone of the same or an earlier stage that is not
  one of their prerequisites. With the 80 % rule a player can skip that milestone and get stuck.
  The tool proposes links and reruns the check with them; for 9 milestones the links it finds are
  not enough, marked "(not enough)".
- **18** are not completable with the stages open at that point. The cause is one of: an unlock
  whose machine is gated at a later stage, a delivery of an item the milestone itself unlocks, or a
  Crafter recipe that is never craftable (this first pass predates the Crafter's retirement of 9 Dec 2026).
- **6** gated items are never craftable, even with every milestone done.
- **21** gated items leak: a recipe that was not banned still makes them with no milestone done
  (Oritech machines, Refined Storage disks and buses, iron ingot).
- The **5 backward links** of Green Thumb are layout mistakes, not recipe needs. The fix below
  removes all 5 and makes `green_thumb/tier_4` completable.

## Green Thumb: fix for the 5 backward links

The recipes say none of the 5 later-stage milestones is needed by the earlier one. The stage-6
milestones need `tier_4` instead: their seeds use essences that `tier_4` unlocks. The arrows were
drawn the wrong way.

| Link today | Proposal | Evidence |
|---|---|---|
| `tier_1` (stage 2) requires `infusion_crystal` (stage 3) | Move `infusion_crystal` to stage 2 and keep the link | The crystal is the gate of tier 1 in Mystical Agriculture (prudentium essence = inferium + crystal). The tool says the link can be dropped only because the `prudentium_essence` unlock captured the block uncraft recipe instead of the crystal recipe; fix that unlock too. `infusion_crystal` is completable at stage 2 (diamond, inferium, prosperity) |
| `tier_4` (5) requires `again_and_again` (6) | Reverse: `again_and_again` requires `tier_4` | Needs dark steel, lapis, ruby essences from `tier_4` seeds |
| `tier_4` (5) requires `powah` (6) | Reverse: `powah` requires `tier_4` | Needs electrum, osmium, sapphire essences from `tier_4` seeds |
| `tier_4` (5) requires `a_seed_refinded` (6) | Reverse, and add `where_theres_a_will_theres_a_way` | Needs glowstone and iron essences (`tier_3`, through `tier_4`) and obsidian essence |
| `tier_4` (5) requires `ender_io_2` (6) | Reverse, and add `ender_io` | Needs conductive, copper and redstone alloy essences from `ender_io` |
| (new) | `tier_4` requires `hostile_and_rabbit` | `tier_4` needs creeper essence |

The tool's own "Fix" column below agrees for the 4 `tier_4` links. Applied to a local copy of the
converted tree, these changes give 0 backward links and `tier_4`, `again_and_again`,
`powah` and `ender_io_2` move to "completable with their own prerequisites".

## Rules

| Rule | Choice |
|---|---|
| Recipe | Input slots (each a list of alternatives: items, fluids, chemicals) and outputs, read from the dump's codec JSON (same parser as the JEI site). Counts, energy and chances are ignored: one craft proves the path |
| Machine | A recipe type needs its machine item (table `MACHINES`). 2x2 crafting needs no table. 60 types are matched by name; the JSON report lists them as `guessed_machines`. An `arffornia:machine` recipe needs the controller its `machine` has in the [machine catalogue](machines.json) (spec 029, docs#155); a machine missing there is `unmapped_machines` (`machine_unmapped`) |
| Drive (spec 029) | A machine recipe with `drive` also needs the pseudo-item `drive:<type>`: `drive:firebox` once the firebox is makeable, `drive:fe` from a generator of a curated list plus the energy port, `drive:rotation` from a Create source plus the kinetic port, `drive:source` from a sourcelink plus a source jar. `drive:rotation@N` above 32 RPM also needs the cogwheel and the large cogwheel (`DRIVE_SOURCES` in `recipe_graph.py`) |
| Machine stage (spec 029) | A machine recipe's `stage` holds as in game: `arffornia:milestone/<key>` waits for that milestone, `arffornia:stage/<n>` for stage n to be open (the stage of the milestone checked, and every stage before it) |
| Base only (spec 029) | `check --base-only` drops every alternative recipe (`route.kind: alternative`). `progression_check.py` runs this second pass whenever the graph has an alternative: a milestone or module that passes only with them is `alt_only_route` |
| Slice proof (docs#183) | `make slice-proof`, in `make check`: generates the tree from the full-pack dump, builds the [pinned order](generator.md#a-pinned-order) of [`slice-2026-12.json`](slice-2026-12.json) and checks it on a [dump of the private demo pack](https://github.com/Arffornia/docs/tree/main/scripts/fixtures/demo-2026-12-22) (22 Dec 2026, 7,457 recipes). The full tree and the pinned order must each pass with and without alternatives, with every milestone and module `ok`, no unusable unlock, no never craftable item and no leak; a report that checked nothing fails. No alternative runs in the demo pack: each needs a mod outside it. An item no pinned milestone opens is free. The same run then compares the mods with each other ([balance](balance.md)) |
| Mod change (docs#28) | `make progression-check` in [Arffornia_Provisioning](https://github.com/Arffornia/Arffornia_Provisioning/blob/main/scripts/pack_references.py), a CI job on its pull requests: takes the two dumps committed here, compares the mod list of their day with the one of the pull request, reads the jars of the changed mods, and names every pinned goal, quest and contract whose item is gone or can no longer be made, and every kit and crate whose item is gone. When the check cannot tell (a new recipe it cannot read, an item Almost Unified may replace), it warns and passes. It asks whether an item can be made once every goal is done; the order of the goals stays the job of the slice proof. Not seen until the next dump: a recipe a mod changes under the same name, an item a mod builds in code, a KubeJS change, a change of the Arffornia mod, a jar inside a jar. The full pack has no published goals, so only its quests, contracts, kits and crates are checked. **After committing a new dump here, change `dump` and `dumped_at` in that script**, or its job stops |
| Dump with the recipe pack | A dump taken with the website recipe pack loaded ([Mods#231](https://github.com/Arffornia/Arffornia_Mods/issues/231)) is read without it, so the model is checked against the pack it will generate. A lock the pack wrote reads as its inner recipe (the body the website wrapped, from an earlier dump) without the pack's gate; the mod's own lock under it comes from `pack_original`, and so does the original when the inner recipe is of another type (a staged equivalent). Any other row the pack wrote gives way to `pack_original`, or is dropped when the pack added it. A recipe the pack banned (`banned.jsonl`) comes back from `pack_original`, the file as its mod ships it (before Almost Unified). `compact` lists both under `pack`. On 16 Dec 2026, a dump with a pack of 1,054 locks and 3 bans gave the same proposal as a dump without it |
| Ban | `recipes_to_ban` of every unlock are removed for good |
| Mod lock | A recipe the mod ships in its own `arffornia:staged` lock (`staged_gate` of the dump, the stage 1 keystones) that no unlock wraps or bans keeps that lock: it crafts once the gate's milestone is done. The JSON report lists them as `mod_locks`; one at another milestone than a `crafting` unlock of its item is `left_active`. Only a dump that says what the pack changed (`pack` in `summary.json`) gives these gates: in an older dump the website's locks cannot be told from the mod's. The generator ignores `staged_gate` on purpose: it proposes the gates, and the pack built from its draft writes its own lock or ban at those ids. A gate other than `arffornia:milestone/<key>` stops the check |
| Wrapped original | A recipe named in an unlock's `recipes` (gate mode `crafting`, the `arffornia:staged` lock) stays in the pack under its id and is active once that milestone is done. It needs only its own machine (crafting table, or none for a 2x2 grid), never a Crafter |
| Machine unlock | An unlock with a `recipe` (gate mode `machine`) runs in the machine the recipe names, once its milestone is done. A recipe that names no machine, `arffornia:crafter` or `arffornia:crafter_block` needs the Crafter Block, retired on 9 Dec 2026: it is still replayed with the Crafter so the other findings read as before, and reported as `crafter_retired` |
| World resource | Only what is listed: natural tags (logs, flowers, stones..., and the vanilla ores, raw materials, crops and seeds), a short vanilla and mod list (`WORLD_ITEMS`), and [`world-sources.json`](world-sources.json), where each entry names its proof in the mod's jar. An ore, raw material, crop or seed of a mod needs an entry there: the tag does not prove that anything places it, and an ore of another planet is not found on this one. Any other item without a recipe is out of reach, so a missing source shows as a false alarm. A graph file without the list is refused. A gated item is never a world resource, nor is a creative item, a spawn egg or an item the pack retired (`c:hidden_from_recipe_viewers`). Water and lava always are |
| Other sources | Growing a Mystical Agriculture seed gives its essence, and a filled bucket needs its fluid and a bucket. `EXTRA_SOURCES` holds the block drops and machines that are not recipe types, each with its evidence in the mod: AE2 meteorite clusters and condenser, a running reactor (cyanite, nuclear waste), coke ovens, the blocks of each Immersive Engineering multiblock, the rocket and suit that reach the Moon, the boss that drops the Wilden tribute |
| Recipe that never runs | A recipe with an ingredient nothing matches (an empty tag, an item not in the pack, in an assembly step too), or whose machine is not in the pack, is left out |
| Lost route | The mod's codec does not write a recipe's `route` in the dump. [`recipe-routes.json`](recipe-routes.json) holds a copy, so a shipped alternative is not read as a base recipe. Copy it again when the mod adds one |
| Hidden inputs | Read too: ritual pedestals and activation items, molds, soils, the steps and step machines of a Create sequenced assembly, the blaze cake of a superheated recipe, an energizing rod for the Powah orb, and the target sulfur of a Theurgy reformation. A recipe type without a registered name is read by its serializer |
| Fluids | Fluids and chemicals with the same id are one node. So a gas and its liquid are not told apart, and the Rotary Condensentrator is never asked for: a known gap. A dump holds item tags only, so [`fluid-tags.json`](fluid-tags.json) holds the members of each fluid tag, copied from the jars. A tag with no fluid of the pack there cannot be met (31 tags, listed in the JSON). Add the tag when a new mod brings one |
| Milestone | Completable when every item to deliver is reachable before it is done. A milestone with nothing to deliver is never completed |
| Unlock check | Separate from completability, as a warning: an unlock the player cannot make right after its milestone is a useless reward |
| Strict check | Only the milestone's own prerequisites are done |
| Relaxed check | Its prerequisites and every milestone of its stage and earlier stages are done, except its own descendants (optimistic: ignores the 80 % threshold and the Noyau module) |
| Noyau module | Each item of a stage's module must be makeable once every milestone of that stage and the earlier ones is done, and, from stage 2 on, not with the milestones of the earlier stages only: it needs a keystone of its own stage ([spec 026](../026-noyau-stage-1.md) rule N7). Stage 1 is only checked for being makeable: with no earlier stage, "too early" would mean "makeable from a fresh world", which rule N3 asks for. This exemption awaits an owner decision |
| Missing items | Greedy, depth-limited search for a small set of gated items that explains the failure. Not always minimal |
| Proposed links | Milestones of the relaxed set added one at a time until the strict check passes |

Known gaps: loot, mob drops, villager and Amadron trades and most multiblocks are
not recipes. Some "never craftable" items may come from such a source. Each new source is one line in `EXTRA_SOURCES` or
`world-sources.json`.

## Editor checks (spec 019)

`scripts/progression_check.py` runs the lint of spec 017 and this check, and writes one JSON
document for the badges of the editor ([spec 019](../019-progression-editor-and-stats.md),
"Inline checks from the graph tool"). `make progression-check DUMP=<dir>` writes it to
`/tmp/arffornia-checks.json`; `MODEL=<file>` checks a published snapshot instead of the 31 Jul
tree, e.g. `curl -o model.json https://staging.arffornia.com/api/progression/model`. Same input,
same bytes out.

```json
{
 "format": "arffornia.progression-check/1",
 "completability": "done",
 "summary": {"milestones": 194, "ok": 15, "warning": 170, "error": 9, "by_code": {"leak": 21}},
 "milestones": {
  "mekanism/mekanism_fundamentals": {
   "badge": "warning", "graph": "mekanism", "stage": 1,
   "findings": [{"severity": "warning", "code": "unlock_unusable", "item": "mekanism:pressurized_reaction_chamber",
                 "message": "...", "missing": [{"item": "mekanism:basic_chemical_tank", "reason": "gated",
                 "unlocked_by": ["mekanism/mekanism_basic_tank"]}],
                 "fixes": [{"action": "move_stage", "milestone": "mekanism/mekanism_fundamentals", "stage": 2}]}]
  }
 },
 "stages": {"8": {"badge": "error", "findings": [{"code": "threshold_unreachable", "...": "..."}]}},
 "pack": []
}
```

Every milestone has an entry. The badge is the worst severity of its findings; `info` never
changes it. A finding may carry `fixes`, actions the editor can offer or show as ghost links:
`add_requires`, `remove_requires`, `reverse_requires` (the other milestone requires this one),
`move_stage`, `ban_recipe`.

| Code | Severity | Meaning |
|---|---|---|
| `cycle`, `unknown_requirement`, `duplicate_key` | error | The requires graph is broken; completability is skipped |
| `requires_later_stage` | error | Backward link, with `needed_by_recipes` and the fix |
| `not_completable` | error | A required item cannot be made with the stages open at that point |
| `delivers_own_unlock` | error | Asks to deliver an item it unlocks itself |
| `never_craftable` | error | Unlocks an item no player can make, even with every milestone done |
| `unknown_item` | error | An unlock or delivery is not in the recipe dump |
| `unwrapped_original` | error | A wrapper in `recipes` names a recipe id that is not in the dump, a second milestone wraps an id already wrapped (the datapack holds one file per id), or a `crafting` unlock leaves a recipe that makes its item neither wrapped nor banned: that copy still crafts with no lock (the mod's rule: the staged recipe replaces every original under its id) |
| `crafter_retired` | error | An unlock's recipe needs the retired Crafter Block (no machine named, or `arffornia:crafter`); keep the originals and wrap them (`gate_mode: crafting`) |
| `threshold_unreachable` | error (stage) | Fewer completable milestones than the stage threshold |
| `module_too_early` | error (stage) | The Noyau module of stage N is makeable with the milestones of stages before N: it needs no keystone of its own stage (spec 026 rule N7) |
| `module_not_completable` | error (stage) | The Noyau module cannot be made with the milestones of its stage and the earlier ones done, with the items that block it |
| `missing_link` | warning | Completable only through a milestone it does not require |
| `unlock_unusable` | warning | An unlock cannot be made right after the milestone, at its stage; fix: move the milestone |
| `leak` | warning | A recipe that is not banned still makes the gated item |
| `unknown_ban` | warning, info | A banned recipe id is not in the dump. Info when another ban of the same unlock exists |
| `no_validation` | warning | Nothing to deliver: the milestone can never be completed, and counts against the threshold |
| `unused_equivalent` | warning (pack) | A staged equivalent of [staged-equivalents.json](staged-equivalents.json) that no unlock wraps: the check uses the original it replaced, as the game does |
| `cross_graph`, `placeholder_description` | info | |

Rerun on 23 Nov 2026 with the single-path rule (ADR 0017), same dump (Provisioning `main`, 324
mods plus storage, 35,619 recipes), on the live staging model (`/api/progression/model`, version 1)
and on the 31 Jul tree: both give the same result, because the live model only adds `obtain`
validations, which are retired and ignored.

| | Count |
|---|---|
| Milestones with items to deliver | 28 of 194 |
| Completable with their own prerequisites | 19 |
| Completable through a milestone that is not a prerequisite | 5 |
| Not completable at their stage | 4 |
| Nothing to deliver, never completed (`no_validation`) | 166 |
| Unlocks not usable right after their milestone (`unlock_unusable`) | 22 |
| Badges | 9 error, 170 warning, 15 ok |

Every stage is below its threshold until the 166 milestones get items to deliver. The fixes for Brian are in the
[fix batch of Nov 2026](fix-batch-2026-11.md). The summary
and results below are the 9 Nov run, when a milestone without deliveries counted as completed by
making its unlocks; they stay as the record of the unlock analysis. Since 28 Nov 2026 the check
starts every milestone from the closure with no milestone done instead of from scratch: the editor
checks of the 31 Jul tree take about 3 seconds instead of 18, with the same output, which fits the
"re-run on save" of spec 019.

## Decisions for Brian

1. Green Thumb: accept the 6 link changes above, and the `infusion_crystal` move to stage 2.
2. Missing links: add the proposed links, or accept that a milestone depends on a sibling the
   player may skip. The tool can apply them to a draft once you choose.
3. Leaks: ban the extra recipes listed below, or drop those items from the unlocks.
4. Self-deliveries: `ae2/aaas_automation_as_a_service` asks to deliver `ae2:interface` and
   `ae2:pattern_provider`, which it unlocks itself. Deliver something else or unlock them earlier.
5. World rule: confirm the list of world resources, or name the items you want gated.

## Results

Generated by `make progression-check`, which exits 1 while a milestone is not completable. The
full JSON (blockers per item) is written next to the Markdown in `/tmp`.

| | Count |
|---|---|
| Milestones checked | 194 |
| Completable with their own prerequisites | 111 |
| Completable, but through a milestone that is not a prerequisite | 65 |
| Not completable with the stages open at that point | 18 |
| Gated items (unlocks) | 701 |
| Gated items a player can make with no milestone done (leaks) | 21 |
| Gated items never craftable, even with every milestone done | 6 |

### Links to a later stage

| Milestone (stage) | Requires (stage) | Needed by the recipes | Fix |
|---|---|---|---|
| `green_thumb/tier_1` (2) | `green_thumb/infusion_crystal` (3) | no | drop the link |
| `green_thumb/tier_4` (5) | `green_thumb/again_and_again` (6) | no | reverse it: `green_thumb/again_and_again` requires `green_thumb/tier_4` |
| `green_thumb/tier_4` (5) | `green_thumb/a_seed_refinded` (6) | no | reverse it: `green_thumb/a_seed_refinded` requires `green_thumb/tier_4` |
| `green_thumb/tier_4` (5) | `green_thumb/ender_io_2` (6) | no | reverse it: `green_thumb/ender_io_2` requires `green_thumb/tier_4` |
| `green_thumb/tier_4` (5) | `green_thumb/powah` (6) | no | reverse it: `green_thumb/powah` requires `green_thumb/tier_4` |

### Not completable

| Stage | Milestone | Item | Missing |
|---|---|---|---|
| 1 | `ae2/ae2_my_first_homelab` | `ae2:energy_acceptor` | `ae2:energy_acceptor` (never craftable: its recipe loops back on itself or lacks a source) |
| 1 | `mekanism/mekanism_fundamentals` | `mekanism:pressurized_reaction_chamber` | `mekanism:basic_chemical_tank` (mekanism/mekanism_basic_tank) |
| 2 | `ae2/1k_storage` | `ae2:1k_crafting_storage` | `ae2:crafting_unit` (ae2/aaas_automation_as_a_service) |
| 2 | `mekanism/i_need_more_firepower_i` | `mekanism_lasers:basic_laser` | `mekanism:laser` (mekanism/mekanism_advanced_generator) |
| 2 | `mekanism/i_need_more_firepower_i` | `mekanism_lasers:basic_toggleable_laser` | `mekanism:laser` (mekanism/mekanism_advanced_generator) |
| 2 | `mekanism/i_need_more_firepower_i` | `mekanism_turrets:basic_laser_turret` | `mekanism:electric_bow` (mekanism/mekanism_advanced_tools) |
| 2 | `pneumatic_craft/compressor_i` | `pneumaticcraft:liquid_compressor` | `pneumaticcraft:small_tank` (pneumatic_craft/fluid_i) |
| 3 | `ae2/aaas_automation_as_a_service` | `ae2:interface` | `ae2:interface` (the milestone asks to deliver an item it unlocks itself) |
| 3 | `ae2/aaas_automation_as_a_service` | `ae2:pattern_provider` | `ae2:pattern_provider` (the milestone asks to deliver an item it unlocks itself) |
| 3 | `ae2/aaas_automation_as_a_service` | `appflux:flux_accessor` | `appflux:flux_accessor` (never craftable: its recipe loops back on itself or lacks a source) |
| 3 | `ae2/aaas_automation_as_a_service` | `extendedae:caner` | `extendedae:crystal_assembler` (ae2/crystal_technlogy_iii) |
| 3 | `ae2/crystal_technlogy_ii` | `advanced_ae:reaction_chamber` | `advanced_ae:reaction_chamber` (never craftable: its recipe loops back on itself or lacks a source) |
| 3 | `green_thumb/tier_2` | `mysticalagriculture:coral_seeds` | `mysticalagriculture:coral_seeds` (never craftable: its recipe loops back on itself or lacks a source) |
| 3 | `green_thumb/tier_2` | `mysticalagriculture:limestone_seeds` | `mysticalagriculture:limestone_seeds` (never craftable: its recipe loops back on itself or lacks a source) |
| 3 | `industrial_foregoing/generator_tier_ii_too_many_things_to_burn` | `industrialforegoing:mycelial_halitosis` | `industrialforegoing:fluid_laser_base` (industrial_foregoing/lazer_drill) |
| 3 | `industrial_foregoing/generator_tier_ii_too_many_things_to_burn` | `industrialforegoing:mycelial_meatallurgic` | `industrialforegoing:fluid_laser_base` (industrial_foregoing/lazer_drill) |
| 3 | `industrial_foregoing/generator_tier_ii_too_many_things_to_burn` | `industrialforegoing:mycelial_netherstar` | `industrialforegoing:fluid_laser_base` (industrial_foregoing/lazer_drill) |
| 3 | `mekanism/i_need_more_firepower_ii` | `mekanism_lasers:advanced_laser` | `mekanism:laser` (mekanism/mekanism_advanced_generator) |
| 3 | `mekanism/i_need_more_firepower_ii` | `mekanism_lasers:advanced_toggleable_laser` | `mekanism:laser` (mekanism/mekanism_advanced_generator) |
| 3 | `mekanism/mekanism_advanced_tools` | `mekanism:hdpe_elytra` | `oritech:atomic_forge_block` (oritech/forge_technology_ii)<br>`oritech:big_solar_panel_block` (oritech/generator_iii) |
| 3 | `mekanism/mekanism_advanced_tools` | `mekanism:meka_tool` | `mekanism:solar_neutron_activator` (mekanism/mekanism_advanced_generator) |
| 3 | `mekanism/mekanism_advanced_tools` | `mekanism:mekasuit_bodyarmor` | `mekanism:solar_neutron_activator` (mekanism/mekanism_advanced_generator) |
| 3 | `mekanism/mekanism_advanced_tools` | `mekanism:mekasuit_boots` | `mekanism:solar_neutron_activator` (mekanism/mekanism_advanced_generator) |
| 3 | `mekanism/mekanism_advanced_tools` | `mekanism:mekasuit_helmet` | `mekanism:solar_neutron_activator` (mekanism/mekanism_advanced_generator) |
| 3 | `mekanism/mekanism_advanced_tools` | `mekanism:mekasuit_pants` | `mekanism:solar_neutron_activator` (mekanism/mekanism_advanced_generator) |
| 3 | `refine_storage/stop_cutting_logs_to_make_a_crafting_table_every_100_blocks` | `refinedstorage:portable_grid` | `refinedstorage:controller` (ae2/advanced_automation_processing_ii) |
| 4 | `pneumatic_craft/heat_technology_i` | `pneumaticcraft:heat_pipe` | `pneumaticcraft:thermal_lagging` (pneumatic_craft/eco_heating_technology) |
| 4 | `pneumatic_craft/heat_technology_i` | `pneumaticcraft:thermostat_module` | `pneumaticcraft:thermal_lagging` (pneumatic_craft/eco_heating_technology) |
| 6 | `green_thumb/again_and_again` | `mysticalagriculture:dark_steel_essence` | `mysticalagriculture:dark_steel_seeds` (green_thumb/tier_4) |
| 6 | `green_thumb/again_and_again` | `mysticalagriculture:lapis_lazuli_essence` | `mysticalagriculture:lapis_lazuli_seeds` (green_thumb/tier_4) |
| 6 | `green_thumb/again_and_again` | `mysticalagriculture:ruby_essence` | `mysticalagriculture:ruby_seeds` (green_thumb/tier_4) |
| 6 | `green_thumb/powah` | `mysticalagriculture:electrum_essence` | `mysticalagriculture:electrum_seeds` (green_thumb/tier_4) |
| 6 | `green_thumb/powah` | `mysticalagriculture:osmium_essence` | `mysticalagriculture:osmium_seeds` (green_thumb/tier_4) |
| 6 | `green_thumb/powah` | `mysticalagriculture:sapphire_essence` | `mysticalagriculture:sapphire_seeds` (green_thumb/tier_4) |
| 6 | `green_thumb/tier_5` | `mysticalagriculture:cyanite_seeds` | `mysticalagriculture:cyanite_seeds` (never craftable: its recipe loops back on itself or lacks a source) |
| 6 | `green_thumb/tier_5` | `mysticalagriculture:enderman_essence` | `mysticalagriculture:enderman_seeds` (green_thumb/tiny_hostile_creature) |
| 8 | `ae2/quantum_computer` | `advanced_ae:quantum_core` | `advanced_ae:quantum_storage_256` (ae2/256m_quantum_storage)<br>`advanced_ae:quantum_accelerator` (ae2/quantum_computer_stage_1) |
| 8 | `ae2/quantum_crafting` | `advanced_ae:quantum_crafter` | `advanced_ae:quantum_accelerator` (ae2/quantum_computer_stage_1) |

### Missing links

| Stage | Milestone | Should also require |
|---|---|---|
| 2 | `integrated_dynamic/energy_production` | `integrated_dynamic/energy_storage_tier_i` |
| 2 | `integrated_dynamic/produce_without_jumping_anymore_d` | `integrated_dynamic/energy_storage_tier_i` |
| 2 | `mekanism/mekanism_basic_tools` | `mekanism/mekanism_basic_tank` |
| 3 | `ae2/4k_storage` | `ae2/aaas_automation_as_a_service`, `ae2/energy_storage_i` |
| 3 | `industrial_foregoing/mob_production` | `industrial_foregoing/plastic_production` |
| 3 | `integrated_dynamic/exporter_technology` | `integrated_dynamic/energy_storage_tier_i`, `integrated_dynamic/interface_technology` |
| 3 | `integrated_dynamic/importer_technology` | `integrated_dynamic/energy_storage_tier_i`, `integrated_dynamic/interface_technology` |
| 3 | `integrated_dynamic/interface_technology` | `integrated_dynamic/energy_storage_tier_i` |
| 3 | `pneumatic_craft/pcb_technology` | `pneumatic_craft/fluid_i` |
| 3 | `refine_storage/4k_storage` | `mekanism/mekanism_fundamentals` |
| 4 | `ae2/16k_storage` | `ae2/aaas_automation_as_a_service`, `ae2/crystal_technlogy_i`, `ae2/energy_storage_i` |
| 4 | `ae2/advanced_automation_processing_i` | `ae2/crystal_technlogy_iii` |
| 4 | `ae2/bus_technology_i` | `ae2/crystal_technlogy_iii` |
| 4 | `ae2/energy_storage_iii` | `ae2/crystal_technlogy_iii` |
| 4 | `green_thumb/tier_3` | `green_thumb/creature_seeds` |
| 4 | `industrial_foregoing/enchantment_production` | `industrial_foregoing/plastic_production` |
| 4 | `industrial_foregoing/lazer_drill` | `industrial_foregoing/plastic_production` |
| 4 | `industrial_foregoing/potion_production` | `industrial_foregoing/plastic_production` |
| 4 | `integrated_dynamic/bot_technology` | `integrated_dynamic/interface_technology` |
| 4 | `integrated_dynamic/filtering_interface` | `integrated_dynamic/energy_storage_tier_i` |
| 4 | `mekanism/i_need_more_firepower_iii` | `mekanism/mekanism_advanced_generator`, `mekanism/mekanism_advanced_tools` |
| 4 | `mekanism/mekanism_advanced_generator` | `mekanism/mekanism_basic_energy`, `mekanism/mekanism_basic_tank` |
| 4 | `mekanism/mekanism_elite_cable` | `mekanism/mekanism_advanced_cable` |
| 4 | `mekanism/mekanism_elite_factory` | `mekanism/mekanism_advanced_factory`, `mekanism/mekanism_basic_factory` |
| 4 | `pneumatic_craft/rafinery_technology` | `pneumatic_craft/fluid_i` |
| 4 | `refine_storage/16k_storage` | `mekanism/mekanism_fundamentals` |
| 5 | `ae2/64k_storage` | `ae2/aaas_automation_as_a_service`, `ae2/energy_storage_i` |
| 5 | `ae2/advanced_automation_processing_ii` | `ae2/crystal_technlogy_iii` |
| 5 | `green_thumb/tier_4` | `green_thumb/hostile_and_rabbit` |
| 5 | `mekanism/i_need_more_firepower_iv` | `mekanism/mekanism_advanced_generator`, `mekanism/mekanism_advanced_tools` |
| 5 | `mekanism/mekanism_do_the_mining_for_me` | `mekanism/mekanism_advanced_tools` |
| 5 | `mekanism/mekanism_ultimate_cable` | `mekanism/mekanism_advanced_cable` |
| 5 | `mekanism/mekanism_ultimate_factory` | `mekanism/mekanism_advanced_factory`, `mekanism/mekanism_basic_factory` |
| 5 | `oritech/drone_technology` | `oritech/forge_technology_ii` |
| 5 | `oritech/forge_technology_iii` | `oritech/storage_technology_i` |
| 5 | `oritech/machine_core_iv` | `oritech/forge_technology_ii` |
| 5 | `pneumatic_craft/assembly_line_technology` | `pneumatic_craft/pressure_chamber_technology` |
| 5 | `pneumatic_craft/compressor_iii` | none found (not enough) |
| 5 | `pneumatic_craft/drone_technology` | `pneumatic_craft/pressure_chamber_technology` |
| 5 | `pneumatic_craft/fluid_iii` | none found (not enough) |
| 5 | `pneumatic_craft/heat_technology_ii` | `pneumatic_craft/fluid_i` |
| 6 | `ae2/256k_storage` | `ae2/aaas_automation_as_a_service`, `ae2/energy_storage_i` |
| 6 | `green_thumb/a_seed_refinded` | `green_thumb/tier_3`, `green_thumb/where_theres_a_will_theres_a_way`, `mekanism/mekanism_fundamentals` |
| 6 | `green_thumb/ender_io_2` | `green_thumb/ender_io`, `green_thumb/tier_3` |
| 6 | `mekanism/mekanism_qio_storage` | `mekanism/mekanism_fundamentals` |
| 6 | `mekanism/more_ore` | none found (not enough) |
| 6 | `pneumatic_craft/armor_technology` | none found (not enough) |
| 6 | `pneumatic_craft/compressor_iv` | none found (not enough) |
| 6 | `pneumatic_craft/mob_spawner_technology` | `pneumatic_craft/pressure_chamber_technology` |
| 6 | `pneumatic_craft/programmable_drone_technology` | `pneumatic_craft/assembly_line_technology`, `pneumatic_craft/pressure_chamber_technology` |
| 6 | `refine_storage/strange_storage_technology` | `mekanism/mekanism_fundamentals` |
| 7 | `ae2/1m_storage` | `ae2/advanced_automation_processing_ii`, `ae2/crystal_technlogy_iii`, `ae2/energy_storage_ii` |
| 7 | `ae2/high_density_automation_i` | none found (not enough) |
| 7 | `ae2/high_density_automation_ii` | none found (not enough) |
| 7 | `green_thumb/harvest_diamond` | `green_thumb/where_theres_a_will_theres_a_way` |
| 7 | `mekanism/mekanism_fusion_reactor` | `mekanism/mekanism_advanced_generator` |
| 7 | `oritech/machine_core_vi` | `oritech/forge_technology_ii` |
| 8 | `ae2/4m_storage` | `ae2/advanced_automation_processing_ii`, `ae2/crystal_technlogy_iii`, `ae2/energy_storage_ii` |
| 8 | `ae2/quantum_armor` | `ae2/crystal_technlogy_i` |
| 8 | `mekanism/mekanism_antimatter_generator` | `mekanism/mekanism_advanced_generator` |
| 9 | `ae2/16m_storage` | `ae2/advanced_automation_processing_ii`, `ae2/crystal_technlogy_iii`, `ae2/energy_storage_ii` |
| 9 | `ae2/quantum_computer_stage_1` | none found (not enough) |
| 10 | `ae2/64m_storage` | `ae2/advanced_automation_processing_ii`, `ae2/crystal_technlogy_i`, `ae2/energy_storage_ii` |
| 11 | `ae2/256m_quantum_storage` | none found (not enough) |
| 11 | `ae2/256m_storage` | `ae2/advanced_automation_processing_ii`, `ae2/crystal_technlogy_i`, `ae2/energy_storage_ii` |

### Never craftable

| Item | Unlocked by |
|---|---|
| `appflux:flux_accessor` | `ae2/aaas_automation_as_a_service` |
| `mysticalagriculture:coral_seeds` | `green_thumb/tier_2` |
| `mysticalagriculture:limestone_seeds` | `green_thumb/tier_2` |
| `mysticalagriculture:cyanite_seeds` | `green_thumb/tier_5` |
| `ae2:energy_acceptor` | `ae2/ae2_my_first_homelab` |
| `advanced_ae:reaction_chamber` | `ae2/crystal_technlogy_ii` |

### Leaks

| Item | Recipe still active |
|---|---|
| `minecraft:iron_ingot` | `forbidden_arcanus:clibano_combustion/iron_ingot_from_clibano_combustion` |
| `oritech:fluid_pipe` | `oritech:crafting/unframe_fluid` |
| `oritech:pulverizer_block` | `oritech:crafting/pulverizer` |
| `oritech:assembler_block` | `oritech:crafting/assembler` |
| `oritech:centrifuge_block` | `oritech:crafting/centrifugealt` |
| `oritech:powered_furnace_block` | `oritech:crafting/electricfurnace` |
| `oritech:pump_block` | `oritech:compat/enderio/crafting/pump` |
| `oritech:machine_core_2` | `oritech:crafting/core2alt` |
| `oritech:machine_core_3` | `oritech:crafting/core3` |
| `refinedstorage:pattern_grid` | `refinedstorage:pattern_grid` |
| `refinedstorage:importer` | `refinedstorage:coloring/gray_importer` |
| `refinedstorage:exporter` | `ftb:cleaning/refinedstorage/exporters` |
| `refinedstorage:1k_storage_disk` | `refinedstorage:1k_storage_disk_from_storage_housing` |
| `refinedstorage:4k_storage_disk` | `refinedstorage:4k_storage_disk_from_storage_housing` |
| `refinedstorage:16k_storage_disk` | `refinedstorage:16k_storage_disk_upgrade` |
| `refinedstorage:64k_storage_disk` | `refinedstorage:64k_storage_disk_upgrade` |
| `refinedstorage:64b_fluid_storage_disk` | `refinedstorage:64b_fluid_storage_disk_from_storage_housing` |
| `refinedstorage:256b_fluid_storage_disk` | `refinedstorage:256b_fluid_storage_disk_upgrade` |
| `refinedstorage:1024b_fluid_storage_disk` | `refinedstorage:1024b_fluid_storage_disk_upgrade` |
| `refinedstorage:4096b_fluid_storage_disk` | `refinedstorage:4096b_fluid_storage_disk_upgrade` |
| `refinedstorage_mekanism_integration:64b_chemical_storage_disk` | `refinedstorage_mekanism_integration:64b_chemical_storage_disk_from_storage_housing` |

