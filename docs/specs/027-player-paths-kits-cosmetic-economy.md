# 027 · Player paths, kits and cosmetic economy

| | |
|---|---|
| **Status** | Accepted. Brian answered all open questions on 2026-12-08 (see Decisions) |
| **Milestone** | M3 · Gameplay foundations |
| **Repos** | Arffornia_Website (paths, wallet, cosmetics, shop, payments), Arffornia_Mods (quests, path state, kits, cosmetics sync, pets), Arffornia_Provisioning (retire FTB Essentials kits) |
| **Related** | Initiatives rewards [#33](https://github.com/Arffornia/docs/issues/33) and cosmetics [#34](https://github.com/Arffornia/docs/issues/34) · [008](008-economy-and-rewards.md) (currency, typed rewards) · [009](009-ranks-roles-permissions.md) (ranks) · [012](012-legal-compliance.md) (legal) · [020](020-crates-and-keys.md) (crates) · [023](023-tutorials.md) (tour end) · [024](024-achievements-and-badges.md) (trigger engine, catalogue pattern) · [ADR 0018](../decisions/0018-sell-cosmetic-currency-only.md) · research [B monetization](../research/opportunity-landscape-2026-12/B-monetization.md), [D roles, kits, cosmetics, shop](../research/opportunity-landscape-2026-12/D-roles-kits-cosmetics-shop.md) |
| **Supersedes** | 008 D7 and its "no real money" non-goal; 009 axis 2 (ranks from the team tier) and the LuckPerms storage of cosmetics; 020 "shop keys cost in-game currency"; 023 "the Space Elevator moved to the first-join kit" |

## Summary

Brian's decisions of 2026-12-08 replace the team-tier ranks of 009 and the "earn-only" rule of
008. This spec defines three things:

1. **Player paths.** Each player follows a path: Workshop (tech), Arcane (magic), Grower (farming and
   cooking) and Frontier (exploration). All four ship at launch (D4). Each path has 5 levels.
   Small side quests tied to pack content give path XP. A level gives a kit of convenience items,
   a cosmetic and an achievement. Never a gated keystone, never power.
2. **Kits.** Kits are given on first join, at the end of the tour, per path level and with the
   supporter pack. When a team completes a stage, each current member gets a stage crate key. Pet eggs from pack mods go in crates. Validation is a CI tool, never a check at
   server start.
3. **A cosmetic economy.** One currency, the **Arff**, is earned by playing and can also be bought.
   Buying is a shortcut, never a gate. It buys cosmetics only. Ownership lives in the website
   database and flows through the existing reward ledger (`pending_rewards`). Real-money sales
   go through **Stripe Checkout** on the website (Brian, 2026-12-08), not a Minecraft webstore.

## Principles

| # | Principle | Source |
|---|---|---|
| P1 | Chill server for friend groups. Nothing here creates competition between players | Brian, 2026-12-08 |
| P2 | Paths are **per player**. A team mixes paths freely and does both tech and magic | Brian |
| P3 | **Never OP.** A level gives conveniences, cosmetics and achievements. Kits never hold a keystone that a milestone gates, nor a tool that changes the pace of a stage (jetpack, mining or building gadget) | Brian; kits draft rule 3 |
| P4 | Teams are FTB Teams: members and one team admin (the FTB owner). No company-like posts, no charter, no team rank | Brian (R4, R7 rejected) |
| P5 | Limits that matter are **per team**: 1 Space Elevator and 1 Particle Accelerator per team. They are enforced by the machine at placement (specs 022 and 025), not by paths | Brian |
| P6 | Money buys looks and time, not power. The currency buys cosmetics only. Nothing random is sold | Brian; Mojang Usage Guidelines (Legal section) |
| P7 | One delivery pipe with an audit trail: the reward ledger. Only the first-join kit stays in the mod, so it works when the website is down | 008, kits draft |
| P9 | No mod is forced on everyone. Several energy types are welcome; Create power is needed only for Create-related parts, magic energy only for magic content. Path kits follow that: a path kit holds tools for its own mods only | Brian, 2026-12-08 |
| P8 | Content is data: paths, quests, kits and cosmetics are catalogue entries, checked by tools in CI. A bad entry is skipped and logged at runtime; it never blocks boot | Brian |

## Goals and non-goals

**Goals**

- A player always has a small next goal besides the team's milestone: the next quest of their path.
- A free player gets every cosmetic family and every pet ability by playing.
- Each grant is exactly-once, visible on the website profile, and survives a world wipe.
- The shop works in the closed beta.

**Non-goals**

- Pet models and the cosmetic art pipeline. The landscape draft
  (`ops/morning-2026-12-08/cosmetics-pets-landscape.md`) covers them; a separate spec follows.
- Emotes. The pack has playerAnimator but no emote mod. Emotes wait until a pack mod brings enough
  of them (Brian: "don't make 50"). The catalogue already has an `emote` slot.
- A player market, `/pay`, or Arffs transfers (008 D5, D6 stay).
- Team cosmetics beyond the capsule livery and banner.

## Player experience

1. **First join.** The first-join kit: Station Compass, food, torches. No Space Elevator.
2. **End of the tour** (spec 023, step 6). A card offers the four paths, each with its level names
   and its first kit shown. The player picks one, or "Later". They get the Wrench, a daily crate key,
   the Station Graduate badge and **100 XP** in the chosen path, half of level 2. "Later" keeps the
   100 XP until the first pick.
3. **Playing.** The path screen (key `P`, and the website profile) shows the active path, the level,
   the XP bar and 3 to 5 open quests. A finished quest shows a toast: "+50 Workshop XP · +30 Arffs".
4. **Level up.** Toast, chat line for the team, the level kit in the inventory, a cosmetic in the
   wardrobe, a badge on the wall. The level name shows beside the player's name.
5. **Switching path.** From the path screen, at most **once per 24 hours** (rolling). XP and levels of
   every path are kept. Quests count only for the active path. Kits and cosmetics are given once per
   path level, ever: switching back never gives a kit again.
6. **Wardrobe.** Owned cosmetics, by slot. Equip in game, on the website or in the launcher.
7. **Shop.** The website shop lists every cosmetic with its price in Arffs and how to earn it for
   free. Arff packs and the supporter pack are bought on the website only.

## Design

### Paths and levels

Four paths of 5 levels. Level 1 is given when the player picks the path. Names are new; the old
LuckPerms rank names of 009 are reused where they fit.

| Level | XP | Workshop path · Voie de l'Atelier | Arcane path · Voie des Arcanes | Grower path · Voie du Terroir | Frontier path · Voie des Confins |
|---|---|---|---|---|---|
| 1 | 0 | Tinkerer · Bricoleur | Apprentice Mage · Apprenti mage | Gardener · Jardinier | Scout · Éclaireur |
| 2 | 200 | Mechanic · Mécanicien | Mage · Mage | Grower · Cultivateur | Explorer · Explorateur |
| 3 | 600 | Engineer · Ingénieur | Thaumaturge · Thaumaturge | Master Farmer · Maître fermier | Cartographer · Cartographe |
| 4 | 1,400 | Chief Engineer · Ingénieur en chef | Archmage · Archimage | Chef · Chef | Ranger · Rôdeur |
| 5 | 3,000 | Orbital Architect · Architecte orbital | Astral Eminence · Éminence astrale | Harvest Warden · Gardien des moissons | Frontier Pioneer · Pionnier des confins |

**Why two more paths.** The pack has deep content that is neither tech nor magic, and players who
like it have no path today:

| Path | Pack content it follows | Fit |
|---|---|---|
| Grower | Farmer's Delight, Create Central Kitchen, Cooking for Blockheads, Farming for Blockheads, Mystical Agriculture, Productive Trees, Sushi Go Crafting, Tree Tap | Chill play, and "heavy farming" is a free source of Arffs (Brian) |
| Frontier | Twilight Forest, L_Ender's Cataclysm, Dungeons Arise, YUNG's structures, Repurposed Structures, Terralith, Regions Unexplored, Waystones, Nature's Compass, Structure Compass, Lootr, Stellaris | Explorers bring loot and biomes back to the team |

A Builder path (Chipped, Rechiseled, Handcrafted, FramedBlocks, LittleTiles, Domum Ornamentum) was
considered: building is hard to judge by triggers without rewarding block spam. Left out.

**Pacing.** Early quests give 25 to 50 XP, mid 75 to 150, late 200 to 400. Level 2 comes in the
first evening, level 3 in the first week, level 5 after several weeks of play in that path.

### XP sources

| Source | XP | Arffs | Rule |
|---|---|---|---|
| Path quest | 25 to 400 | 20 to 150 | Once per player and quest. Only the active path's quests progress |
| End of the tour | 100 | 0 | Once per account, to the first path picked |
| Event (admin) | set per event | set per event | Admin grant with a reason, logged |

Milestones give no path XP: the team progression stays separate from the personal path.

### Quests

A quest is a catalogue entry with the **trigger format of 023 and 024**: one trigger, criteria,
optional `count` and `conditions`. The mod evaluates it with the same `TriggerBus` and `Criteria` as
achievements. Existing triggers cover nearly all quests: `item_crafted`, `item_obtained`,
`place_block`, `interact_block`, `entity_killed`, `biomes_explored`, `multiblock_formed`,
`machine_output`, `milestone_delivered`, `advancement_earned`. Two are new: `structure_entered` and
`market_delivered` (the market bin below).

A quest whose target is gated by a milestone carries the condition `team_has` (or
`stage_at_least`), so it appears only once the team unlocked it. The "gate" column below uses the
29 Nov generator proposal (744 unlocks); the live graph may differ, and the CI check of the
catalogue uses the live graph.

Bands: **early** quests lead from level 1 to 2, **mid** from 2 to 4, **late** from 4 to 5. Ids were
checked against the item models of the pack's 333 client jars (29,446 ids). **Unverified** marks an
id or advancement not found there.

#### Workshop (tech)

| Band | Quest | Trigger and target | Gate |
|---|---|---|---|
| early | Turning wheels | `place_block` `create:water_wheel` | stage 1 |
| early | Right tools | `item_crafted` `create:wrench` and `create:goggles` | free |
| early | First Smelter | `multiblock_formed` Arffornia Smelter | free |
| early | Alloy run | `item_crafted` `create:andesite_alloy`, count 64 | free |
| early | Plumbing | `place_block` `pipez:item_pipe`, count 16 | free |
| mid | Steel age | `item_crafted` `mekanism:steel_casing` | stage 1 |
| mid | Press the circuits | `place_block` `ae2:inscriber` | stage 1 |
| mid | Coke and fire | `advancement_earned` Immersive Engineering coke oven (**unverified** id) | free |
| mid | Line runner | `machine_output` any Arffornia machine, count 1,000 | free |
| mid | Pocket brain | `item_crafted` `computercraft:pocket_computer_normal` | free |
| late | Mechanical hands | `place_block` `create:mechanical_crafter`, count 8 | stage 4 |
| late | Orb of power | `place_block` `powah:energizing_orb` | stage 5 |
| late | Deep miner | `place_block` `mekanism:digital_miner` | stage 5 |
| late | Team player | `milestone_delivered`, count 3 | free |
| late | Rail baron | `place_block` `create:track`, count 500 | free |

#### Arcane (magic)

| Band | Quest | Trigger and target | Gate |
|---|---|---|---|
| early | First grimoire | `item_crafted` `ars_nouveau:novice_spell_book` | free |
| early | Berry picker | `item_obtained` `ars_nouveau:sourceberry_bush`, count 16 | free |
| early | Spirit lexicon | `item_crafted` `occultism:dictionary_of_spirits` | free |
| early | Dream flower | `item_obtained` `occultism:datura`, count 8 | free |
| early | Copper tome | `item_crafted` `irons_spellbooks:copper_spell_book` | free |
| mid | Scribe | `place_block` `ars_nouveau:scribes_table` | stage 2 |
| mid | Little helper | `item_crafted` `ars_nouveau:starbuncle_charm` | free |
| mid | Attuned | `item_crafted` `occultism:spirit_attuned_gem` | free |
| mid | Cauldron | `place_block` `irons_spellbooks:alchemist_cauldron` | stage 2 |
| mid | Calcination | `item_obtained` `theurgy:alchemical_sulfur_iron` | stage 2 (oven) |
| late | Ritualist | `place_block` `ars_nouveau:ritual_brazier` | free |
| late | Forge of Hephaestus | `place_block` `forbidden_arcanus:hephaestus_forge_tier_1` | free |
| late | Familiar | `item_crafted` `occultism:familiar_ring` | stage 4 (golden bowl) |
| late | Archmage's book | `item_crafted` `ars_nouveau:archmage_spell_book` | free |
| late | Spirit storage | `place_block` `occultism:storage_controller` | free |

#### Grower (farming and cooking)

| Band | Quest | Trigger and target | Gate |
|---|---|---|---|
| early | Tomato season | `item_obtained` `farmersdelight:tomato`, count 32 | free |
| early | Straw | `item_obtained` `farmersdelight:straw`, count 16 | free |
| early | First salad | `item_crafted` `farmersdelight:mixed_salad` | free |
| early | Orchard | `place_block` `productivetrees:alder_sapling`, `almond_sapling`, `allspice_sapling`, `coconut_sapling` | free |
| early | Sap | `place_block` `treetap:tap` | free |
| mid | Stew pot | `item_crafted` `farmersdelight:beef_stew` | stage 2 (pot) |
| mid | Kitchen | `place_block` `cookingforblockheads:cooking_table`, `fridge`, `sink`, `oven` | free |
| mid | Essence | `item_obtained` `mysticalagriculture:inferium_essence`, count 64 | free |
| mid | Sushi chef | `item_crafted` `sushigocrafting:salmon_nigiri` | free |
| mid | Altar | `place_block` `mysticalagriculture:infusion_altar` | stage 1 |
| late | Prudentium | `item_obtained` `mysticalagriculture:prudentium_essence`, count 256 | stage 3 |
| late | Feast | `place_block` `farmersdelight:shepherds_pie_block` | free |
| late | Soul jar | `item_crafted` `mysticalagriculture:soul_jar` | free |
| late | Arboretum | `item_obtained` 10 different `productivetrees:*_sapling` (criteria by tag, **unverified** tag) | free |
| late | Feed the Station | `market_delivered` (new), count 1,000 | free |

#### Frontier (exploration)

| Band | Quest | Trigger and target | Gate |
|---|---|---|---|
| early | Wanderer | `biomes_explored`, 10 | free |
| early | Waypoint | `interact_block` `waystones:waystone` | free |
| early | Looter | `interact_block` `lootr:lootr_chest`, count 10 | free |
| early | North is that way | `item_crafted` `naturescompass:naturescompass` | free |
| early | Camping | `interact_block` any `comforts:sleeping_bag_*`, 200 blocks from home (condition) | free |
| mid | Into the twilight | `advancement_earned` Twilight Forest entry (**unverified** id) | free |
| mid | Naga | `item_obtained` `twilightforest:naga_trophy` | free |
| mid | Globetrotter | `biomes_explored`, 30 | free |
| mid | Ruin seeker | `item_crafted` `structurecompass:structure_compass` | free |
| mid | Three ruins | `structure_entered` (new), 3 different structures | free |
| late | The Lich | `item_obtained` `twilightforest:lich_trophy` | free |
| late | Firebrand | `item_obtained` `cataclysm:ignitium_ingot` | free |
| late | Cartographer of worlds | `biomes_explored`, 60 | free |
| late | Lift-off | `item_crafted` `stellaris:rocket` | free |
| late | Network of stones | `place_block` `waystones:waystone`, 5 in different biomes (condition) | free |

### What a level gives

Each level gives **a kit, a cosmetic and an achievement** (024, one badge ladder per path). Level 5
also gives a statue of the player and the path's title cosmetic. Status: `pack` means the id exists in
the pack jars and is not gated in the 29 Nov proposal; `vanilla`; `arffornia` exists in Arffornia_Mods
main; `PLACEHOLDER` is a future item.

#### Workshop kits

| Level | Items | Cosmetic |
|---|---|---|
| 1 Tinkerer | `create:wrench` 1, `create:goggles` 1, `pipez:item_pipe` 16, `pipez:energy_pipe` 16, `powah:energy_cable_starter` 16 | title "Tinkerer" |
| 2 Mechanic | `mekanism:configurator` 1, `pipez:wrench` 1, `pipez:fluid_pipe` 16, `measurements:tape_measure` 1, `create:clipboard` 1 | hat: Flip Welding Mask |
| 3 Engineer | `laserio:laser_wrench` 1, `ae2:network_tool` 1, `rftoolsbase:smartwrench` 1, `functionalstorage:oak_1` 4 | back: Gear Drum |
| 4 Chief Engineer | `computercraft:pocket_computer_normal` 1, `sophisticatedstorage:barrel` 4, `trashcans:item_trash_can` 1, `create:schematic_and_quill` 1, `create:empty_schematic` 4 | emote slot reserved; trail: Slag Sparks |
| 5 Orbital Architect | `statues:player_statue` 1, `arffornia:path_plaque` 1 (PLACEHOLDER) | hat: Satellite Ring, title |

Kept out on purpose: `mekanism:basic_universal_cable` and `basic_mechanical_pipe` (gated stage 2),
`immersiveengineering:wirecoil_copper` (stage 2), `ironjetpacks:jetpack` (stage 5), gadgets.

#### Arcane kits

| Level | Items | Cosmetic |
|---|---|---|
| 1 Apprentice Mage | `ars_nouveau:worn_notebook` 1, `ars_nouveau:novice_spell_book` 1, `occultism:dictionary_of_spirits` 1, `ars_nouveau:source_gem` 8 | title "Apprentice Mage" |
| 2 Mage | `occultism:chalk_white_impure` 1, `occultism:datura_seeds` 8, `ars_nouveau:dowsing_rod` 1, `minecraft:lapis_lazuli` 32, `minecraft:amethyst_shard` 16 | hat: Hex Halo |
| 3 Thaumaturge | `modonomicon:modonomicon` set to Theurgy's book (component **unverified**), `theurgy:mercury_shard` 16, `theurgy:sal_ammoniac_crystal` 8, `occultism:divination_rod` 1, `forbidden_arcanus:arcane_crystal` 4 | back: rune satchel |
| 4 Archmage | `ars_nouveau:source_jar` 2, `ars_elemental:caster_bag` 1, `irons_spellbooks:common_ink` 8, `forbidden_arcanus:mundabitur_dust` 8, `irons_spellbooks:arcane_essence` 8 | trail: Hex Footprints |
| 5 Astral Eminence | `statues:player_statue` 1, `arffornia:path_plaque` 1 (PLACEHOLDER) | pet style: Gyro Owl, title |

Kept out: `ars_nouveau:scribes_table`, `imbuement_chamber` (stage 2), `enchanting_apparatus` (stage 3),
`occultism:sacrificial_bowl` (stage 4).

#### Grower kits

| Level | Items | Cosmetic |
|---|---|---|
| 1 Gardener | `farmersdelight:flint_knife` 1, `farmersdelight:tomato_seeds` 8, `farmersdelight:cabbage_seeds` 8, `farmersdelight:rice` 8, `minecraft:bone_meal` 32 | title "Gardener" |
| 2 Grower | `mysticalagriculture:watering_can` 1, `farmersdelight:rich_soil` 16, `farmersdelight:organic_compost` 8, `treetap:tap` 2, `farmersdelight:basket` 1 | hat: straw hat |
| 3 Master Farmer | `farmersdelight:skillet` 1, `farmingforblockheads:green_fertilizer` 16, `sushigocrafting:rice_seeds` 8, `sushigocrafting:cucumber_seeds` 8, `productivetrees:coconut_sapling` 2 | back: seed basket |
| 4 Chef | `cookingforblockheads:recipe_book` 1, `farmersdelight:iron_knife` 1, `farmingforblockheads:feeding_trough` 2, `sushigocrafting:avocado_sapling` 2 | outfit: chef apron |
| 5 Harvest Warden | `statues:player_statue` 1, `arffornia:path_plaque` 1 (PLACEHOLDER) | pet style: harvest rabbit, title |

Kept out: `farmersdelight:cooking_pot`, `cutting_board` (stage 2), `canvas` (stage 4).

#### Frontier kits

| Level | Items | Cosmetic |
|---|---|---|
| 1 Scout | `naturescompass:naturescompass` 1, `minecraft:spyglass` 1, `comforts:sleeping_bag_orange` 1, `minecraft:torch` 32, `waystones:return_scroll` 2 | title "Scout" |
| 2 Explorer | `structurecompass:structure_compass` 1, `sophisticatedbackpacks:backpack` 1, `waystones:warp_scroll` 2, `comforts:hammock_orange` 1, `minecraft:map` 4 | hat: explorer cap |
| 3 Cartographer | `twilightforest:magic_map_focus` 2, `waystones:bound_scroll` 2, `sophisticatedbackpacks:iron_backpack` 1 | back: Cargo Frame |
| 4 Ranger | `sophisticatedbackpacks:pickup_upgrade` 1, `waystones:waystone` 1, `waystones:warp_scroll` 4, `minecraft:golden_carrot` 16 | trail: dust of the road |
| 5 Frontier Pioneer | `statues:player_statue` 1, `arffornia:path_plaque` 1 (PLACEHOLDER) | pet style: Bip, the cargo drone, title |

Kept out: `waystones:warp_stone` (stage 2).

### Other kits

| Kit | When | Contents | Delivery |
|---|---|---|---|
| First join | First login, once per account | `arffornia:station_compass` 1, `minecraft:cooked_beef` 16, `minecraft:torch` 16, `comforts:sleeping_bag_orange` 1 | Mod config `station.starterKit`, as today (works offline) |
| End of the tour | Tour completed, once | `arffornia:wrench` 1, a daily `arffornia:crate_key` 1, Station Graduate badge, 100 path XP. **Never the Space Elevator** | Reward ledger, after the player left the plot (the plot restores the inventory) |
| Supporter | Supporter pack bought, or granted at an event | `statues:player_statue` 1, `minecraft:firework_rocket` 32, `minecraft:cake` 1, `handcrafted:fancy_painting` 1, `arffornia:supporter_banner` 1 (PLACEHOLDER). Cosmetics below | Reward ledger |
| Event | Event window | Set per event, same rules | Reward ledger |
| Stage completion key | The team completes a stage (spec 017: about 80 % of its milestones plus its Noyau module) | One `arffornia:crate_key` for the stage crate `arffornia:stage/<n>`. Its loot table holds nice items of that stage and earlier ones, never a keystone of a later stage | Reward ledger, one row per member |

**Stage completion key rules** (Brian, 2026-12-08):

- Every player who is a **current member** of the FTB team at the moment the stage completes gets one
  key. The website snapshots the member list in the same transaction as the stage event and writes
  one `pending_rewards` row per member, source `stage`, idempotency key `stage:<team>:<n>:<user>`.
- Offline members get the key at their next login (claim on join, 020 D5).
- A player who joins the team later does **not** get the keys of stages completed before.
- The key is bound to the player (020 D1) and opens at the crates at spawn. It is never sold.

There is no returning-player kit and no per-stage item kit: the stage key replaces them.

The Wrench also gets a **simple crafting-table recipe** (Brian), so the tour Wrench is a gift, not a
requirement. Today `arffornia:wrench` has no recipe on main.

The 9 FTB Essentials kits (per-rank beef kits, `Starter-kit`, `Electrician`) and their LuckPerms
nodes are deleted. `Electrician` hands out a stage 7 cable every day.

### Pet eggs in crates

| Item | Crate | Status |
|---|---|---|
| `rpg_companions_tiny_dragons:egg_tiny_dragon` | legendary, replaces `minecraft:elytra` | pack; hatches from heat |
| `chest_with_legs:eye_bone` | legendary or event | pack; **how it summons Chester is unverified** |
| Arffornia pet styles | event and streak crates | a token item that redeems a `cosmetic` grant, `arffornia:cosmetic_token` (PLACEHOLDER) |

Spawn eggs (`*_spawn_egg`) are never rewards. Alshanex's Familiars has no egg item: its familiars are
tamed in the world.

### Kit and quest validation

A tool, `check-content`, runs in CI only:

| Check | Fails when |
|---|---|
| Item exists | An id is not in the pack item index (built from the modpack lockfile jars, spec 014) |
| Not gated | An id is the result of a milestone unlock in the live graph export, unless the entry carries the same `team_has` condition (quests only; kits never) |
| Not a pace-changer | An id is in `denylist.json` (jetpacks, gadgets, flight, magnets) |
| No Space Elevator | Any kit names `arffornia:space_elevator` |
| Stage crates | A stage crate's loot table names an item gated at a later stage |
| Fits | A kit needs more than 36 slots (`RewardCatalog::MAX_SLOTS`) |
| Texts | Name or description missing in `en` or `fr` |

It runs in Website CI (kits, quests, cosmetics) and Mods CI (first-join kit, crate loot tables). At
runtime, an unknown id in a kit is skipped with a warning; nothing is checked at boot.

### Cosmetic economy

#### The currency: Arffs

One currency, the **Arff** (`⟁`), as 008 D1 proposed. It has no real-world value, cannot be cashed
out, transferred between players or servers, or converted. Its name and symbol do not resemble
Minecoins. Storage is 008's: `users.money` as a whole-number `BIGINT` and a `money_ledger` table.

**It buys cosmetics only.** 008's convenience sinks (extra home slot, path change fee) are removed,
since a bought currency must not buy gameplay. Keys and crates are not sold for Arffs (P6).

#### Earning (free to play)

| Source | Amount (start values) | Cap |
|---|---|---|
| Starting balance | 500 | once per account |
| Daily login | 50 | once a day, after 10 minutes played |
| Vote ([010](010-vote-sites.md)) | 100 per vote, streak bonus up to +50 % | site cooldowns |
| Path quests | 20 to 150 per quest | once per quest |
| Market bin at the Station (farming) | 1 Arff per 8 items from a daily list of 5 farmable goods (crops, logs, cooked food) | 300 per day |
| Crates (luck) | pouches of 50 to 500 Arffs; cosmetic tokens | crate odds, shown (020 D4) |
| Events | set per event | admin |

A regular player (about an hour a day, votes) earns about **450 Arffs a day**, 3,000 a week. A heavy
farmer earns up to about 800 a day.

#### Prices

| Tier | Example | Price (Arffs) | Free play time |
|---|---|---|---|
| Common | title colour, emoji pack | 1,500 | about 3 days |
| Rare | hat, trail | 4,000 | about 9 days |
| Epic | back item, outfit | 9,000 | about 3 weeks |
| Legendary | pet style | 15,000 | about 5 weeks |

#### Buying Arffs

| Pack | Price | Arffs | Per euro |
|---|---|---|---|
| Small | 5 € | 1,200 | 240 |
| Medium | 10 € | 2,600 | 260 |
| Large | 20 € | 5,600 | 280 |

1 € buys about half a day of regular play: a shortcut, not a gate. Every cosmetic family can be
earned. Spending is capped at **50 € per account per calendar month**. The purchase page shows the
same "about N days of play" line as the shop.

#### Supporter pack

One-time purchase, **15 €**, no subscription. It is sold as cosmetics, not as a donation (see Legal).

| Gives | Detail |
|---|---|
| Role cosmetics | title "Supporter · Soutien", name colour, gold Station Hard Hat |
| Supporter kit | table above, decoration only |
| Stylish pet | a supporter style of the Capsule Pup. Same ability as the free Capsule Pup |
| Arffs | 1,500 |

The same items can be granted at events (Brian). Event grants use the source `event`, purchases
`supporter`.

#### Cosmetics catalogue

Slots: `title`, `name_colour`, `hat`, `back`, `outfit`, `trail`, `pet`, `emoji_pack`, `emote`
(reserved), and team slots `capsule_livery` and `banner`. **No capes and nothing that looks like one**
(Usage Guidelines). One item per slot is equipped.

Each cosmetic has: key (`arffornia:hat/flip_welding_mask`), slot, `{en, fr}` name and description,
rarity, price in Arffs or none, `earn` hint (`{en, fr}`), flags `supporter_style` and `event_only`,
an event window, the asset version, and a status (`draft`, `published`, `retired`). Retired cosmetics
stay owned and wearable.

#### Pets and their abilities

Pets are Arffornia's own, rendered client-side as followers (cosmetics draft, D2). The **ability** is
a small attribute modifier the server puts on the owner while the pet is equipped. It is defined
per **species**, and every species has a free way to earn it. Paid and supporter pets are **styles**
of a species: same ability, different look.

| Species | Ability (1.21.1 attribute) | Free source |
|---|---|---|
| Capsule Pup | `movement_speed` +5 % | Workshop level 3 |
| Harvest rabbit | `jump_strength` +0.1 | Grower level 5 |
| Gyro Owl | `safe_fall_distance` +3 | Arcane level 5 |
| Bip, the cargo drone | `block_interaction_range` +0.5 | Frontier level 5 |
| Orbital Jelly | `oxygen_bonus` +1 | event crate |

No ability in combat stats (damage, armour, health). The values are start values, tuned at playtests.

#### Shop rules

| Rule | Detail |
|---|---|
| Public prices | The shop page lists every cosmetic, every pack and every price, without login |
| Purchase | Atomic: debit, entitlement and ledger row in one transaction (Website#90 pattern) |
| Undo | A cosmetic bought with Arffs and never equipped can be undone within 24 hours, once per item |
| Shop in the beta | Allowed. Arffs and cosmetics belong to the account and survive world wipes |
| Purchase history | The profile lists every real-money payment and its Arffs (guideline requirement) |

### Payments with Stripe

Brian decided on 2026-12-08 that the payment provider is **Stripe**, not Tebex (see Decisions, D1).
Stripe docs read on 2026-12-08; links are given per fact.

#### What exists today

The Website has **no payment code**: no Stripe, Tebex or PayPal dependency in `composer.json`, `app`,
`config` or `routes` (`main` at `cc122cd`). The PayPal PR #25 is closed. The shop that exists sells
items for in-game money only:

| Piece | Today | With this spec |
|---|---|---|
| `shop_items` | `real_price`, `promo_price` (in-game money despite the name), `is_unique`, `commands` | Keeps Arff-priced rows. Arff packs and the supporter pack become rows with `type` `currency_pack` or `supporter`, a euro price in cents and a `stripe_price_id`. `commands` is never used for paid products |
| `user_sale` | one row per in-game purchase | Unchanged for Arff purchases; real-money purchases go to `payments` |
| `ShopItemsService::purchaseItem` | debit under `lockForUpdate` in one transaction (Website#90) | The same pattern for Arff purchases and for crediting a paid pack |
| `POST shop/buy/{item}` | `auth`, `throttle:shop-buy` | Stays for Arff purchases. Checkout gets its own route |

New dependency: the official PHP SDK, `stripe/stripe-php`.

#### What Tebex would have done, and is not built

- No external webstore and no Tebex game-server plugin that polls the store and runs console
  commands. The website's `pending_rewards` ledger stays the only way anything reaches the game.
- No Tebex package or category setup, no creator codes, no Tebex fees.
- The earlier recommendation "merchant of record for the beta" is not dropped: Stripe offers its own
  merchant-of-record mode, Managed Payments, which Brian chose (D2).

#### Checkout flow

**Checkout Sessions created by the server**, hosted page, `mode=payment`. Not Payment Links: a
Payment Link can only carry the buyer through a `client_reference_id` URL parameter, and cannot check
the monthly cap or the withdrawal waiver before the payment
([Payment Links URL parameters](https://docs.stripe.com/payment-links/url-parameters)).

1. The signed-in player opens a pack on `/shop` and ticks the immediate-delivery box (see
   Withdrawal right). The website checks the monthly cap and the Minecraft account link.
2. `POST /shop/checkout/{product}` creates a `payments` row (`status = created`) and a Checkout
   Session with the product's Price, `client_reference_id` = user id, `metadata.payment_id`,
   `success_url` = `/shop/checkout/return?session_id={CHECKOUT_SESSION_ID}`, and
   `consent_collection.terms_of_service = required`. It redirects to the Stripe page.
3. The player pays on Stripe.
4. Stripe sends `checkout.session.completed` to the webhook. The website fulfils: the Arffs (and, for
   the supporter pack, its cosmetics and kit) through one `pending_rewards` row of types `currency`
   and `cosmetic`, in one transaction with the `payments` update.
5. The return page runs the same fulfilment, so the player sees the Arffs at once if the webhook is
   late. Stripe recommends both and says the webhook is required, because the buyer may never reach
   the return page ([Fulfil orders](https://docs.stripe.com/checkout/fulfillment)).

Fulfilment is **one function**, called by the webhook and the return page, safe to run several times
and at the same time for one session (Stripe's own requirement in the same page). It retrieves the
Session from the API, fulfils only if `payment_status` is not `unpaid`, and is idempotent on
`payments.stripe_checkout_session_id` under `lockForUpdate`. Delayed payment methods finish with
`checkout.session.async_payment_succeeded` or `checkout.session.async_payment_failed`; the beta
enables cards and wallets only, but the handler covers both events anyway.

#### Webhook

`POST /api/payments/stripe/webhook`, no auth middleware, no CSRF, rate limit off for Stripe.

| Rule | Detail | Source |
|---|---|---|
| Signature | Verify the raw body, the `Stripe-Signature` header and the endpoint's `whsec_` secret with the SDK (`\Stripe\Webhook::constructEvent`). The SDK rejects timestamps older than 5 minutes by default; keep the default and NTP on the host | [Webhooks](https://docs.stripe.com/webhooks) |
| Answer fast | Return `2xx` before slow work; the heavy part runs in a queued job | same |
| Retries | Live mode retries for up to three days with exponential backoff; test mode three times in a few hours | same |
| Duplicates | The same event can arrive twice: store each processed event id (`stripe_events.id` UNIQUE) and skip known ids. Two different events for one object are deduplicated by the fulfilment key above | same |
| Order | Not guaranteed. Never use `created` to order events; read the current object from the API when it matters | same |

Events handled:

| Event | Effect |
|---|---|
| `checkout.session.completed`, `checkout.session.async_payment_succeeded` | Fulfil (above) |
| `checkout.session.async_payment_failed`, `checkout.session.expired` | `payments.status` = `failed` or `expired`; nothing credited |
| `charge.refunded` | Debit the pack's Arffs (`money_ledger` reason `refund`), revoke supporter entitlements, `payments.status = refunded` |
| `charge.dispute.created` | Debit the Arffs (reason `chargeback`), revoke supporter entitlements, lock the shop for the account |
| `charge.dispute.closed` | If `won`, credit the Arffs back and unlock |

Event names from [Types of events](https://docs.stripe.com/api/events/types).

#### Refunds and disputes in Stripe

- Refunds are issued from the website admin (or the Stripe Dashboard) through the Refunds API. Every
  `POST` to Stripe sends an `Idempotency-Key` such as `refund:<payment id>`. Stripe keeps keys at
  least 24 hours and replays the first answer to a retry
  ([Idempotent requests](https://docs.stripe.com/api/idempotent_requests)).
- The webhook, not the admin action, applies the debit, so a refund made in the Dashboard (or by Stripe
  itself under Managed Payments) is handled the same way.
- A dispute comes with a dispute fee. The answer window is usually 7 to 21 days depending on the card
  network; missing it loses the dispute
  ([Respond to disputes](https://docs.stripe.com/disputes/responding)). Under Managed Payments,
  Stripe handles disputes itself.
- Spent Arffs make the balance negative after a refund or dispute: the shop locks, never the game.

#### Withdrawal right

Checkout can require acceptance of the terms of service: `consent_collection.terms_of_service =
required` shows a checkbox, needs the terms URL in the Dashboard's public business details, and the
Session then has `consent.terms_of_service = accepted`. Checkout's custom fields are text, number or
dropdown only ([Custom components](https://docs.stripe.com/payments/checkout/custom-components)).
So the explicit request for immediate delivery and the loss of the withdrawal right is a separate,
unticked box on **our** pack page, before the redirect; its time is stored in
`payments.withdrawal_waiver_at`. Wording to confirm with a lawyer (see Refunds).

#### Tax and the seller of record

Brian chose **A, Managed Payments** (D2): Stripe is the merchant of record, which is the least
paperwork for one person. B stays the fallback if Stripe's review refuses the account; the Checkout
and webhook code is the same either way.

| | **A. Managed Payments** | **B. Stripe Payments + Stripe Tax** |
|---|---|---|
| Seller of record | Stripe. The buyer sees "Sold through Link"; the statement reads `LINK.COM* <descriptor>` | Brian, under a legal status |
| VAT | Stripe calculates, collects, files and pays it in 80+ countries | Stripe Tax calculates and exports; Brian registers and files |
| Disputes, fraud, payment support | Stripe | Brian, with Radar and the Dashboard |
| Refunds | Brian or Stripe; Stripe may refund within 60 days and applies regional withdrawal periods | Brian |
| Eligibility | FR businesses are listed; digital products including video games, with an eligible tax code; Stripe reviews each business. Fee: see stripe.com/pricing | Any Stripe account |
| Limits | Checkout or Payment Links only (fine here); no custom domain on the payment page | None for this use |

Sources: [Managed Payments](https://docs.stripe.com/payments/managed-payments),
[eligibility](https://docs.stripe.com/payments/managed-payments/eligibility),
[how it works](https://docs.stripe.com/payments/managed-payments/how-it-works),
[Stripe Tax in the EU](https://docs.stripe.com/tax/supported-countries/european-union).

VAT facts for option B, from the Stripe Tax EU page: an EU business whose cross-border sales to EU
consumers stay under **10,000 € per calendar year** charges its home country's VAT (Stripe's "small
business" option tracks the threshold and warns). Above it, VAT is due in each buyer's country, usually
through one **OSS** registration and one return in France. Stripe Tax exports the reports; it does not
file French OSS returns itself (filing partners exist). Prices are shown VAT included either way:
Prices use `tax_behavior = inclusive`.

Stripe's [restricted businesses](https://stripe.com/legal/restricted-businesses) list puts the "sale
of in-game credits or items, unless the merchant is the operator of the virtual world" under prior
approval. Arffornia operates its server, so it is the operator; the Stripe account must describe the
activity as it is (cosmetics and a cosmetic currency for our own Minecraft server). Gambling is
prohibited there too, which matches P6: nothing random is sold.

#### Keys and environments

- `STRIPE_SECRET` (a restricted key limited to Checkout Sessions and Refunds) and
  `STRIPE_WEBHOOK_SECRET` come from sops in Provisioning, like the other website secrets. Never in
  the repo, never logged.
- Staging uses test-mode keys and its own webhook endpoint. Local runs use
  `stripe listen --forward-to <host>/api/payments/stripe/webhook`.
- Live keys exist only on production, and only after the legal items below are done.

### Anti-abuse

| Risk | Counter |
|---|---|
| Double grant (retries, two servers) | Every grant has an idempotency key (stage keys: one per team, stage and member); `UNIQUE (user, path, level)` for level kits; `UNIQUE (user, cosmetic)` for entitlements; the existing claim key of `pending_rewards` |
| Alt accounts farming the start balance or daily login | Start balance once per linked Minecraft account; daily login after 10 minutes played; no Arffs transfers |
| AFK farming | Market bin cap per day; quests once each; `machine_output` quests count real output |
| Joining a team just before a stage completes, or after, to collect keys | Keys go to members at the moment of completion only; leaving and rejoining gives nothing again (idempotency key) |
| Path hopping for kits | Kits once per path level forever; switch cooldown 24 hours |
| Forged earn calls | Earn endpoints only for the game server service role; amounts bounded per source in config |
| Payment fraud, chargebacks | Stripe webhooks verified by signature; processed event ids stored; fulfilment idempotent on the Checkout Session id; a dispute debits the Arffs; a negative balance locks the shop, never the game |
| Cap bypass | The monthly cap is checked when the Checkout Session is created, counting `created` and `paid` sessions of the month, under a per-user lock |
| Inflation | 008's metrics: faucet vs sink, alert when the faucet is twice the sink for 14 days |
| Admin mistakes | Admin grants need a reason, are logged with the admin id, and show on the profile |

### Refunds

| Case | Rule |
|---|---|
| Arff pack, unspent, within 14 days | Refunded on request through Stripe; the `charge.refunded` webhook debits the Arffs |
| Arff pack, spent | No refund after the buyer confirmed immediate delivery and the loss of the withdrawal right at checkout (Code de la consommation, art. L221-28 13°, **to confirm with a lawyer**) |
| Cosmetic bought with Arffs | Undo within 24 hours if never equipped; Arffs back |
| Server closes | Sales stop 30 days before; announced in the terms |
| Ban | Purchases are not refunded for a ban that follows the rules; stated in the terms |

### Legal

Source: [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines), section
"Servers and hosting", read on 2026-12-08. What it allows:

| The guidelines allow | Our use |
|---|---|
| Selling cosmetics, **except capes or anything that looks like a cape** | Cosmetics only; no cape slot |
| Selling in-game virtual currencies with no real-world value, not cashed out, not transferable to other servers, not convertible, not looking like Minecoins | Arffs |
| Selling entitlements that affect gameplay, if they don't ruin others' experience or give a competitive advantage | Pet abilities are small, non-combat, and earnable free. Kits are never sold; the supporter kit is decoration |
| Donations, if the donor gets nothing only they can use | The supporter pack is a **sale** of cosmetics, labelled as a purchase, not a donation |

What it requires:

| Requirement | Where |
|---|---|
| Content suitable for all ages, no gambling | Nothing random is sold; keys come only from play; odds shown |
| An online payment and purchase history for anyone who paid | Website profile |
| All content and prices shown before joining or signing in | Public shop page |
| The server owner is responsible for data protection | Privacy policy (012) |
| Don't hide Minecraft's EULA or dialogs | Unchanged |

Other notes, **to check before the first sale**:

- **Business status.** Managed Payments (D2) does not remove the need for a French business status.
  Regular sales for profit are a professional activity, and Stripe's eligibility rules speak of
  "your business". A study of 2026-12-08 gives this plan:
  1. Brian registers a **micro-entreprise** before regular sales start.
  2. **Managed Payments at launch**: Stripe stays the merchant of record and handles VAT.
  3. Once yearly sales pass about **2,000 to 3,000 €**, consider plain Stripe Payments with the VAT
     franchise (*franchise en base de TVA*, threshold 37,500 €), which avoids the Managed Payments fee.

  **To confirm with URSSAF or an accountant:** the activity class (BIC services likely), and whether
  Managed Payments requires an EU VAT number. If Stripe refuses the account, fallback B applies:
  Brian is the seller and handles VAT as above.
- The terms of sale (CGV) and the `/terms` page of 012 must cover Arffs, refunds, minors and the
  withdrawal waiver, and be set as the terms URL in Stripe.
- Prices include VAT.
- The privacy policy of 012 names Stripe as a processor of payment data (and, under Managed
  Payments, Link as the seller's support channel).

### Data model

#### Website

| Table | Columns | Notes |
|---|---|---|
| `player_paths` | `user_id`, `path`, `xp`, `level`, `updated_at`; PK (`user_id`, `path`) | One row per path tried |
| `users` (new columns) | `active_path` nullable, `path_switched_at` nullable | Cooldown from `path_switched_at` |
| `path_xp_events` | `id`, `user_id`, `path`, `delta`, `source` (`quest`, `tutorial`, `event`, `admin`), `ref`, `idempotency_key` UNIQUE, `created_at` | XP ledger; `player_paths.xp` is its cached sum |
| `path_quests` | `id`, `path`, `band`, `document` JSON, `status` | Same pattern as `achievements` (024) |
| `path_level_grants` | `user_id`, `path`, `level`, `pending_reward_id`; UNIQUE (`user_id`, `path`, `level`) | Once per level, ever |
| `money_ledger` | from 008: `user_id`, `delta`, `reason`, `ref`, `idempotency_key` UNIQUE, `created_at` | Reasons add `quest`, `market`, `purchase`, `cosmetic_buy`, `cosmetic_undo`, `refund`, `chargeback` |
| `cosmetics` | `key` PK, `slot`, `name` JSON, `description` JSON, `earn` JSON, `rarity`, `price` nullable, `species` nullable, `supporter_style`, `event_only`, `available_from`, `available_until`, `asset_version`, `status` | Catalogue |
| `cosmetic_entitlements` | `user_id`, `cosmetic_key`, `source`, `source_ref`, `granted_at`, `revoked_at`; UNIQUE (`user_id`, `cosmetic_key`) | Source of truth for ownership |
| `cosmetic_loadouts` | `user_id`, `slot`, `cosmetic_key`; PK (`user_id`, `slot`) | What is equipped |
| `payments` | `id`, `user_id`, `shop_item_id`, `stripe_checkout_session_id` UNIQUE, `stripe_payment_intent_id` nullable, `amount_cents`, `currency`, `arffs`, `status` (`created`, `paid`, `failed`, `expired`, `refunded`, `disputed`), `withdrawal_waiver_at`, `tos_accepted`, `fulfilled_at`, `refunded_at`, `created_at` | Real-money purchases, Stripe only |
| `stripe_events` | `id` PK (Stripe event id), `type`, `processed_at` | Webhook deduplication |
| `shop_items` (new columns) | `type`, `price_cents` nullable, `stripe_price_id` nullable | Paid products only |

Kits are **files** in the Website repo (`resources/kits/<id>.json`), one entry list in the
`RewardCatalog` format, so CI can check them. `shop_items` keeps the Arff packs and the supporter
pack with `type` `currency_pack` or `supporter`.

#### Reuse of the reward ledger

Today `pending_rewards` holds typed `contents` (`item`, `permission`, `rank`, `lucky_box`, `key`), a
`source`, a `claim_key`, `announce` and a `{en, fr}` `label`; the mod claims and delivers, and skips
types it does not know.

| Change | Detail |
|---|---|
| New type `cosmetic` | `{"type": "cosmetic", "key": "arffornia:hat/flip_welding_mask"}`, 0 slots. The website writes the entitlement when it creates the reward; the mod's claim refreshes its cache and shows the toast |
| New type `currency` | `{"type": "currency", "amount": 100}`, 0 slots. Applied to `money_ledger` at creation, in the same transaction; the mod only shows it |
| New sources | `path_level`, `tutorial`, `event`, `supporter`, `kit`, `stage` |
| Level up | The website creates one `pending_rewards` row: the kit's items, the cosmetic, `announce = true`, a label such as "Workshop level 2: Mechanic". The badge comes from the 024 web evaluator |

`permission` grants for cosmetics (009, `arffornia.cosmetic.*`) are no longer used.

#### Endpoints

| Endpoint | Caller | Purpose |
|---|---|---|
| `GET /api/paths` | public | Paths, levels, names, kit previews |
| `GET /api/paths/quests?since=<version>` | game server | Quest catalogue, cached on disk by the mod |
| `GET /api/players/{uuid}/paths` | game server, owner, public if the profile is public | Active path, XP and levels |
| `POST /api/players/{uuid}/paths/active` | game server, owner | Switch; `409` with `retry_after` during the cooldown |
| `POST /api/players/{uuid}/paths/xp` | game server | `{path, quest, idempotency_key}`; XP and Arffs come from the catalogue, not the caller |
| `POST /api/players/{uuid}/wallet/earn` | game server | Market bin and login; bounded per source |
| `GET /api/players/{uuid}/wallet` | game server, owner | Balance and recent ledger rows |
| `GET /api/cosmetics` | public | Catalogue with prices |
| `GET /api/players/{uuid}/cosmetics` | game server, owner | Owned and equipped |
| `PUT /api/players/{uuid}/cosmetics/loadout` | game server, owner (website, launcher) | Equip; refuses what is not owned |
| `POST /api/shop/cosmetics/{key}/buy`, `POST /api/shop/cosmetics/{key}/undo` | owner (website) | Arff purchases |
| `POST /shop/checkout/{product}` | owner (website, session auth) | Checks cap, link and waiver; creates the Checkout Session; redirects |
| `GET /shop/checkout/return?session_id=` | owner | Runs fulfilment, shows the result |
| `POST /api/payments/stripe/webhook` | Stripe | Signature-checked; deduplicated on event id; fulfilment idempotent on the Session id |
| `GET /api/me/purchases` | owner | Payment history |

#### Mod

| Piece | Detail |
|---|---|
| Attachment `arffornia:path` | Active path, level per path, `switched_at`; cache of the website. Synced to the owner only |
| Attachment `arffornia:cosmetics` | **Equipped keys only**, one per slot. Sent to every client that tracks the player, on start of tracking and on change. NeoForge 21.1 attachment sync **to verify**; otherwise a `ClientboundEquippedCosmetics` payload |
| Owned list | Not stored in game. The wardrobe screen fetches it from the website when opened |
| Quest evaluation | `TriggerBus` and `Criteria` of 024; progress in the `achievements` style attachment; completions sent through an outbox with idempotency keys, like `AchievementOutbox` |
| Pet abilities | `data/arffornia/arffornia_pet/<species>.json` maps a species to an attribute modifier; applied on equip and login, removed on unequip |
| Market bin | A Station block; daily list from config; sends `wallet/earn` with the count |
| Title display | The active level name beside the player's name in chat and the tab list, from lang keys (ADR-0014) |

## Testing

| Test | Kind |
|---|---|
| XP once per quest, even with two calls and the same key | Website feature test |
| Level up creates one reward with the right kit; switching away and back gives nothing | Website feature test |
| Stage completed: one key per current member, none for a member who joins after | Website feature test |
| Switch during cooldown returns `409` with `retry_after` | Website feature test with a fixed clock |
| Purchase and undo keep `sum(money_ledger) == users.money` under parallel requests | Website feature test |
| Webhook replay credits once; webhook and return page at the same time credit once; refund and dispute debit; dispute won credits back | Website feature tests with Stripe-shaped payloads signed with a test secret, Stripe API faked at the HTTP client |
| Bad or stale signature is refused with `400` | Website feature test |
| Cap reached: no Checkout Session is created | Website feature test |
| One real purchase, refund and dispute in test mode (card `4242 4242 4242 4242`, Stripe CLI forwarding) | Manual, on staging, before live keys |
| `cosmetic` and `currency` entries: mod claims, shows the toast, never gives an item | Mods GameTest with the in-memory backend |
| Equipped keys reach a second client; unowned key refused | Mods GameTest (two fake players) |
| Pet ability applied on equip, removed on unequip and on logout | Mods GameTest |
| Quest from the catalogue completes on its trigger, once | Mods GameTest |
| `check-content` fails on a gated id, an unknown id, the Space Elevator, a missing `fr` text | Unit tests of the tool, fixtures |
| Boot with a broken kit file: server starts, entry skipped, warning logged | Mods GameTest |

## Migration

1. 008 work item 1 first: `users.money` to `BIGINT` and `money_ledger`. Test balances reset to 500
   (008 D3).
2. Delete the FTB Essentials kits and their nodes in Provisioning.
3. Remove shop keys from the shop and from 020's shop area; crates open with earned keys only.
4. The legendary crate loses `minecraft:elytra`, gains the Tiny Dragon egg.
5. No players yet: no path backfill. Testers pick a path at their next tour end, or from the path
   screen.

## Decisions

| # | Question | Answer |
|---|---|---|
| D1 | Who takes the payment? | **Stripe**, on the Arffornia website, with Stripe Checkout and webhooks. Not Tebex or another Minecraft webstore. Brian, 2026-12-08. See Payments with Stripe |
| D2 | Which Stripe mode? (was Q1) | **A. Stripe Managed Payments**: Stripe is the merchant of record and handles VAT, disputes and payment support. Least paperwork. Plain Stripe Payments + Stripe Tax stays the fallback if Stripe refuses the account. Brian, 2026-12-08. See Tax and the seller of record |
| D3 | Prices (was Q2) | **Accepted as proposed**: 5 € = 1,200 Arffs, 10 € = 2,600, 20 € = 5,600; spending cap 50 € per account per month; supporter pack 15 €, once. Start values, measured with 008's metrics. Brian, 2026-12-08 |
| D4 | Paths at launch (was Q3) | **All four**: Workshop, Arcane, Grower and Frontier. Brian, 2026-12-08 |

## Open questions

None. Q1 to Q3 were answered on 2026-12-08 and are D2 to D4.

## Work breakdown

Small PRs, in order. Effort: S under a day, M one to three days.

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | This spec and ADR 0018 | docs | Merged after Brian's answers | S |
| 2 | Money as `BIGINT` and `money_ledger` (008 item 1) | Website | Invariant test; all changes through one service | M |
| 3 | Wrench crafting recipe | Mods | Recipe in JEI; GameTest crafts it | S |
| 4 | Retire FTB Essentials kits and nodes | Provisioning | Kits and nodes gone; export check | S |
| 5 | Paths: tables, catalogue, XP and switch endpoints | Website | Feature tests above | M |
| 6 | `check-content` tool and the first kit and quest files | Website + Mods CI | Fails on the fixtures; runs in both CIs | M |
| 7 | Path state, path screen, tour-end path choice, quest evaluation and outbox | Mods | GameTests above; en/fr | M |
| 8 | `cosmetic` and `currency` reward types, level-up grants | Website + Mods | Level up delivers kit and toast once | M |
| 9 | Cosmetics catalogue, entitlements, loadout API | Website | Feature tests; public catalogue page | M |
| 10 | Equipped cosmetics attachment and sync; titles and name colours first | Mods | Two-client GameTest | M |
| 11 | Shop: buy and undo cosmetics with Arffs; public prices | Website | Ledger invariant under parallel buys | M |
| 12 | Market bin and earn endpoint | Mods + Website | Daily cap test | S |
| 13 | Stripe payments: Checkout Session, webhook, fulfilment, refunds and disputes, purchase history, terms of sale, monthly cap | Website + Provisioning (sops keys) | Signed-payload feature tests; a test-mode purchase, refund and dispute on staging; legal pages reviewed | M |
| 14 | Supporter pack | Website | Grants once; event grant path works | S |
| 15 | Crates: no shop keys, Tiny Dragon egg in the legendary crate, stage crates and stage keys to current members | Mods + Website | Loot tables pass `check-content`; feature test: offline member gets the key on login, a later joiner gets none | M |
| 16 | First pets with abilities (after the pets spec) | Mods | Ability GameTests; art per the pets spec | M |
