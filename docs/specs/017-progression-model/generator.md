# Progression graph generator (deterministic part)

| | |
|---|---|
| **Status** | Phase 3 of initiative [#28](https://github.com/Arffornia/docs/issues/28), first version, for Brian's review |
| **Input** | The compact recipe graph of [`recipe_graph.py compact`](https://github.com/Arffornia/docs/blob/main/scripts/recipe_graph.py), built from the dump of [Mods#59](https://github.com/Arffornia/Arffornia_Mods/pull/59) |
| **Output** | A draft snapshot that follows [`progression-model.schema.json`](progression-model.schema.json), plus its editor checks |
| **Tool** | [`scripts/progression_gen.py`](https://github.com/Arffornia/docs/blob/main/scripts/progression_gen.py), `make progression-generate DUMP=<dir>` (under 10 seconds) |

The generator proposes, for every mod of the pack, a graph of milestones placed on stages. It
follows the game design rules of [spec 017](spec.md): a mod is never unlocked whole, its milestones
spread over the stages by power, only keystones are gated, and each milestone is completed by a
delivery to the Space Elevator ([ADR 0017](../../decisions/0017-milestones-complete-in-the-space-elevator.md)).
It does not touch the live tree: it writes a file. Brian decides what goes into a draft.

There is no AI in this part. Every step is a rule on the recipe graph, so the same dump and the same
parameters give the same bytes. The AI layer of #28 comes later, on top of this output.

## Algorithm

1. **Assembled items.** An item is a candidate when every recipe that makes it is an assembly
   (crafting table, 2x2 grid, smithing, Create mechanical crafting, IE blueprint). An item that any
   machine produces (ingot, plate, alloy, processor, essence) is never a candidate: gating the
   machine gates its products. World resources, grown essences, block drops, creative items, vanilla,
   the Arffornia hub and decorative or world-generation mods (Chipped, Rechiseled, Productive Trees,
   Biomes O' Plenty...) are never candidates.
2. **Keystones.** A candidate is a keystone when at least one of these holds:

   | Reason | Rule |
   |---|---|
   | `machine` | It is the machine of a recipe type (Mekanism enrichment chamber, AE2 inscriber) |
   | `builds:<mod>` | It is a single-item ingredient of a machine or block of **another** mod |
   | `shared:<n>` | It is a single-item ingredient of at least `shared_min` blocks of its own mod (casings, cores) |
   | `tier` | It is a step above the first of a tier ladder: advanced, elite, ultimate, 4k, 16k, tier 2, mk3... |

   At most `max_per_mod` keystones per mod are kept, machines first, then the ones that build the
   most blocks.
3. **Gating.** Every original recipe of a keystone is banned, and a Crafter recipe with the
   ingredients of its shallowest original recipe replaces it (`gate_mode: machine`, as in the hand
   tree). A keystone that the gating makes unreachable is dropped.
4. **Scores.** On the gated pack, with every recipe enabled, a shortest-route search gives each item
   its **depth** (recipe steps on its shallowest route) and the keystones that route goes through.
   For each keystone: `needs` (keystones on its route), `reach` (items whose route goes through it),
   `tier` (from its name) and
   `power = depth + weight_tier × tier + weight_reach × log2(1 + reach)`.
5. **Stages.** Keystones are ranked by power and cut into `stages` equal slices. Then a keystone is
   moved later until it is never before a keystone it needs, and never before a lower tier of its
   own family (`basic_energy_cube` ≤ `advanced_energy_cube` ≤ ...). This is the "a strong step never
   moves earlier" rule of #28.
6. **Milestones.** Keystones of one mod, one stage and one dependency layer form a milestone, at
   most `max_unlocks` per milestone. A milestone requires the milestones that unlock what its
   keystones need, in any graph, reduced to the direct links. Layers make the graph acyclic by
   construction.
7. **Deliveries.** A milestone asks for `deliver_count` of each of its `deliver_items` deepest
   plain-item ingredients, among those its own prerequisites let the player make. `effort` is the
   deepest unlock, `power` holds the score, depth, reach, tier and the reasons of each keystone.
8. **Checks.** The proposal goes through [`progression_check.py`](completability.md#editor-checks-spec-019):
   the lint of spec 017 (cycles, backward links, unknown links) and the completability check
   (every milestone deliverable with the stages open at that point, unlocks usable right after,
   leaks, never craftable items, stage thresholds). The tool exits 1 on any error, leak, missing
   link, unusable unlock, milestone without delivery or stage below its threshold.

## Parameters

| Flag | Default | Meaning |
|---|---|---|
| `--stages` | 11 | Number of stages, as in the hand tree |
| `--max-unlocks` | 4 | Keystones per milestone (the hand tree averages 3.6) |
| `--shared-min` | 3 | Own-mod blocks a part must build to count as `shared` |
| `--max-per-mod` | 40 | Keystones kept per mod |
| `--deliver-items`, `--deliver-count` | 3, 8 | Items to deliver per milestone, and how many of each |
| `--weight-tier`, `--weight-reach` | 3.0, 0.5 | Weights of the power score |
| `--exclude` | none | Namespaces that get no graph, comma-separated |
| `--compare` | none | A snapshot to compare with, e.g. the converted hand tree |

## Sample run (28 Nov 2026)

Dump of 22 Nov 2026 (Provisioning `main`, 35,619 recipes, 29,495 items, 179 namespaces), default
parameters, `make progression-generate DUMP=<dir>`, 8 seconds.

| | Count |
|---|---|
| Mods with a graph | 64 (all 11 mods of the hand tree's 12 graphs among them) |
| Keystones gated | 648: 98 machines, 71 cross-mod parts, 167 shared parts, 343 tier steps (a keystone can have several reasons) |
| Milestones proposed | 347: 190 with one unlock, 70 with two, 30 with three, 57 with four |
| Links | 287, of which 52 cross-graph (on 43 milestones) |
| Milestones per stage, 1 to 11 | 30, 26, 30, 28, 28, 36, 42, 35, 41, 30, 21 |
| Badges | 347 ok, 0 warning, 0 error |
| Not completable, missing links, unusable unlocks, leaks, never craftable, cycles, backward links | 0 each |
| Stages below their 80 % threshold | 0 |
| Hand tree unlocks of the same mods that are keystones here | 174 of 675 (26 %) |

Largest graphs: AE2 20 milestones, Mekanism 18, Railcraft 16, Extreme Reactors 15, Immersive
Engineering 15, PneumaticCraft 13, Powah 13. What the ladders look like:

| Graph | Stage: milestone (unlocks) |
|---|---|
| Mekanism | 6 metallurgic infuser, steel casing · 7 enrichment chamber, purification chamber (×3), chemical injection chamber (×4) · 8 chemical crystallizer, dissolution chamber, washer (×5), pressurized reaction chamber · 6 to 10 energy cubes, basic to ultimate |
| AE2 | 1 energy acceptor · 4 charger · 5 inscriber · 6 crafting unit, dense energy cell · 7 formation and annihilation cores, pattern provider · 9 4k and 16k cells · 10 64k and 256k cells |

Why the recall against the hand tree is low: the hand tree also gates items that machines produce
(100 Mystical Agriculture seeds made on the infusion altar), single parts that build nothing (AE2
buses, armor pieces) and base tiers. The rules above leave them free on purpose; the cell ladder,
the Mekanism machines and the energy tiers match.

## Limits

- **Completable means consistent with the check's model of the pack.** Loot, mob drops, trades,
  rituals and multiblock formation are not recipes ([completability rules](completability.md#rules)).
- **Power is a proxy.** Depth, reach and tier words stand for the FE/t, ore multiplier, throughput
  and mobility of #28: the dump has no such numbers. Mods with no tier words in their names get no
  ladder.
- **Global quantiles start big mods late.** Small mods fill the first stages, so the Mekanism
  infuser lands on stage 6 and the AE2 inscriber on stage 5. Raise `--weight-reach` or lower
  `--stages` to pull them earlier; a per-mod entry stage is a question below.
- **Shallowest route only.** Links follow one route per item. A route through another mod's machine
  adds a cross-graph link (Mekanism teleportation core requires the Oritech centrifuge) that another
  route would avoid. The check stays clean; Brian may drop such a link and rerun.
- **Crafter recipes are shapeless counts** of the original ingredients (the compact graph keeps no
  pattern), and a tag ingredient is kept only when a pack tag has exactly its members; otherwise the
  shallowest member is used (e.g. `oritech:steel_ingot` for steel).
- **No Noyau modules, no descriptions, no layout.** Stages are named `Stage N` with empty modules;
  the module rule 8 check of spec 017 is not run. Titles come from item ids.
- **Deliveries are ingredients**, 8 of each, with no effort balancing (the "waves" rule of #28).

## How Brian reviews a proposal

1. Run `make progression-generate DUMP=<dir>` and read `/tmp/arffornia-proposal.md`: verdict,
   counts per stage and per reason, comparison with the hand tree.
2. Open `/tmp/arffornia-proposal.json` in the website editor with **Import**, on a local or preview
   website only. Import writes the current draft, and until the mod and the launcher leave the old
   routes those tables are live for them (`DraftWriter`), so never import it on staging or prod
   before deciding. The editor shows the badges of `/tmp/arffornia-proposal-checks.json`.
3. Per graph, check the stages of the machines and ladders, the cross-graph links and the items to
   deliver. A wrong keystone: add its namespace to `--exclude`, or note it for the exclusion list.
4. Rerun with other parameters until the shape is right; every run is checked again.
5. Keep what you like by copying graphs into your own draft: the hand tree is not replaced. The AI
   layer of #28 will do this merge, keeping your graphs and extending them with the generated ones.

## Questions for Brian

1. Keystones: are machines, cross-mod parts, shared casings and tier steps the right four reasons,
   or should single parts like AE2 buses and armor also be gated?
2. Stages: one global power ranking, or a per-mod entry stage (spec 003 entry tiers) that the
   ranking cannot move earlier?
3. Deliveries: 8 of the deepest ingredients, or a count that grows with the stage?
4. Merge: should the generator keep the 12 hand-made graphs and only fill the other mods?
5. Branch: tag graphs `tech` or `magic` from a list (Ars Nouveau, Occultism, Theurgy as magic)?
