---
type: explanation
status: draft
audience: [admin, contributor]
owner: docs-agent
reviewed: 2026-12-24
---

# The demo journey: one game out of Create, AE2 and Ars Nouveau

| | |
|---|---|
| **Status** | Proposed. Every choice here: agent, under the owner's delegation of 2026-12-21, reversible, except [Open for the owner](#open-for-the-owner) |
| **Role** | The common order, the bridges and the one task list of the private demo. When a path page disagrees with this one, this one is right |
| **Path pages** | [Create](create.md) · [AE2](ae2.md) · [Ars Nouveau](ars-nouveau.md) |
| **Rests on** | [017](../../specs/017-progression-model/spec.md) progression, [025](../../specs/025-space-elevator-and-builder.md) Elevator, [027](../../specs/027-player-paths-kits-cosmetic-economy.md) paths, [028](../../specs/028-first-arffornia-materials.md) Assembler, [029](../../specs/029-cross-mod-alternatives.md) bridges, 033 server life ([docs#204](https://github.com/Arffornia/docs/pull/204)), [playable slice plan](../../exec-plans/active/playable-slice.md) |
| **Proof** | Paper only: recipes were checked by script, nothing was played. Every duration is an estimate for a first-time player |

!!! note "What the private beta has today (2026-12-28)"
    It runs on staging with the small pack and 43 goals. The world has **no Station and no spawn building**: players
    start next to the tutorial gate and two crates, and a village comes later ([decision log](../../decisions/log.md),
    2026-12-28). Every mention of the Station or the plaza below is a plan, not something in game.

## Summary

A team builds one factory with one customer, the Space Elevator. The three mods are three jobs in it:

| Mod | Its job | What it needs from the others | What it gives them |
|---|---|---|---|
| **Create** | Moves and shapes matter in bulk | Gems for cheaper frames, silicon for cheaper cores | Rotation, crushed osmium, plates, the harvester |
| **AE2** | Knows what is missing and asks for it | Fluix from a Create mixer, machines to command | Energy cells, silicon, the order that wakes a workshop |
| **Ars Nouveau** | Grows and imbues | Wheat from a harvester, a belt out of the chamber | Gems, magebloom fiber, a harvest without a shaft, flight for all |
| **Arffornia** | Turns the three into parts, and parts into launches | All of them | The reason to build any of it |

**Checker, on the recipes of the real demo pack: 43 of 43 milestones and 3 of 3 modules**, with and without bridges. With the recipe scripts of the full pack only 29 of 43 passed; the demo pack of Provisioning#83 does not
have them. See [Checker result](#checker-result).

## The first five evenings

An evening is 2 h 30. Example days: Tuesday, Thursday, Saturday, Monday, Wednesday.

### A team of four

One player per path. AE2 has no path of its own: it starts with a crater, a Nether trip and a crystal hunt, so the
Frontier player opens it.

| | Workshop | Arcane | Grower | Frontier |
|---|---|---|---|---|
| Leads | Create | Ars Nouveau | Farmer's Delight, Mystical Agriculture, bees. *Flower Power* at stage 3, the flowers of the flight at stage 4 | Meteorite, Nether, AE2, *Ore, Tripled* |
| Needed by all for | Shafts, plates, crushed osmium | Gems | Growth Matrices, wax, paper, kitchen crops | Certus, quartz, the first network |

| Evening | What they do | What they are proud of | What they see of others | The hook |
|---|---|---|---|---|
| **1. Arrival** | The tour (4 min) and *First steps* (up to 50 min, shared). Each player picks a path, gets its kit and does two small quests: level 2 and a title the same evening. They build the Elevator foundation, deliver *First power* and start the tar line | The first launch from their own pad | Titles beside names. Another team's launch in the sky, if one opens a stage | The tar line is running and *Water power* is 16 planks away |
| **2. The river works** | *Water power*, *First automation*. The reward is a meteorite compass. Then four jobs at once: Workshop makes plates and *First electricity*, Grower farms for *Green thumb*, Frontier leaves for the crater and a dozen Nether quartz, Arcane casts a first spell | A press that runs with nobody near it | The board at the Station: the weekly contract, and how many crates are in | The compass points somewhere, and the four presses are down there |
| **3. One block for ten chests** | *Ore doubling*, *First storage network*. All four craft 16 Seed Cores and feed the Noyau port. **Stage 2 opens** | The chest wall fits in one block. Then their own launch | Everybody online sees that launch. "gg" in chat | Five new graphs light up, so nobody waits for a turn |
| **4. Four workshops** | In parallel: crushers, dry chamber, kitchen and jar, a terminal, the cutting board. Five milestones is the bar, and each player brings at least one. The Assembler starts the parts of the 24 Relay Cores | Osmium ore falls through the crushers by the stack: 24 lumps for the module in a minute. The gem that took 50 s takes 5 | One crate each for the contract, on the way to the Station. The evening capsule lifts it | The module says 8 of 24. A second Assembler on the river would halve the rest |
| **5. Brass** | Fan, tubes, pipes, buses that press plates alone. The last Relay Cores go in. **Stage 3 opens.** The team lights the burner it was given and pours its first brass | The first brass ingot, from a fire that came as a gift | The contract is reached, a lamp lights on the plaza, everyone who brought a crate is paid | The burner also fits under a boiler. Next evening, every shaft in the base speeds up at once |

**One rule for the team, written in the guide:** the last core of a module goes in on an evening everybody agreed on. A fast
player can fill the module alone; they cannot take the launch from the others.

**After evening 5, estimate:** stage 4 opens around evening 9. Finals, each a public moment: the train at the Elevator,
the crystal heist, the flight above the works, the hands-off launch.

### A solo player

| Evening | What they do | What they are proud of | The hook |
|---|---|---|---|
| **1** | Tour, path, kit, two quests, the foundation, *First power* | A launch of their own | Tar is cooking |
| **2** | *Water power*, *First automation* | The river works for them | The compass |
| **3** | *First electricity*, *Ore doubling*, the crater, a small farm | Ore counts double | Four presses in the bag |
| **4** | *First storage network*, *Green thumb*, 16 Seed Cores. **Stage 2 opens** | The server sees "a solo player launches" | Which graph first? They all fit |
| **5** | Their favourite graph: crushers, chamber or terminal. One contract crate | The first workshop that is really theirs | Next in line, and it is short |

Stage 3 opens around evening 8. The goal of the slice plan, stage 2 within three sessions, is **missed by about
one evening** in this estimate. The Seed Core module went from 32 to 16 on 2026-12-24 for this reason. The playtest decides
whether that is enough.

A solo player meets every mod a little, because the modules mix them. They never have to finish a graph they dislike.

### How each system enters

| System | First seen | Rule |
|---|---|---|
| Tour | Minute 1 | Skippable. A veteran goes straight to the Elevator and loses nothing needed |
| Path and kit | End of the tour, or later with one key | A kit never holds a locked item. Two quests and the tour give level 2 |
| Stage opening | Evening 3 for a team, 4 solo | The launch is seen by everyone online, and can be replayed by those who were not |
| Weekly contract | Evening 2 | One crate, about 8 min, gives the reward. It never touches a milestone |
| Recap | Any return after 12 h | Five lines, the last one is the next thing to do |

### Coming back after a week

The world waited: no streak decides anything here, no milestone expired, the module kept its cores. What hurts is a base
that others changed and a list that others emptied. Four rules:

| Rule | How |
|---|---|
| **Something is still theirs** | The graph marks a few milestones "good for a return", and the guide asks the team to leave them: *Tube Amp*, *Point and Cast*, *On Canvas*, *Craft From the Couch* at stage 2; *Pour It On*, *Light the Brazier*, *Flower Power* at stage 3 |
| **The next step is for them** | The last recap line can be done alone in 30 minutes, on their path. If there is none, it is the contract crate |
| **They were part of it** | The recap ties the launch they missed to the last milestone they took part in |
| **The factory reads from its door** | A wall of jars, a gauge board, a monitor. Playtest 2 checks it: a player away for three days says in two minutes what runs and what is missing |

## The common order

Items without a prefix are `arffornia:`. Times are for a team of four and a solo player, from the path pages. A dash means
no page estimated it.

### Stage 1: 7 milestones

6 of 7 milestones and 16 Seed Cores open stage 2.

| Milestone | Requires | Delivery | Opens | Team / solo |
|---|---|---|---|---|
| **First power** `tutorial/first_power` | nothing | 4 `drive_core`, 32 `create:andesite_alloy` | `create:hand_crank` | - |
| **Water power** `tutorial/water_power` | `tutorial/first_power` | 16 `tarred_plank`, 4 `create:shaft` | `create:water_wheel`, `create:windmill_bearing` | - |
| **First automation** `tutorial/first_automation` | `tutorial/water_power` | 8 `drive_core`, 8 `osmium_lattice`, 1 `create:shaft` | `create:mechanical_press`, `create:mechanical_mixer` | 45 min for the three / 2 h for the three |
| **First electricity** `tutorial/first_electricity` | `tutorial/first_automation` | 12 `osmium_lattice`, 12 `charged_lens`, 32 `create:iron_sheet` | `mekanismgenerators:heat_generator` | - |
| **Green thumb** `tutorial/first_farm` | `tutorial/first_automation` | 16 `charged_lens`, 16 `drive_core`, 32 `mysticalagriculture:inferium_essence` | `mysticalagriculture:infusion_altar` | - |
| **Ore doubling** `tutorial/ore_doubling` | `tutorial/first_electricity` | 16 `drive_core`, 16 `osmium_lattice`, 64 `mekanism:ingot_osmium` | `mekanism:metallurgic_infuser`, `mekanism:steel_casing`, `mekanism:enrichment_chamber` | - |
| **First storage network** `tutorial/first_storage` | `tutorial/ore_doubling` | 16 `osmium_lattice`, 16 `charged_lens`, 64 `mekanism:dust_osmium` | `ae2:charger`, `ae2:inscriber`, `ae2:annihilation_core`, `ae2:cell_component_1k`, `ae2:fluix_glass_cable`, `ae2:formation_core`, `ae2:drive`, `ae2:item_storage_cell_1k`, `ae2:terminal` | 40 min / 1 h 30 |

### Stage 2: 12 milestones

5 of 12 and 24 Relay Cores open stage 3.

| Milestone | Requires | Delivery | Opens | Team / solo |
|---|---|---|---|---|
| **Crush It, Polish It** `create/crushing_wheel` | `tutorial/first_automation` | 1 `energy_lattice`, 1 `machine_core_pack`, 128 `create:andesite_alloy` | `create:crushing_wheel`, `create:sand_paper`, `create:item_drain`, `create:millstone` | 45 min / 2 h |
| **Big Fan of This** `create/encased_fan` | `create/crushing_wheel` | 1 `machine_core_pack`, 64 `create:crushed_raw_iron` | `create:encased_fan`, `mekanismgenerators:wind_generator` | 45 min / 2 h |
| **Tube Amp** `create/electron_tube` | `create/crushing_wheel` | 4 `polymer_plate`, 1 `energy_lattice`, 12 `create:polished_rose_quartz` | `create:electron_tube`, `create:mechanical_saw`, `create:transmitter`, `create:chute`, `mekanism:advanced_combining_factory`, `mekanism:advanced_compressing_factory`, `mekanism:advanced_crushing_factory`, `mekanism:advanced_enriching_factory`, `mekanism:advanced_infusing_factory`, `mekanism:advanced_sawing_factory`, `mekanism:advanced_smelting_factory`, `mekanism:advanced_tier_installer`, `mekanism:advanced_bin` | 30 min / 1 h |
| **Copper Veins** `create/fluid_pipe` | `create/crushing_wheel` | 4 `polymer_plate`, 1 `energy_lattice`, 16 `create:copper_casing` | `create:fluid_pipe` | 30 min / 1 h 30 |
| **Craft From the Couch** `ae2/crafting_terminal` | `tutorial/first_storage` | 7 `polymer_plate`, 2 `growth_matrix`, 32 `ae2:fluix_crystal` | `ae2:crafting_terminal` | 20 min / 45 min |
| **The Network Has Hands** `ae2/interface` | `tutorial/first_storage` | 2 `energy_lattice`, 2 `machine_core_pack`, 16 `ae2:logic_processor` | `ae2:interface`, `ae2:storage_monitor`, `ae2:fluix_smart_cable` | 30 min / 1 h |
| **You're a Wizard Now** `ars_nouveau/imbuement_chamber` | `tutorial/first_automation` | 7 `polymer_plate`, 1 `energy_lattice`, 8 `ars_nouveau:source_berry_roll` | `ars_nouveau:imbuement_chamber` | 25 min / 45 min |
| **Bottled Lightning** `ars_nouveau/source_jar` | `ars_nouveau/imbuement_chamber` | 1 `machine_core_pack`, 2 `growth_matrix`, 8 `ars_nouveau:source_gem` | `ars_nouveau:source_jar` | 40 min / 1 h 15 |
| **Point and Cast** `ars_nouveau/basic_spell_turret` | `ars_nouveau/source_jar` | 7 `polymer_plate`, 1 `energy_lattice`, 8 `ars_nouveau:source_gem_block` | `ars_nouveau:basic_spell_turret`, `ars_nouveau:spell_prism` | 35 min / 1 h |
| **Let Him Cook** `farmersdelight/cutting_board` | nothing | 2 `growth_matrix`, 7 `polymer_plate`, 20 `farmersdelight:milk_bottle` | `farmersdelight:cutting_board`, `farmersdelight:cooking_pot`, `farmersdelight:pie_crust`, `mekanismgenerators:bio_generator` | - |
| **On Canvas** `farmersdelight/canvas` | `farmersdelight/cutting_board`, `tutorial/first_automation` | 2 `growth_matrix`, 7 `polymer_plate`, 20 `farmersdelight:straw` | `farmersdelight:canvas`, `farmersdelight:safety_net` | - |
| **Wake Up, Neo** `mysticalagriculture/awakening_altar` | `tutorial/first_automation` | 7 `polymer_plate`, 1 `energy_lattice`, 5 `mysticalagriculture:upgrade_base` | `mysticalagriculture:awakening_altar`, `mysticalagriculture:imperium_essence`, `mysticalagriculture:supremium_essence`, `mysticalagriculture:harvester`, `mysticalagriculture:inferium_growth_accelerator`, `mysticalagriculture:prudentium_growth_accelerator`, `mysticalagriculture:tertium_growth_accelerator`, `mysticalagriculture:imperium_growth_accelerator`, `mysticalagriculture:supremium_growth_accelerator` | - |

### Stage 3: 13 milestones

5 of 13 and 32 Matrix Cores open stage 4.

| Milestone | Requires | Delivery | Opens | Team / solo |
|---|---|---|---|---|
| **Pour It On** `create/spout` | `create/fluid_pipe` | 2 `pressure_frame`, 32 `create:blaze_cake_base` | `create:spout` | 45 min / 2 h |
| **Give Me a Hand** `create/deployer` | `create/electron_tube`, `create/fluid_pipe` | 2 `machine_core_pack`, 32 `create:brass_casing` | `create:deployer`, `create:mechanical_crafter` | 45 min / 2 h |
| **Full Steam Ahead** `create/steam_engine` | `create/fluid_pipe` | 6 `pressure_frame`, 16 `create:fluid_tank` | `create:steam_engine` | 1 h / 2 h |
| **Clockwork Arms** `create/mechanical_arm` | `create/deployer` | 4 `machine_core_pack`, 4 `pressure_frame`, 16 `create:precision_mechanism` | `create:mechanical_arm`, `create:rotation_speed_controller` | 1 h 15 / 3 h |
| **All Aboard** `create/track_station` | `create/mechanical_arm`, `create/spout` | 12 `pressure_frame`, 128 `create:track` | `create:track_station`, `create:track_signal` | - |
| **Thirty-Two Lanes** `ae2/energy_acceptor` | `ae2/interface` | 8 `pressure_frame`, 8 `logic_module`, 8 `ae2:engineering_processor` | `ae2:controller` | 30 min / 1 h |
| **Ask, and It Is Made** `ae2/vibration_chamber` | `ae2/energy_acceptor`, `ae2/crafting_terminal` | 4 `power_pack`, 16 `logic_module`, 16 `ae2:calculation_processor` | `ae2:pattern_provider`, `ae2:crafting_unit`, `ae2:1k_crafting_storage`, `ae2:vibration_chamber` | 40 min / 1 h 30 |
| **Tar on Tap** `ae2/fluid_storage_cell_1k` | `ae2/vibration_chamber` | 64 `polymer_plate`, 16 `pressure_frame`, 16 `ae2:logic_processor` | `ae2:fluid_storage_cell_1k`, `ae2:portable_fluid_cell_1k`, `ae2:portable_item_cell_1k` | 1 h / 2 h 15 |
| **Set in Sourcestone** `ars_nouveau/sourcestone` | `ars_nouveau/basic_spell_turret`, `tutorial/first_farm`, `tutorial/first_storage` | 2 `power_pack`, 9 `mob_matrix`, 70 `ars_nouveau:source_gem` | `ars_nouveau:sourcestone` | 1 h / 2 h |
| **Bibbidi-Bobbidi-Craft** `ars_nouveau/enchanting_apparatus` | `ars_nouveau/sourcestone` | 6 `pressure_frame`, 3 `logic_module`, 8 `ars_nouveau:earth_essence` | `ars_nouveau:enchanting_apparatus`, `ars_nouveau:relay` | 45 min / 1 h 30 |
| **Flower Power** `ars_nouveau/magebloom_block` | `ars_nouveau/enchanting_apparatus` | 2 `power_pack`, 4 `growth_matrix`, 32 `ars_nouveau:magebloom` | `ars_nouveau:magebloom_fiber`, `ars_nouveau:apprentice_spell_book` | 1 h / 2 h |
| **Light the Brazier** `ars_nouveau/ritual_brazier` | `ars_nouveau/enchanting_apparatus` | 2 `power_pack`, 4 `machine_core_pack`, 2 `ars_nouveau:starbuncle_charm` | `ars_nouveau:ritual_brazier` | 45 min / 1 h 30 |
| **Ore, Tripled** `mekanism/purification_chamber` | `tutorial/ore_doubling` | 4 `pressure_frame`, 4 `mob_matrix`, 8 `mekanism:advanced_control_circuit` | `mekanism:purification_chamber`, `mekanism:advanced_injecting_factory`, `mekanism:advanced_purifying_factory`, `mekanism:elite_combining_factory`, `mekanism:elite_compressing_factory`, `mekanism:elite_crushing_factory`, `mekanism:elite_enriching_factory`, `mekanism:elite_infusing_factory`, `mekanism:elite_injecting_factory`, `mekanism:elite_purifying_factory`, `mekanism:elite_sawing_factory`, `mekanism:elite_smelting_factory`, `mekanism:elite_tier_installer`, `mekanism:elite_bin` | - |

### Stage 4: 11 milestones

The last stage, everything is optional.

| Milestone | Requires | Delivery | Opens | Team / solo |
|---|---|---|---|---|
| **Return to Sender** `create/display_board` | `create/deployer`, `create/fluid_pipe` | 24 `polymer_plate`, 128 `create:cardboard` | `create:display_board`, `create:stock_link` | 1 h 15 / 3 h |
| **The Factory Restocks Itself** `create/factory_gauge` | `create/display_board`, `create/mechanical_arm` | 12 `machine_core_pack`, 12 `energy_lattice`, 32 `create:precision_mechanism` | `create:factory_gauge` | 1 h 15 / 3 h |
| **The Great Regulator** `create/flywheel` | `create/factory_gauge`, `create/track_station`, `create/steam_engine` | 48 `pressure_frame`, 32 `machine_core_pack`, 32 `create:precision_mechanism` | `create:flywheel` | 2 h 04 for three beginners |
| **Point to Point** `ae2/me_p2p_tunnel` | `ae2/energy_acceptor` | 16 `control_frame`, 16 `ae2:fluix_smart_dense_cable` | `ae2:me_p2p_tunnel` | 30 min / 1 h |
| **4k Components** `ae2/cell_component_4k` | `ae2/vibration_chamber` | 16 `control_frame`, 16 `ae2:cell_component_1k` | `ae2:cell_component_4k`, `ae2:4k_crafting_storage` | 30 min / 1 h 15 |
| **Brains and Batteries** `ae2/dense_energy_cell` | `ae2/vibration_chamber` | 8 `living_core`, 16 `ae2:energy_cell` | `ae2:dense_energy_cell`, `ae2:crafting_accelerator` | 30 min / 1 h 15 |
| **The Crystal Heist** `ae2/spatial_io_port` | `ae2/vibration_chamber` | 16 `living_core`, 16 `ae2:fluix_pearl` | `ae2:spatial_io_port` | 1 h / 2 h |
| **Honey, I Shrunk the Items** `ae2/condenser` | `ae2/cell_component_4k`, `ae2/me_p2p_tunnel`, `mekanism/purification_chamber` | 8 `matrix_core`, 8 `ae2:cell_component_4k` | `ae2:condenser`, `ae2:quantum_ring` | 1 h 15 / 3 h |
| **Tribute** `ars_nouveau/archmage_spell_book` | `ars_nouveau/magebloom_block`, `ars_nouveau/ritual_brazier` | 4 `control_frame`, 4 `living_core`, 1 `ars_nouveau:wilden_tribute` | `ars_nouveau:archmage_spell_book` | 1 h 30 / 3 h |
| **The Works Take Off** `ars_nouveau/ritual_flight` | `ars_nouveau/archmage_spell_book` | 8 `living_core`, 16 `ars_nouveau:source_gem_block`, 32 `ars_nouveau:magebloom`, 16 `ars_nouveau:manipulation_essence` | `ars_nouveau:ritual_flight` | 1 h 21 for three beginners |
| **Ready for Take-off** `mekanism/jetpack` | `mekanism/purification_chamber`, `tutorial/first_storage` | 4 `control_frame`, 4 `living_core`, 4 `mekanism:basic_chemical_tank` | `mekanism:jetpack`, `mekanism:digital_miner`, `mekanism:teleporter`, `mekanism:portable_teleporter`, `mekanism:ultimate_combining_factory`, `mekanism:ultimate_compressing_factory`, `mekanism:ultimate_crushing_factory`, `mekanism:ultimate_enriching_factory`, `mekanism:ultimate_infusing_factory`, `mekanism:ultimate_injecting_factory`, `mekanism:ultimate_purifying_factory`, `mekanism:ultimate_sawing_factory`, `mekanism:ultimate_smelting_factory`, `mekanism:ultimate_tier_installer`, `mekanism:ultimate_bin` | - |

**Modules.** Stage 1: 16 `seed_core`. Stage 2: 24 `relay_core`. Stage 3: 32 `matrix_core`. Stage 4 is the last one and has
no module.

A delivery is one or two Arffornia parts and one thing of its own mod, the owner's rule of 2026-11-28. The one exception is in
[Open for the owner](#open-for-the-owner).

### Early endgame items

**Accepted by the owner on 2026-12-23.** In the tree the generator gives today, no milestone locks these three items, so
a player can make them at stage 1. This order gives each its place:

| Item | Milestone | Opens at | Why there |
|---|---|---|---|
| `ae2:controller` | *Thirty-Two Lanes*, `ae2/energy_acceptor` | Stage 3 | The first network lives on 8 channels. The controller comes when the workshops need more |
| `create:steam_engine` | *Full Steam Ahead*, `create/steam_engine` | Stage 3 | It takes the place of the water wheels, after the pipes that feed a boiler |
| `ars_nouveau:archmage_spell_book` | *Tribute*, `ars_nouveau/archmage_spell_book` | Stage 4 | It is the last spell book, and it asks for the Chimera |

AE2 will also refuse to encode a pattern for a locked item (owner, 2026-12-23). Until that is built, one pattern can still make a
locked item once autocrafting is open.

### Conflicts between the pages, settled

| Conflict | Settled |
|---|---|
| Stage 3 had 9 milestones on one page, 6 on another, 12 on the third | **13**: 5 Create, 3 AE2, 4 Ars Nouveau, 1 Mekanism |
| Threshold 0.8, 0.6 or 0.4 | **0.4 at stage 2, 0.38 at stage 3 (still 5 milestones), 0.8 at stage 1** |
| *Ore, Tripled* (Mekanism) kept the generator's delivery, 70 advanced circuits, though every team needs it | 4 Pressure Frames, 4 Mob Matrices, 8 circuits |
| Seven Create milestones asked two Create items, *Tar on Tap* asked no AE2 item | One each |
| *Green thumb* waited behind the first network, so stage 1 was a corridor | It follows *First automation*: the Grower works in parallel |
| Three Ars milestones in a row asked 9 Mob Matrices | Only the first does |
| The harvest brazier waited behind spell writing | It follows the apparatus. Only the Chimera asks for both branches |
| One wire recipe had gains of 1.41 and 1.33, one lattice recipe 1.54 | Measured together on the demo pack: 1.41 and 1.06 |
| Create said "no Nether before stage 3", AE2 used Nether quartz at stage 1 | A short trip near the portal in evening 2. The fortress is never required |
| The jetpack is planned for stage 4 but no milestone held it | New `mekanism/jetpack`, small and optional. Its lock was accepted by the owner on 2026-12-23 |
| Arcane has a first-evening quest to place a source jar, locked until stage 2 | The quest moves to the middle band |
| Arcane kit 2 gives magebloom seeds, which need a stage 3 machine | Sourceberry bushes instead |

### Why 0.4

Read in the merged order, all requirements respected:

| | Stage 2 | Stage 3 |
|---|---|---|
| Milestones, and needed at 0.4 / 0.6 / 0.8 | 12: **5** / 8 / 10 | 13: **5** / 8 / 11 |
| Biggest single graph | Create, 4 | Create, 5 |
| Left when a team skips Create, AE2 or Ars | 9 with the forced crusher, 10, 9 | 8, 10, 9 |
| Milestones the module itself forces | *Crush It, Polish It* | *Ore, Tripled* |
| Assembler time: module, and the cheapest 5 / 8 / all 12 milestones | 44 min, and 4 / 8 / 13 | 43 min, and 11 / 19 / 48 |

- **It forces no disliked mod.** At 0.6 a team that skips Ars has exactly 8 milestones left at stage 3 and must do
  every one. At 0.4 it has 8 and picks 5. A little Create and AE2 stays needed by all, because
  the modules mix them: a crusher, an energy cell, some silicon and fluix. Nothing in a module comes from Ars.
- **It does not let a team skip the game.** The weight is in the module, not in the threshold: at stage 2, going from
  0.6 to 0.4 saves 4 minutes of Assembler out of 52. The 24 Relay Cores still need plates, lattices, cores, crops
  and crushed osmium.
- **Stage 1 stays at 0.8.** The 16 Seed Cores can be made without any milestone. At 0.4, three deliveries would
  open stage 2 before the first network, and the tour's lessons would be skipped.

## Bridges

Six, all optional, all under the rules of spec 029: a base recipe exists, nothing is faster, the gain is under 2.
Two of them, 2 and 4, need new amounts before they are built. Each is a build a
visitor can see.

| # | Bridge | From → to | Opens | Material saved | What is seen | Who it tempts |
|---|---|---|---|---|---|---|
| 1 | **Fluix from a mixer**, shipped by Create | 1 redstone, 1 `ae2:charged_certus_quartz_crystal`, 1 quartz, 250 mB water → 2 `ae2:fluix_crystal` | Stage 1 | None, it saves clicks | A mixer on a water pipe that feeds the network | The AE2 player, towards Create |
| 2 | **Geared lattice**, `assembler/energy_lattice_cell` | 1 `ae2:energy_cell`, 4 `osmium_lattice`, 1 copper → 2 `energy_lattice`, at 64 RPM | Stage 1 parts, asked from stage 2 | 6 % | A geared-up shaft into the Assembler, a stack of cells beside it | The Create player, towards AE2 |
| 3 | **Silicon cores**, `assembler/machine_core_pack_silicon` | 3 `drive_core`, 2 `steel_gear`, 6 `waxed_wire`, 3 `ae2:silicon` → 2 `machine_core_pack` | Same | 20 % | A millstone grinds certus, a fan through lava smelts it, on one belt | Both. The fan is stage 2 |
| 4 | **Gem frames**, `assembler/pressure_frame_gem` | 3 `polymer_plate`, 4 `crucible_steel_ingot`, 2 `gunmetal_ingot`, 2 `ars_nouveau:source_gem` → 2 `pressure_frame` | Gems at stage 2, frames asked from stage 3 | 9 % | Chambers at the end of the Create line, gems falling on the belt | The factory player who stops at Ars chapter 3 |
| 5 | **Source battery**, `assembler/power_pack_source` | 4 `energy_lattice`, 1 `ae2:energy_cell`, 4 `ars_nouveau:source_gem`, 3 `crucible_steel_ingot` → 2 `power_pack` | Same | 22 % | Jars and chambers inside the AE2 hall, fed by an export bus | The Ars player, towards AE2 |
| 6 | **Flower wire**, `assembler/waxed_wire_magebloom` | 2 copper, 1 `ars_nouveau:magebloom_fiber`, 2 honeycomb → 8 `waxed_wire` | Stage 3 | 29 % | A purple field cut by a brazier or a harvester arm | Everyone: wire is in every core |

Measured together on the dump of the real demo pack, the saving on parts is **11 % at stage 2, 14 % at stage 3 and 16 % at stage 4**.
Spec 029 wants 10 to 40 %. The earlier figures, 16, 31 and 30 %, were measured on the full pack, where recipes of mods the demo does
not install made AE2 and Ars parts cheaper.

**Bridge 2 gains 1.06, under the 1.1 floor, and bridge 4 gains 1.10, just at it.** Proposed amounts, measured the same way, for task 19:

| Bridge | Change | Gain | Still to settle |
|---|---|---|---|
| 2 | 3 `energy_lattice` instead of 2, in 600 t and 6,000 FE so that it is not faster | 1.59 | Nothing |
| 4 | 1 `ars_nouveau:source_gem` instead of 2 | 1.21 | Nothing |

With both changes the saving is 20 %, 23 % and 25 %.

Left out: `energy_lattice_source` makes the same part as bridge 2, and `growth_matrix_earth` opens when the stage that
eats that part is over. The certus crystal detector is shipped and stays, but a team makes a handful of them.

### The two players we were losing

**The factory player who dislikes magic** stopped after Ars chapter 3. Now chapter 3 pays:

1. Bridge 4, once its amounts are changed, turns their gem line into cheaper frames, for every frame of stages 3 and 4: 46 asked in milestones at stage
   3, 60 at stage 4.
2. From chapter 4 there are two branches. The factory branch is *Set in Sourcestone*, the apparatus, the brazier: a
   harvester of 9 by 9 blocks with no shaft. No spell is written, no flower is grown.
3. The guide gives three turret spells to copy as they are.
4. If they still stop, they lose nothing: at 0.4, no Ars milestone is needed.

**The Create beginner** scored the path 4 out of 10. Now:

1. **Ghost schematics.** The pack ships the main build of chapters 1 to 5. The player lays the ghost on the ground and
   fills it block by block. Gears and speeds are right the first time.
2. **The first fire is given.** *Copper Veins* rewards one lit `create:blaze_burner`: enough for the first brass and a small
   boiler. The fortress becomes a choice.
3. **The railway is a side branch.** The sorting office does not need it. Only the last milestone does.
4. One shared evening at most stands between two proud moments; the page says "stop here, it is a good place" after
   chapters 2, 4 and 5.

Neither fix was judged again by a player of that profile. The playtest is the judge.

### The closing goal

After stage 4 the graph is empty, and a veteran leaves. **Three mods, one launch** is the last thing to do, made of pieces that
exist: one hands-off launch whose parts went through at least two bridges and all three mods. It is an achievement, not a
milestone, so nobody is forced. It gives a title and one lamp on the plaza with the team's name. Then the weekly contract and
the open days go on.

## Arffornia's own role

Without its machines the three mods would only share a chest.

| When | Arffornia block | What it does for the journey | State |
|---|---|---|---|
| Evening 1 | **Space Elevator**, quay ports | The one customer. Every milestone leaves from it, in public | Works |
| Evening 1 | **Smelter** | Logs become tar and charcoal: the first process the player has not seen elsewhere | Works |
| Evening 1 or 2 | **Assembler** | Makes the machine-made parts of stages 2 and 3. The cores and the control parts are joined by hand. Fire at first, then a shaft, then electricity, then AE2 orders | Works |
| Evening 3 | **Alloy Furnace** | Gunmetal, for frames and detectors | Works |
| Evening 3 | **Quay ports**, for the stage module | Take the module and open the stage | Works |
| Evening 4 | A second Assembler on the river | The first time a team scales on purpose: 44 min become 22 | Works |
| Stage 3 | Four Assemblers, one bay each | AE2 commands them, Create turns them, Ars feeds them. **The room where the three mods meet** | Works, bay not played |
| Stage 4 | Quay port that refuses surplus, launch by redstone | Closes the hands-off loop | The port works. Redstone launch to do |
| Every week | **Station**: contract dock, sky launch, titles | Others exist | Website half built, game half to do |
| After the demo | Heavy press and chemistry vessel (D3 and D7 of the [slice plan](../../exec-plans/active/playable-slice.md)), Manifest Dock | New rooms, once these ones are proven. The base recipes of this order do not need them | Concepts |

**The test of the backbone:** no graph is needed whole. Skip all of Ars, or all of AE2's
graph, and the team still launches. Without the Assembler, nothing launches after *First power*.

## Tasks

One list. It replaces the order of the three path pages, whose own numbers stay in brackets. S is under a night of
agent work, M one night, L two or three. **State** was read on 2026-12-24. The Elevator is now a rocket: read "capsule port" and "Noyau port" below as its
quay ports.

### Already there

The tour and *First steps*, the graph, milestone deliveries, Smelter, Alloy Furnace, Assembler with fire, FE and rotation, base
recipes of all parts (Mods#243), kit delivery (Mods#262), rewards that survive a crash (Mods#263), the next goal shown after
a delivery (Mods#264), stage crate keys, achievements, the demo pack (Provisioning#82, #83), the Noyau port and a capsule port that refuses
surplus (Mods#269). The private beta gets it through the rolling `edge` mod; the full pack needs a release.

### Cut 1: the first playable evening

Done when four people who never saw the project join the test server and play the milestones of evenings 1 to 3 without a
command. The sky launch and the contract come in cut 2: until then the others see a chat line.

| # | Task | Repo | Size | After | Proof expected | State |
|---|---|---|---|---|---|---|
| 1 | Demo pack without the full pack's recipe scripts, for **Create and Mekanism** (Create T1) | Provisioning | M | | No recipe gives an item of an absent mod. The run below gives 43 of 43 on a fresh dump | **Done**, Provisioning#82, #83 |
| 2 | Noyau port takes the module and opens the stage (AE2 T0) | Mods | M | | GameTest: the Seed Cores by hopper, stage 2 opens once | **Done**, Mods#269 |
| 3 | Corrected checker on main, on a fresh dump | docs | S | 1 | `make check` green on main | Done in [docs#216](https://github.com/Arffornia/docs/pull/216) |
| 4 | Pin this order: stage, delivery, requirements, unlocks, thresholds, modules (Create T3, AE2 T6, Ars T1 and T2) | docs | M | 3 | The generator run twice gives the same 43 milestones | **Done**, [docs#212](https://github.com/Arffornia/docs/issues/212), `slice-2026-12.json` |
| 5 | Names and one-line texts, EN and FR, and publish the graph on staging (Ars T3 and T11) | docs, Website | S | 4 | Screenshots of the four stages, both languages | **Done**, [docs#213](https://github.com/Arffornia/docs/issues/213) |
| 6 | Milestone gifts: compass after *First automation*, lit burner after *Copper Veins* (AE2 T1) | Mods, Website | S | | GameTest: given once per team | **Done**, Mods#289 |
| 7 | First production line taught: Smelter with its fluid port, then Assembler | Mods | M | | Robot playthrough, then an independent UX verdict | **Done**, Mods#316 |
| 8 | Path choice, kit, four early quests, title | Mods | L | Website#279 | [Mods#268](https://github.com/Arffornia/Arffornia_Mods/issues/268) acceptance | Merged in the mod, issue still open |
| 9 | Kit and quest corrections: jar quest to the middle band, no magebloom seeds (Ars T10) | Website | S | | `content:check` green | **Done**, [Website#309](https://github.com/Arffornia/Arffornia_Website/issues/309) |
| 10 | Test server open to more than one account | infra, owner | S | | Two accounts online | To do, ops#25 |
| 11 | **Playtest 1**: evenings 1 to 3, a team and a solo | Playtest | M | 1, 2, 4 to 7, 10 | Times against this page, screenshots, bug list | To do, [docs#214](https://github.com/Arffornia/docs/issues/214) |

If nights run short, 8 and 9 can follow the first playtest. Nothing else can.

### Cut 2: the first full week

Done when a team opens stage 3 and a player who missed three days knows what to do.

| # | Task | Repo | Size | After | Proof expected | State |
|---|---|---|---|---|---|---|
| 12 | Live launch, server then client | Mods | M | 2 | GameTests, screenshots by day, night, Nether | **Done**, Mods#310. Screenshots not checked here |
| 13 | Guide pages for stage 2, with the team rule and the "good for a return" marks: Create 1 to 3, AE2 1 and 2, Ars 1 to 3, EN and FR (Create T4, AE2 T7, Ars T5) | Mods | M | 4, 11 | A fresh reader builds from the page alone | To do |
| 14 | Ghost schematics for Create chapters 1 to 5 | Provisioning, Playtest | S | 1 | Each one built in survival, and it turns | To do |
| 15 | Spell, helper and claim settings, ritual tablets only from their milestone (Ars T9) | Provisioning | S | 1 | Each case tried on a claim that is not yours | To do |
| 16 | Recap after an absence, with a next step on the player's path | Website, Mods | M | 12 | GameTests of spec 033 | Website in review |
| 17 | Weekly contract, game half: dock, board, outbox | Mods | L | 16 | One short week on the test server | Website in review |
| 18 | Capsule port accepts only what the goal needs (AE2 T2) | Mods | S | 2 | GameTest with an export bus, a belt, a packager (Create T5) | Export bus and belt tested. Packager to do |
| 19 | Bridges 2 to 5 as recipes, 2 and 4 with new amounts (Create T7, AE2 T12, Ars T4) | Mods | S | spec 029 fields | `alternatives.py` with 0 error, one GameTest each | To do |
| 20 | **Playtest 2**: stage 2, both modules, first brass, one player away for three days | Playtest | M | 12 to 19 | Rates marked estimate are replaced by measures; the door test passes | To do |

### Cut 3: stages 3 and 4

| # | Task | Repo | Size | After | Proof expected | State |
|---|---|---|---|---|---|---|
| 21 | Guide pages for stage 3, with the Assembler bay and the three turret spells (Ars T6) | Mods | M | 20 | As 13 | To do |
| 22 | Chunk loading for stations, farms and bridges (Create T6, AE2 T9) | Provisioning, Playtest | S | 20 | A farm and a station run with nobody near | To do |
| 23 | Spatial IO safety (AE2 T10) | Mods, Playtest | S | 20 | The private test list passes | To do |
| 24 | Performance: three trains, two halls, a gauge wall (Create T10) | Playtest | S | 22 | Spec 032 budget | To do |
| 25 | Launch by redstone, achievements *Hands off* and *On time*, Create title (AE2 T3 and T13, Create T8), and the closing goal *Three mods, one launch* | Mods, Website | S | 18 | GameTest: one launch per pulse | To do |
| 26 | Bridge 6 | Mods | S | 19 | As 19 | To do |
| 27 | Singularity at 64,000 items (AE2 T8) | Provisioning | S | 1 | One singularity made in game | To do |
| 28 | Guide pages for stage 4 | Mods | M | 21 | As 13 | To do |
| 29 | **Playtest 3**: one full delivery by train, one by AE2, the heist, the Chimera, the flight (Create T11, AE2 T14, Ars T7 and T8) | Playtest | L | 21 to 28 | Video of each final | To do |

**Later:** Manifest Dock and its model (AE2 T4, T5), tutorial rooms (AE2 T11), pictures of the Ars builds (Ars T12), team dock,
events of spec 033.

### Changes needed in the checker and generator

The pinned order is done ([docs#212](https://github.com/Arffornia/docs/issues/212)): `progression_gen.py --pin` with
`slice-2026-12.json`. A test compares it with the tables of [The common order](#the-common-order), so the two change together.
Still to do:

| Where | Change |
|---|---|
| Checker | Drop a recipe whose result is from a mod that is not installed. Today it hides the broken pack |
| Checker | Powered blocks need a power source, imbuing with pedestals needs pedestals, heat needs a burner |
| Generator, full pack | Never lock `ae2:energy_acceptor`, `ae2:energy_cell` or `ars_nouveau:scribes_table`: done for the demo only. No single-item delivery above a cap |

## Checker result

Corrected checker of [docs#216](https://github.com/Arffornia/docs/pull/216), demo mods only. The input is the recipe dump of a server started with the
demo pack of Provisioning#83 on 2026-12-22. The checker knows by itself that the magebloom and
the boss tribute are not found in the world: no scratch copy of the dump is needed any more.

| Run | Milestones | Modules |
|---|---|---|
| **This order**, with and without alternatives | **43 of 43** | **3 of 3** |
| Same, five new bridges added | 43 of 43, 5 of 5 bridges run | 3 of 3 |
| `progression_check.py` | 0 error, 0 warning | |
| Ordered walk, each stage opened only by its module | Reaches the last milestone | |

**Before the demo pack.** On the full pack dump of 2026-12-16, with the recipes that give an item of an absent mod taken out, 29 of 43
passed, and 30 of 43 when only Create's were. Mekanism's steel dust came out as an Immersive Engineering item, so *First storage network*
could not be delivered. In the demo pack no recipe of a demo mod does this.

**What green does not say.** The checker reads recipes. It does not know power, channels, heat, pedestals, bosses, time, or
fun. Nothing was played: playtest 1 is that proof.

## Challenge

One fresh reader judged this page on 2026-12-22, as two people, before the changes they caused.

| Reader | Score | Main complaints | Answer |
|---|---|---|---|
| A player back after a week, alone | 5/10 | Their milestones are gone. The Grower leads nothing after stage 2. The next step is not theirs | The four rules of [Coming back](#coming-back-after-a-week), the Grower's leads, *Green thumb* earlier |
| A bored veteran | 6/10 | Can finish the bar alone. Stage 1 is a corridor. Nothing after stage 4. Bridges too polite to change a build | The team rule, a parallel stage 1, the closing goal that needs two bridges |

Both said not to touch: no streak and no expiry, the one-crate contract, the replay, the Assembler bay, the hands-off loop. The
page was not scored again.

## Open for the owner

Both recommendations were accepted on 2026-12-23. Nothing is open here today.

| # | Question | Recommendation |
|---|---|---|
| 1 | Your rules say "lock only what builds machines" (2026-11-08) and "one item of its own mod per delivery" (2026-11-28). The end prizes bend them: the flywheel, the flight tablet, the jetpack and the archmage spell book would be locked, and the flight asks three Ars items. The AE2 controller and the steam engine would be locked at stage 3 too. Accept, for these items only? | **Yes.** A last milestone needs a prize, and one bulk item made it a tax. If no: these items are free, the last deliveries ask one item, and *Tribute*, *Thirty-Two Lanes*, *Full Steam Ahead*, *The Great Regulator*, *The Works Take Off* and *Ready for Take-off* need another reward |
| 2 | Pattern encoding stays free, your choice of 2026-12-09, under review since 2026-12-18. With autocrafting at stage 3, one pattern opens any lock of stage 4 | **Refuse to encode a locked item**, machines keep passing. Accepted, not built yet |

One more thing to know: the pacing curve of 2026-11-28 gives 1.5 h to stage 1 for an experienced player. The estimate here is
about 8 h for a solo beginner, all building included. Playtest 1 measures it.
