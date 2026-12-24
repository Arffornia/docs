# Decision log

Product and design decisions made by the owner. Append-only, newest first, one line per decision.
A decision that changes an earlier one says "supersedes <date> <short>", and the old row is marked "superseded".
Add a row in the same PR as the work that follows from the decision, or in a small docs PR when it comes from a chat.
ADRs stay for decisions that need rationale and alternatives.

Vocabulary: **stage** (global tier), **milestone** (unlockable part), **graph** (one per mod).

## Progression and stages

| Date | Decision | Source |
|---|---|---|
| 2026-12-23 | End prizes and early endgame items may be locked behind their milestone, for these items only: the flywheel, the flight tablet, the jetpack, the archmage spell book, the AE2 controller and the steam engine. An accepted exception to "lock only what builds machines" (2026-11-08) and "one item of its own mod per delivery" (2026-11-28). | owner, chat 2026-12-23 |
| 2026-12-23 | AE2 refuses to encode a pattern whose milestone is not done. Machines keep passing the lock (D8 of [spec 001](../specs/001-recipes-datapack.md) stays). Supersedes 2026-12-09 "AE2 pattern encoding stays free" and closes the review opened on 2026-12-18. | owner, chat 2026-12-23 |
| 2026-12-23 | The Assembler model of [Assets#35](https://github.com/Arffornia/Arffornia_Assets/pull/35), 5 x 2 x 4, is accepted and goes in the mod ([Mods#255](https://github.com/Arffornia/Arffornia_Mods/issues/255)). | owner, chat 2026-12-23 |
| 2026-12-23 | A visible casting line is wanted: molten metal poured into moulds on a Create belt, then cooled in water, oil or air for different parts. It comes after the first production line. A short sheet and an animation come first, no code before the owner approves them. | owner, chat 2026-12-23 |
| 2026-12-23 | Private demo: the order is pinned in `slice-2026-12.json`. Its names and texts live in that file, not in `milestone-names.json`, because the same key opens other items in the full tree. The Energy Acceptor, the Energy Cell and the Scribe's Table are never locked in the demo; the full tree does not change. | agent, under the owner's delegation of 2026-12-21, reversible ([docs#212](https://github.com/Arffornia/docs/issues/212)) |
| 2026-12-22 | Private demo: a team opens the next stage with 40 % of the milestones of stages 2 and 3 (5 of 12 each) and the stage module. Stage 1 stays at 80 %. Modules: 32 Seed Cores, 41 Relay Cores, 32 Matrix Cores. Target for a newcomer: first delivery 20 min after the Elevator is built. Replaces the 60 % recommended as D8 in the [playable slice plan](../exec-plans/active/playable-slice.md): at 60 %, a team that skips Ars Nouveau must do every other milestone of stage 3. | agent, per owner delegation of 2026-12-21, reversible ([demo journey](../game-design/demo/index.md)) |
| 2026-12-22 | Private demo, last rewards proposed: flight over the base for Ars Nouveau, a flywheel and a title for Create, the jetpack at stage 4. **Whether an end prize, the AE2 controller, the steam engine or the archmage book may be locked was not decided** at the time; accepted on 2026-12-23. | agent, per owner delegation of 2026-12-21, reversible ([demo journey](../game-design/demo/index.md)) |
| 2026-12-22 | Private demo, AE2: channels keep their normal rules. The Manifest Dock comes after the demo. | agent, per owner delegation of 2026-12-21, reversible ([demo journey](../game-design/demo/index.md)) |
| 2026-12-22 | Private demo: the two new machines of the playable slice, chemistry vessel and heavy press (D3, D7), are built after the demo. The base recipes of the common order run without them. Their concepts go on. | agent, per owner delegation of 2026-12-21, reversible ([demo journey](../game-design/demo/index.md)) |
| 2026-12-21 | The private demo has no date. It must have Create, AE2 and Ars Nouveau finished to the end, plus the interactions between mods, the onboarding and the events. | owner, chat 2026-12-21 |
| 2026-12-21 | Playable slice D2, tour mods: Mystical Agriculture keeps its two stage 2 milestones; Mekanism has none after the tour and stays optional. Amended 2026-12-22 by the [demo journey](../game-design/demo/index.md): one Mystical Agriculture milestone at stage 2, and *Ore, Tripled* of Mekanism at stage 3, which the module needs. | agent, under the owner's delegation of 2026-12-21, reversible ([playable-slice](../exec-plans/active/playable-slice.md)) |
| 2026-12-21 | Playable slice D4, stage 2 basics: the base recipes run in Arffornia machines and force no mod beyond the plan's base-route rule, in the full graph too. The Oritech and Industrial Foregoing recipes become alternatives. Publishing the full graph to production stays the owner's. | agent, under the owner's delegation of 2026-12-21, reversible ([playable-slice](../exec-plans/active/playable-slice.md)) |
| 2026-12-21 | Playable slice D5, test route: a reduced pack, the demo graph published on staging for the playtest, then the v6 graph restored. | agent, under the owner's delegation of 2026-12-21, reversible ([playable-slice](../exec-plans/active/playable-slice.md)) |
| 2026-12-18 | Automated crafts vs milestone locks (D8 of [spec 001](../specs/001-recipes-datapack.md)): the owner will reconsider. It stays open for now and D8 still applies. | owner, review page 2026-12-18 round 2 |
| 2026-12-17 | Unblock the playable slice: the stage 2-3 basic components get base routes in the Assembler from vanilla, Create, AE2, Mystical Agriculture and Arffornia items; their Oritech, Industrial Foregoing, PneumaticCraft and Just Dire Things recipes stay as spec 029 alternatives. `make slice-proof` proves the slice in CI. | owner, chat (via orchestrator, ~00:05) |
| 2026-12-16 | The first playable slice uses Create, AE2, Ars Nouveau and Farmer's Delight (draft spec [docs#183](https://github.com/Arffornia/docs/pull/183)). | owner, chat (via orchestrator, 'all good pour tes recommandations', ~18:45) |
| 2026-12-16 | Progression vision: a logical, tested (static completability proofs) and fun graph. Arffornia machines gate big milestones of mods. Alternative recipes, cheaper or using other resources, run in machines that draw on several mods (example: a mechanism-component machine needing Create rotation plus another mod's fluid), so players are rewarded, not overpowered, for using more mods, never forced. Few shared Arffornia machines make components for many mod categories; a machine's function fits what it makes. Show mod categories on the website and in the graph. A playable end-to-end slice on a few mods comes before breadth. How it fits 2026-12-09 (2) is settled by the row "An Arffornia machine never requires another mod's energy" of the same day (Machines and power). | owner, chat |
| 2026-12-15 | A1: spec 028 is a go. Implement the items, the Assembler and the keystone recipes; Mods#206, #207 and #208 follow from it. | owner, chat |
| 2026-12-09 | Power and locks principle. (1) Not electricity only: machines may run on FE, Create rotation, magic or other fluxes. (2) Never force another mod's flux: a machine that serves mod X never requires mod Y's power; Arffornia machines accept several sources or work on a neutral one. (3) Combining mods or energies gives an optional alternative recipe with better yield or power, never a requirement ([docs#152](https://github.com/Arffornia/docs/issues/152)). (4) Lock only what is interesting: energies and evolved machines. Never lock a basic path another mod already makes with coal or a hand tool, and never add an Arffornia coal machine just to gate it; avoid many tedious locks. Supersedes 2026-12-08 "Arffornia machines take FE only" and amends 2026-12-08 "Generic Arffornia machines take FE". | owner, chat |
| 2026-12-09 | Spec 028 Q4 under that principle: the firebox (vanilla fuel) is the neutral drive of the stage 1 Arffornia machines (Smelter, Alloy Furnace kilns, Assembler), the only Arffornia coal block and never a gate; FE and Create rotation are alternatives at the same position. Stage 1 locks 17 items (basin and infusion pedestal opened), 6 keystone recipes replaced (no 1k cell or housing replacement), 3 optional combo recipes. | agent, per owner principle ([spec 028](../specs/028-first-arffornia-materials.md)) |
| 2026-12-09 | The first base of Arffornia materials and machines may land at 6-7/10: it tests the concept and generates ideas, it is not the final version. | owner, chat (via orchestrator) |
| 2026-12-09 | The Assembler starts on coal (a firebox) and is upgraded with Create rotation later. It makes the parts of spec 028; they are not crafting-table recipes. Supersedes 2026-12-08 "Arffornia machines take FE only" for the Assembler, and 2026-12-08 "combined in a crafting table into parts" for the parts of spec 028. | owner, chat (via orchestrator) |
| 2026-12-09 | Keystones that the milestone lock cannot wrap (locked-recipes R4): an item is a keystone only if every original is a `minecraft:crafting` recipe with codec JSON. Iron Jetpacks (built in code, no JSON), the 5 IE blueprint parts and 3 Refined Storage items with a KubeJS cleaning recipe are not keystones; the Create crushing wheel keeps its stage 2 keystone role through a curated crafting-table recipe at its original id (`staged-equivalents.json`). | agent, per owner delegation ([locked-recipes](../exec-plans/active/locked-recipes.md)) |
| 2026-12-09 | Keystone recipes are replaced, not only locked: the original recipe is swapped for one using Arffornia items. Start with a small base of 10-15 Arffornia items telling a coherent technology story: no generic tier 1/2/3, real uncommon technologies, each the logical next step of the previous one. Add an Assembler machine. Validate end to end before deriving more. Until the items exist, locking the original recipe with `arffornia:staged` is the interim (locked-recipes R1 = c). | owner, chat |
| 2026-12-09 | "Keystones always craftable" means: players are locked until the milestone, and automated crafts pass the lock (locked-recipes R2 = a). The tutorial is the first stage. A small Create micro-milestone then unlocks the Water Wheel, whose recipe will use Arffornia items. Supersedes 2026-12-08 "Keystones such as the Water Wheel are always craftable". | owner, chat |
| 2026-12-09 | The progression snapshot carries the wrapped recipe body (locked-recipes R3 = a). | owner, chat |
| 2026-12-09 | Noyau N2/N7 conflict: keep both rules; Relay Core gains 1 crushed raw osmium (Create crushing wheels, stage 2 keystone), Matrix Core gains 1 osmium clump (Mekanism purification chamber, stage 3 keystone). Owner: Brian. | [docs#150](https://github.com/Arffornia/docs/pull/150) |
| 2026-12-09 | Craft grids of other mods (backpack, Refined Storage, AE2 terminal) respect the milestone lock. AE2 pattern encoding stays free (superseded 2026-12-23). | owner, chat |
| 2026-12-08 | Priority is a solid base first: tutorial, then stage 1 end to end (milestones, Space Elevator, Noyau module, first machines, rewards), validated in game by the owner, then derive many milestones. Max 5-6 active chantiers, all serving the base. Superseded 2026-12-09 for the cap only (5). | owner, chat |
| 2026-12-08 | Goal-cost tuning: the `first_power` cost is fine, quantities are tuned later. | owner, chat |
| 2026-12-08 | Automated crafts pass the milestone lock. Keystones such as the Water Wheel are always craftable. Superseded 2026-12-09 for the keystone part only (players are locked until the milestone). | owner, chat |
| 2026-12-08 | A `skip_if` condition counts as done. | owner, chat |
| 2026-11-30 | Achievement points: bronze 1, silver 3, gold 10, diamond 25. | owner, chat |
| 2026-11-29 | About a third of milestone names are funny or referential. Family-friendly only: no sexual, drug, alcohol, politics or religion references. | owner, chat |
| 2026-11-29 | Per mod, tags (tech, magic, farming, storage, logistics, ...) replace any tech/magic split. Used for balance and viewer filters. | owner, chat |
| 2026-11-29 | Stage 1 has about 6 hand-picked tutorial milestones, the only selectable ones. The whole graph stays visible with the rest dimmed. | owner, chat |
| 2026-11-29 | The 12 hand-made graphs are a comparison checklist, not a base. Generate everything, then compare per mod. | owner, chat |
| 2026-11-29 | Generated graph cap: 60 milestones for big mods, 40 for others, families as units. Accepted as is, tune after the first beta playtests. | [docs#85](https://github.com/Arffornia/docs/issues/85) |
| 2026-11-28 | Generator rules: stage sizes follow a bell curve (about 12/24/28/28/26/24/20/16/12/10/8), tunable. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-28 | Module counts are fixed, never scaled by team size. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-28 | Cost grows about 2.3x per stage, from 3,000 mod items at stage 1 to about 12M at stage 11. Quantities follow what each mod can realistically produce. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-28 | A magic branch exists from stage 2. The generator proposes the magic mods. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-28 | A milestone's delivery is 1-2 Arffornia basics plus 1 intermediate of its own mod. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-28 | Never break a mod's own mechanics. Mods that do not fit go in a register, not forced. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-28 | Pacing: curve 1.5/4/7/5/8/10/7/10/12/8/14 h (about 86 h), hand work 50/30/15/5 %, AFK cap 72 h per module, slow sources only as catalysts. Every milestone has a reason, varied mechanics, peaks and relief. | [docs#81](https://github.com/Arffornia/docs/issues/81) |
| 2026-11-23 | A milestone completes only by selecting it and delivering its items to the Space Elevator. No obtain or craft detection. | [ADR-0017](0017-milestones-complete-in-the-space-elevator.md) |
| 2026-11-08 | The progression graph is generated from the pack's recipes and proven completable. | [docs#28](https://github.com/Arffornia/docs/issues/28) |
| 2026-11-08 | Gate only keystone items that build other mods' machines, never what those machines produce. No currency or shop in the gating. Never unlock a whole mod: each mod is split into milestones on global stages. | owner, chat |
| 2026-11-08 | No points system for progression. Stages cost specific Arffornia items made by Arffornia assembly chains that take inputs from several mods. | owner, chat |
| 2026-11-08 | Keep the terms stage, milestone, graph. | owner, chat |
| 2026-11-08 | Machines belong to the progression they were placed for. | owner, chat |

## Machines and power

| Date | Decision | Source |
|---|---|---|
| 2026-12-24 | Electric voltages follow Immersive Engineering: machines ask for a higher or lower voltage, with transformers. | owner, review 2026-12-24 |
| 2026-12-24 | Gas port: if Minecraft mods share a universal gas standard, as they share RF for energy, use it and code the port. If not, the block is placed in game without a function and says it is in development when placed and on right click. | owner, review 2026-12-24 |
| 2026-12-23 | Machine lineages follow the stages: a later machine descends from an earlier one. Never upgrade cards. The proposed lineage tree is not decided. | owner, chat 2026-12-23 |
| 2026-12-21 | Spec 029 D2, D3, D5 to D13 follow their written recommendation: gain bands 1.15 to 1.5 for one extra mod and 1.5 to 2.0 for two or more, capped at 2.0 in raw cost per output; no speed or energy discount; chain gain error above 4.0; breadth saving 10 to 40 %; base recipes may take inputs from mods open at their stage; recipe mode Auto by default; machine badges, a Routes panel and 11 display categories on the graph; Ars Nouveau Source drive only after the slice; the spec is split in 029a (slice) and 029b. | agent, under the owner's delegation of 2026-12-21 (decide at about 80% confidence), reversible ([spec 029](../specs/029-cross-mod-alternatives.md)) |
| 2026-12-21 | Playable slice D3, new machines: two, a chemistry vessel and a heavy press. No Ars Nouveau Source drive for now. | agent, under the owner's delegation of 2026-12-21, reversible ([playable-slice](../exec-plans/active/playable-slice.md)) |
| 2026-12-21 | Playable slice D7, processes: the chemistry vessel is a closed steam digester with an open-pan mode; the heavy press is a horizontal toggle press. The look of both stays open and is picked on images by the owner. | agent, under the owner's delegation of 2026-12-21, reversible ([playable-slice](../exec-plans/active/playable-slice.md)) |
| 2026-12-16 | An Arffornia machine never requires another mod's energy in its base recipe; it may in an alternative recipe. Amends 2026-12-09 "Power and locks principle" (2) and 2026-12-08 "Create power for Create content": a machine that makes Create components no longer requires Create rotation in its base recipe (spec 029 D1, [docs#185](https://github.com/Arffornia/docs/pull/185); machine catalogue [docs#184](https://github.com/Arffornia/docs/pull/184)). | owner, chat (via orchestrator, 'all good pour tes recommandations', ~18:45) |
| 2026-12-16 | Alternative recipes are visible to all players from the start, not hidden for discovery ([docs#185](https://github.com/Arffornia/docs/pull/185)). | owner, chat (via orchestrator, 'all good pour tes recommandations', ~18:45) |
| 2026-12-16 | Assembler: concept C3 stays as the base. It may be widened for a longer line with several items in flight, and the item on the line is the real item of the current recipe (the owner asked for it). Amends 2026-12-16 "Assembler (spec 028): concept C3" (six stations). | owner, chat (via orchestrator, 'all good pour tes recommandations', ~18:45) |
| 2026-12-16 | (superseded) Machine screens: direction C "Schéma vanilla" is chosen: vanilla grey GUI frame, an animated process diagram of the machine in the middle, input left, output right, side status tabs. Mockups in Arffornia_Assets `ingame-ui-mockup/machines-v2/`. Reverses the earlier rule that machine GUIs use ArfKit and site colours. | owner, chat |
| 2026-12-16 | Assembler (spec 028): concept C3 "walking beam" is chosen. Six stations in a left-to-right line, two beams lift the part, advance one step and set it down. The round-2 process sheet is accepted: load, brick hearth with coal firebox, cam-lifted tilt hammer on anvil, lever press with closed magazine for the cold part, tar and wax pots, output chute. Next is Blockbench modelling, no new concept round. A1 was too complex and too tall. | owner, chat |
| 2026-12-16 | Assembler: all six round-1 directions are rejected. The design starts from function: a process sheet with stations, real-world logic and a visible mechanical transfer between them, no magic. Low silhouette, nothing busy on top. The rotary idea is liked (A2, L1 carousel). Spec 028 transport follows the process sheet once the owner picks it. | owner, chat |
| 2026-12-16 | (superseded) Machine GUIs: v1 was too simple. Use the vanilla GUI frame like other mods, with side tabs and an animated process diagram in the centre that shows the steps. | owner, chat |
| 2026-12-16 | Standing rule: no conveyor belts in tier-1 machines. | owner, chat |
| 2026-12-09 | Smelter: one targeted pass, then merge. Idle and working differ by colour and visible flames on every side. Textures follow the Refinery approach and palette. The smoke is like the launcher and website Smelter animation. The owner judges the result in game. | owner, chat |
| 2026-12-09 | Retire the Crafter now, without breaking any craft. Supersedes locked-recipes R4 "keep machine mode while the Crafter exists", and supersedes 2026-12-08 "The Crafter Block is likely retired". | owner, chat |
| 2026-12-09 | Arffornia machines belong to a team (D9). Another team cannot use them, build with them, launch them or contribute to them. Item gifts between teams are not controlled. | owner, chat |
| 2026-12-08 | Arffornia components come from machines or from the vanilla crafting table. Machines (smelter, alloy furnace) make Arffornia metals, combined in a crafting table into parts. Partly superseded 2026-12-09: the parts of spec 028 come from the Assembler. | owner, chat |
| 2026-12-08 | The Crafter Block is likely retired. No special workbench. A giant crafting table is a maybe-later. Superseded 2026-12-09 for the Crafter only (retired now). | owner, chat |
| 2026-12-08 | Never replace pack machines such as the Mekanism 5x5 smelter. Gate them: their recipes require Arffornia components, available by stage. Supersedes parts of spec 026. | owner, chat |
| 2026-12-08 | Arffornia machines take FE only, never Create rotation directly. Create rotation goes through a converter block. Superseded 2026-12-09 (power and locks principle). | owner, chat |
| 2026-12-08 | Several energy types may be plugged into machines. No mod is forced on everyone. A machine needs Create power only when it makes components for Create content, same for magic. Generic Arffornia machines take FE. Amended 2026-12-09: generic Arffornia machines take several sources or a neutral one. | owner, chat |
| 2026-12-08 | Many big machines, tech and magic, appear at many points of the graph. Each makes components for later milestones. | owner, chat |
| 2026-12-08 | No buff over vanilla. The base smelter equals a vanilla furnace. N linked units equal N furnaces: N times the speed and N times the consumption. No speed or energy upgrades for now. | owner, chat |
| 2026-12-08 | JEI shows the machine a recipe needs. The graph shows it only if it stays readable. | owner, chat |
| 2026-12-08 | The wrench has a simple recipe. | owner, chat |
| 2026-12-08 | Build 3-4 early machines first to test how the graph reads and to ground the tutorial. | owner, chat |
| 2026-11-29 | Accelerator (spec 022): Oritech's modular accelerator is a vague reference. Combining kilns enables alloys and more output, not speed. | owner, chat |
| 2026-11-29 | Accelerator rings up to 8x8 chunks, robust to unloaded chunks and block breaks. About 10-12 detectors scaling with the ring. | owner, chat |
| 2026-11-29 | A misaligned beam breaks the first nearby block, within a bounded range. Several accelerators are allowed. | owner, chat |
| 2026-11-29 | Heliostat field yes, with weather effects and a cap per receiver. | owner, chat |
| 2026-11-29 | Every scalable multiblock has caps, so it never gets broken. | owner, chat |
| 2026-11-08 | Wrench multiblocks, fixed and variable, with hologram plus guide. | owner, chat |
| 2026-11-08 | Rewards come through a typed API. Recipes come from a mod-side datapack with hot reload. | owner, chat |

## Space Elevator

| Date | Decision | Source |
|---|---|---|
| 2026-12-24 | Rocket return and reassembly: the booster manoeuvre must look physically believable, without odd spinning, and the whole reassembly is visible with no jump, including the boosters joining the body. | owner, review 2026-12-24 |
| 2026-12-24 | The current rocket sounds will do for now. Real, more immersive sounds come later. | owner, review 2026-12-24 |
| 2026-12-23 | The Space Elevator becomes a reusable rocket: fill, ignition, lift-off, boosters and ship coming back, then the next cycle, with lights and personalisation. It replaces the tower look. Supersedes 2026-12-08 "Look picked: r8 A3" and 2026-12-08 "a very tall pylon". The rocket's shape and the pad base stay open. | owner, chat 2026-12-23 |
| 2026-12-23 | Launch rule: the launch plays in the world for the team and the players nearby, never for the whole server, with a short chat message and the achievements. The harder goals and real stage openings get a bigger show. The animated camera can be skipped, left or rejoined at any time while the launch goes on. A bigger rocket and other animations come with progression. | owner, chat 2026-12-23 |
| 2026-12-23 | Rocket flight: a tower arm catches the ship and the boosters in flight and puts them back, engines relight higher and earlier, boosters refuel only after the body is back, a timeline replaces the large texts at the top of the screen, and the pit washing and gas venting are cut or strongly shortened because they are too long. | owner, chat 2026-12-23 |
| 2026-12-23 | Elevator screen, redone from scratch: a mix of the dock and scale model concepts, happening in the world as much as possible, with the real world behind and the website and launcher style. It shows what a goal unlocks and the items already delivered, and the old stock screen is no longer shown. Upgrading the rocket adds installations left and right with new inputs, and the inputs on the dock are the real ports for pipes. Supersedes 2026-12-17 "Space Elevator screen: concept 1 Portrait", rejected as not in the art direction and not impressive. | owner, chat 2026-12-23 |
| 2026-12-19 | Elevator console: the smooth launch lever swing (22.5 to -25 degrees in 0.5 s, 0.5 s hold, eased return) is validated as is ([Assets#34](https://github.com/Arffornia/Arffornia_Assets/issues/34), [Mods#239](https://github.com/Arffornia/Arffornia_Mods/issues/239)). | owner, review page 2026-12-19 round 4 |
| 2026-12-19 | Elevator console: c3 is validated as the model. The lever base is dark grey. At launch the lever animation is a smooth swing, done through a dedicated renderer ([Assets#34](https://github.com/Arffornia/Arffornia_Assets/issues/34), [Mods#239](https://github.com/Arffornia/Arffornia_Mods/issues/239)). | owner, review page 2026-12-19 round 3 |
| 2026-12-18 | Elevator console: option 2, the c3 concept exactly, including the orange pad. This overrides the ~15% orange guideline for this block. The lever is tilted as in the earlier desk version ([Assets#34](https://github.com/Arffornia/Arffornia_Assets/issues/34), [Mods#239](https://github.com/Arffornia/Arffornia_Mods/issues/239)). Supersedes 2026-12-18 "option 3, the c3 lectern". | owner, review page 2026-12-18 round 2 |
| 2026-12-18 | Elevator console: option 3, the c3 lectern ([Assets#34](https://github.com/Arffornia/Arffornia_Assets/issues/34), [Mods#239](https://github.com/Arffornia/Arffornia_Mods/issues/239)). Superseded the same evening by option 2 (round 2). | owner, review page 2026-12-18 |
| 2026-12-16 | Space Elevator detail pass: option 2, leg detail on the outer faces ([Assets#29](https://github.com/Arffornia/Arffornia_Assets/issues/29)). The Blockbench model is rendered in game (Mods#227). | owner, chat |
| 2026-12-15 | Space Elevator costs stay as they are after the resize to 19x19x55 (Mods#217), not scaled with size. The first build of a tier-1 structure must stay affordable, so a cost out of proportion to its size is fine, as with the Factory. Costs still follow a logic (iron, then copper, then redstone) and stay reachable. Total: 32 iron blocks, 16 copper blocks, 320 stone bricks, 64 smooth stone, 32 glass, 1 redstone block. Refines the 2026-12-08 row "Proportional to its size". Later-tier upgrade as a quest is an undecided idea: [docs#160](https://github.com/Arffornia/docs/issues/160). | owner, chat |
| 2026-12-15 | Idea, not decided: upgrading the Space Elevator at later tiers could be a quest or milestone with higher costs. Manual or automatic on tier unlock is open ([docs#160](https://github.com/Arffornia/docs/issues/160)). | owner, chat |
| 2026-12-09 | Model pass: the mast is about a third taller. The current ring count is kept, spread over the new length. Accent rings at regular intervals mark the larger sections so the mast is not ultra-regular. Then textures. Small details come later. | owner, chat |
| 2026-12-09 | If the Blockbench model's P2 shape (from the r8 A3 look) fails its last allowed review loop, the orchestrator picks the option the evaluator scored best and continues. The other options go on the status page so the owner can switch. | owner, chat |
| 2026-12-08 | (superseded) Look picked: r8 A3 (white and graphite lattice mast, purple rings, 3-leg tripod, purple injection bay) for stage 1. Later stages add floating illuminated rings. Rings light bottom to top. Launch animation. Supersedes 2026-12-08 stone and metal look (r6 rejected). | owner, chat |
| 2026-12-08 | Deliveries open after the foundation (G2 = A). | owner, chat |
| 2026-12-08 | (superseded) The look follows the machines' art direction (futuristic, Satisfactory-like): a very tall pylon with a medium-wide 3-leg base, items injected at the base and sent up on launch, beautiful animations. | owner, chat |
| 2026-12-08 | Cost is about 1-2 h of early farming and mining, with no time target. Proportional to its size. Careful with diamonds, which alone can take about 1 h. | owner, chat |
| 2026-12-08 | A very big, very tall Satisfactory-like machine visible from far. One of the first blocks, needed as soon as you plan the next stage. Placement preview shows the footprint. Supersedes 025 compact 3x3. | owner, chat |
| 2026-12-08 | The tutorial never gifts the Space Elevator. | owner, chat |
| 2026-11-29 | The Space Elevator and Builder block are relics of the first mod versions. Agents may redesign their recipes and features, or remove them. | owner, chat |
| 2026-11-29 | The Space Elevator is not in the tutorial kit. It is craftable at a crafting table. | owner, chat |
| 2026-11-29 | Stage progress and Space Elevator deliveries are two different things, shown in the graph screen header, never permanently in the HUD. | owner, chat |

## Tutorial and onboarding

| Date | Decision | Source |
|---|---|---|
| 2026-12-24 | Guide: the sheet concept, in the website and launcher art direction, very high quality with very good features. | owner, review 2026-12-24 |
| 2026-12-23 | Help for beginners: the proposed direction is accepted, and its screens are prepared as images. No temporary version. | owner, chat 2026-12-23 |
| 2026-12-18 | Tutorial rewards may include materials used in the tutorial, as a smoother transition. Nothing after the tutorial may require it: a player who skips it must still be able to do everything, for example the Space Elevator delivery, only with more effort. | owner, review page 2026-12-18 |
| 2026-12-15 | A6: keep the tutorial lock on the Create hand crank. | owner, chat |
| 2026-12-15 | In-game UI: welcome direction A. No full-caps small labels, no glow or lighting effects on in-game UI panels, and one "Revoir l'accueil" entry point (Mods#223). | owner, chat |
| 2026-12-08 | Add "previous step" and "restart from the beginning" to the tutorial. | owner, chat |
| 2026-12-08 | Add a guidance trail (glowing particles or ground marks) to each target block. | owner, chat |
| 2026-12-08 | Add a captioned tutorial preview cinematic of the key blocks, replayable with the one existing replay key. | owner, chat |
| 2026-12-08 | Cinematics must not use an invisibility potion on the player. | owner, chat |
| 2026-12-08 | End-of-tutorial gifts are allowed (wrench, achievements, role XP), except the elevator. | owner, chat |
| 2026-12-08 | The graph (G) shows an arrow toward the target milestone when it is off screen. | owner, chat |
| 2026-11-29 | Optional tutorial system (spec 023): private plot, several players at once, no real milestones completed by the tour. | [docs#99](https://github.com/Arffornia/docs/issues/99) |
| 2026-11-29 | Tutorial reward is a badge plus a daily key. Welcome card with 4 buttons. Telemetry kept 90 days. Base tutorial only for now. | [docs#99](https://github.com/Arffornia/docs/issues/99) |
| 2026-11-29 | Language switching must work everywhere, the mod included. | owner, chat |
| 2026-11-29 | Keep the server MOTD on the title screen, translated per player. | owner, chat |
| 2026-11-30 | The tester invite flow is dropped. Testers come from a Discord announcement. Crash reports only: launcher dialog to website to Discord webhook. | [docs#65](https://github.com/Arffornia/docs/issues/65) |

## Roles, teams and kits

| Date | Decision | Source |
|---|---|---|
| 2026-12-23 | Login streak: it is not paused, it keeps resetting. | owner, chat 2026-12-23 |
| 2026-12-22 | Private demo: no fighting between players inside claimed land. | agent, per owner delegation of 2026-12-21, reversible ([demo journey](../game-design/demo/index.md)) |
| 2026-12-16 | Daily orders (spec 030 D1): 3 a day, 2 from the active path and 1 open; missed orders are kept up to one week (21); 1 reroll a day; no streak ([spec 030](../specs/030-daily-orders-and-live-events.md)). | owner, chat (via orchestrator, "pour les quêtes, ça me va, je suis tes recommandations", 2026-12-16 ~23:30) |
| 2026-12-16 | Level 5 pacing (spec 030 D2): keep 3,000 path XP for level 5; daily orders fill the gap. Add one late quest to the Grower path ([spec 030](../specs/030-daily-orders-and-live-events.md)). | owner, chat (via orchestrator, "pour les quêtes, ça me va, je suis tes recommandations", 2026-12-16 ~23:30) |
| 2026-12-16 | Order and event rewards (spec 030 D3): 30 path XP and 20 Arffs per order, to the order's path. Events give no crate keys; keys keep their other sources (login streak, votes, stage completion, achievements outside events). Amends spec 024 D3 for event winners: `arffornia:champion` loses its legendary key ([spec 030](../specs/030-daily-orders-and-live-events.md)). | owner, chat (via orchestrator, "pour les quêtes, ça me va, je suis tes recommandations", 2026-12-16 ~23:30) |
| 2026-12-16 | Team contracts (spec 030 D4): weekly, with tiers; Bronze has no deadline, Silver and Gold stay open until the next contract is offered the Monday after Bronze. Paid to members present when the contract opened who added at least 5 % of Bronze ([spec 030](../specs/030-daily-orders-and-live-events.md)). | owner, chat (via orchestrator, "pour les quêtes, ça me va, je suis tes recommandations", 2026-12-16 ~23:30) |
| 2026-12-16 | Competitive events (spec 030 D5): contests by vote, cosmetic-only prizes, a participation badge for every entrant. No ranking on resources or speed ([spec 030](../specs/030-daily-orders-and-live-events.md)). | owner, chat (via orchestrator, "pour les quêtes, ça me va, je suis tes recommandations", 2026-12-16 ~23:30) |
| 2026-12-16 | AI in events (spec 030 D6): AI is used only when preparing an event (lore, riddles, puzzles, layouts) and its output is reviewed before release. No live AI talking to players in season 1 ([spec 030](../specs/030-daily-orders-and-live-events.md)). | owner, chat (via orchestrator, "pour les quêtes, ça me va, je suis tes recommandations", 2026-12-16 ~23:30) |
| 2026-12-15 | A5: rely on FTB Chunks claims against break-and-rebuild of another team's machine. No dedicated protection unless it brings real value, and mind lag (Mods#210 stays later). | owner, chat |
| 2026-12-08 | Teams are plain FTB Teams: members and maybe a team admin. Per-team limits are allowed, such as 1 Space Elevator or 1 particle accelerator per team. | owner, chat |
| 2026-12-08 | Roles are per player, not per team, and there is no team charter. A player progresses along a path (apprentice mage, mage, ...; or tech). Side quests level the path and unlock cosmetics, kits and achievements. | owner, chat |
| 2026-12-08 | A player can switch path with a cooldown, for example daily. | owner, chat |
| 2026-12-08 | Role perks are light conveniences, never OP. Role names are free but coherent. No company-like posts, no Station Guide crown, no Hangar loadouts. | owner, chat |
| 2026-12-08 | 4 paths at launch. | owner, chat |
| 2026-12-08 | Kits come per role path level and per supporter rank. Pet eggs from pet mods are allowed in crates. | owner, chat |
| 2026-12-08 | Kits and graph are never validated at server start. At most a CI or tool check. | owner, chat |
| 2026-12-08 | At the end of a stage, every current team member gets a crate key. Offline members get it at next login. Later joiners get nothing retroactive. Supersedes 2026-12-08 returning-player and per-stage kits (dropped). | owner, chat |

## Cosmetics, pets, economy and payments

| Date | Decision | Source |
|---|---|---|
| 2026-12-18 | Winter Lights badges are kept as they are in prod, for later reuse (possibly a February launch) and for testing. | owner, review page 2026-12-18 |
| 2026-12-17 | Spec 008 D3 = (a): the website migration `2026_12_08_000001_create_money_ledger` may reset every production balance to the starting amount (500) when v0.4.6 ships. Production has no real players yet, only the owner's tests. A `pg_dump` is taken first. | owner, chat (via orchestrator, ~01:00: "Pour la DB de prod, il n'y a aucun problème. De toute façon, il n'y a pas d'autre joueur que moi qui ai testé la chose... La DB de prod, il n'y a pas encore de joueurs, donc c'est pas réellement une DB de prod.") |
| 2026-12-16 | Pets: the puff sparrow is approved after the fix (dark bar under the beak and dark eye rings removed), "ok moineau" (Assets#25). | owner, chat |
| 2026-12-16 | Pets: the robot fox is approved. The puff sparrow is approved once the dark bar under the beak and the dark rings around the eyes are removed; the owner read them as an unhappy, almost scary face. | owner, chat |
| 2026-12-09 | Fox pet: head D (flat Minecraft-fox face) picked out of four variants. Sparrow pet: the shape is kept as is ("almost perfect"). | owner, 3D viewer |
| 2026-12-09 | Pets (fox, sparrow): agents own the models end to end through the code-written GeckoLib pipeline. The owner does not model by hand. The 2026-12-08 note "silhouette drawn by Brian in Blockbench" was a misunderstanding and is superseded. Fox feedback: the head is too big, and too flat and square on top. | owner, chat |
| 2026-12-08 | Cosmetics and pets follow the same phased standard as machines: Blockbench files, physics checks per phase. | owner, chat |
| 2026-12-08 | Pet and cosmetic quality bar: at least the level of reference cosmetic and pet mods (detail, colour variety, texture density), not above, to protect the lag budget. | owner, chat |
| 2026-12-08 | Fox pet silhouette is hand-drawn by the owner in Blockbench, P1 only. Other pets follow the same standard. Superseded 2026-12-09: a misunderstanding, agents model the pets. | owner, chat |
| 2026-12-08 | No Mekanism Robit. Build our own pet pipeline. Pets have small abilities matching their animal (speed, jump, no fall damage), never OP. | owner, chat |
| 2026-12-08 | Cosmetic ownership lives in the website database, not LuckPerms. | owner, chat |
| 2026-12-08 | Emotes come from an existing mod, not made by us. | owner, chat |
| 2026-12-08 | Cosmetics are earnable for free by heavy farming or luck rewards. The shop sells the same points you can farm. Supporters get a few exclusives (role cosmetics, a kit, stylish pets), also given at events. | [ADR-0018](0018-sell-cosmetic-currency-only.md) |
| 2026-12-08 | A working shop in the beta is fine. Prices validated. | owner, chat |
| 2026-12-08 | Payment provider is Stripe, not Tebex, using Managed Payments for the least paperwork. | owner, chat |
| 2026-11-29 | Achievements and badges (spec 024): shown in game (chat announcement, firework, Achievements tab) and on the website profile. The list is managed on the site. | [docs#98](https://github.com/Arffornia/docs/issues/98) |
| 2026-11-29 | There is an achievement score. The achievements board is the 5th podium board and a slide of the home top-3 carousel. | [docs#98](https://github.com/Arffornia/docs/issues/98) |

## Website and launcher

| Date | Decision | Source |
|---|---|---|
| 2026-12-24 | Title menu: the hexagon tiles of today's menu stay, redone in the website and launcher art direction with much higher quality. The five other concepts are rejected. The version is not picked yet. | owner, review 2026-12-24 |
| 2026-12-24 | The new assembly line animation makes an ordinary resource, not rocket parts, and replaces the old one everywhere: mod loading screen, GitHub page, launcher, website and documentation (asked on 2026-12-23). | owner, review 2026-12-24 |
| 2026-12-23 | No Discord video of the rocket until it can be filmed in Minecraft, to show the real thing. | owner, chat 2026-12-23 |
| 2026-12-18 | Progression page: no rework. [Website#285](https://github.com/Arffornia/Arffornia_Website/issues/285) is put on hold and the current graph is kept. The owner only wants to see the Arffornia machines in the graph, meaning which machine is needed at which stage, if feasible. A list of candidate additions is on the status page for him to pick from. | owner, review page 2026-12-18 round 2 |
| 2026-12-18 | The Winter Lights 2026 event is not run. No launch date is set; the official launch is possibly February 2027. Quality over speed: no deadline pressure, no events to fill the gap. | owner, chat |
| 2026-12-16 | "Roadmap" and "Chantiers" leave the docs top menu ([docs#182](https://github.com/Arffornia/docs/pull/182), [docs#186](https://github.com/Arffornia/docs/pull/186)). | owner, chat (via orchestrator, 'all good pour tes recommandations', ~18:45) |
| 2026-12-06 | Launcher background captions: option D (museum plaque per background). UI sounds dropped. | owner, chat |
| 2026-12-06 | The launcher Stages page is native, reusing the website progression-graph code. No embedded web page. | owner, chat |
| 2026-12-05 | Launcher follows the website's art direction: big gradient title with Play, animated background, same buttons, scroll reveals that replay each time. Pixel-style icons, one top bar row, language and theme in settings. Supersedes 2026-12-05 Atelier direction. | owner, chat |
| 2026-12-05 | Launcher mockup v8 validated, go for the real rework. Settings: RAM dropdown (6 GB recommended), "keep launcher open while playing" on by default, background slideshow on by default. | owner, chat |
| 2026-12-05 | When the owner picks a mockup and lists changes, edit that exact source with minimal diffs, no redesign. | owner, chat |
| 2026-12-05 | Launcher shows little technical info for non-technical players: no PC specs, latency or mod count. Profiles only in settings. | owner, chat |
| 2026-11-29 | Site redesign: direction 6 approved. Hexagonal or chamfered shapes, no pill shapes. Isometric pixel-art icons. 3D skins or heads on leaderboards. | owner, chat |
| 2026-11-29 | Home: featured mods row, full searchable list on its own /mods page, podium carousel (milestones, score, longest streak). Tone is a chill server, no hype copy. | owner, chat |
| 2026-11-30 | French copy uses tutoiement everywhere. Scroll reveals replay each time a section returns into view. | owner, chat |
| 2026-11-30 | The rotating game-phrase line is removed from the website home. In-game MOTD stays. | owner, chat |
| 2026-11-23 | One implementation only: no fallback or duplicate screens while there are no players. WebGUI ships to everyone via Provisioning. | owner, chat |
| 2026-11-21 | In-game graph, wiki, shop and news are web (WebGUI). Machine GUIs, HUD and title screen stay native. Prototype default is 30 fps. | [docs#44](https://github.com/Arffornia/docs/issues/44) |
| 2026-11-21 | Graph viewer follows the site theme. Ctrl+K command palette. Hover highlights upstream and downstream. Never mix curved and orthogonal link routing. | owner, chat |
| 2026-11-08 | Progression UI stays a graph, not a list or kanban. Item icons are real 3D inventory renders. Node click opens a detail panel. | owner, chat |

## Ops and platform

| Date | Decision | Source |
|---|---|---|
| 2026-12-23 | The owner alone decides when the closed beta opens. Until then the owner is the tester, as too many problems remain. | owner, chat 2026-12-23 |
| 2026-12-23 | The proposal of a kept world for the private beta evenings is refused: only the production world is kept, other worlds are temporary. | owner, chat 2026-12-23 |
| 2026-12-23 | The archived repository of the old website stays public. | owner, chat 2026-12-23 |
| 2026-12-23 | The macOS check may be skipped when no runner is available for it. | owner, chat 2026-12-23 |
| 2026-12-23 | Review budget: at most 4 review agents for one change. High-risk changes get 2 or 3 finders, one verifier and one round; other changes get one reviewer; prototypes, concept pages and catalogue text get no code review. Reason: reviews used 48 % of a usage window. | agent, under the owner's delegation of 2026-12-21, reversible, after the owner asked where the quota went |
| 2026-12-18 | Perf spec 032 D1, rule (b): a formed machine runs while its master chunk ticks. Parts in unloaded chunks are trusted through the cached structure. Ports in unloaded chunks are paused ([docs#196](https://github.com/Arffornia/docs/pull/196)). | owner, review page 2026-12-18 |
| 2026-12-18 | Perf spec 032 D2: performance budgets are set on a simulated mid-range PC and a simulated low-end PC. The owner's RTX 5080 is used only to catch regressions. To start, a game instance limited in CPU, GPU and RAM on the owner's workstation serves as the lab. The homelab iGPU is not set up yet. Check on other real PCs later ([docs#196](https://github.com/Arffornia/docs/pull/196)). | owner, review page 2026-12-18 |
| 2026-12-18 | docs PRs: #183 and #175 merged as they are. #187, #185, #184 and #194 are to be reworked. Assets#31 closed. | owner, review page 2026-12-18 |
| 2026-12-16 | Nights: agents use the full usage window, decide when confident and log the choice for Brian's morning review, and park only what needs his eye. Quality over time, aiming at the state of the art. By day, keep usage light. | owner, chat |
| 2026-12-15 | Admin account reset: staging and test slot only, behind a config flag (Mods#221). | owner, chat |
| 2026-12-15 | Staging: agents may deploy to staging without asking. Production stays the owner's. | owner, chat |
| 2026-12-09 | The Station is tested on the playtest slot, not on production (D1). Answers the open question on placing the station. | owner, chat |
| 2026-12-09 | Homelab memory (infra#198): not now (D8). | owner, chat |
| 2026-12-09 | Production (arcane) is unused for now. Agents may stop its Minecraft Java process, keeping the saves, to free RAM for a second test slot during tests. Amends 2026-12-08 production rule for this one action. Production stays otherwise the owner's. | owner, chat |
| 2026-12-09 | In-game owner tests are batched into one larger patch test with detailed steps (slot, actions, what to check), not many small ones. | owner, chat |
| 2026-12-09 | When the agreed deliverables of a work session are done, agents continue board 4 top-down (Smelter machine, generated graph, rewards tested in game) with at most 5 items in progress. Supersedes 2026-12-08 "max 5-6 active chantiers". | owner, chat |
| 2026-12-08 | Agent automations (weekly brief, harness and review feedback) run at the start of a work session when due, never on timers: the PC is often off and some weeks have no work. | owner, chat |
| 2026-12-08 | Agents may merge their own PR after green CI and an `/arffornia:review` stamp. Tags, releases and production changes stay the owner's; infra is never merged by agents (main syncs to production). Amends ADR 0008. | owner, chat (2026-11-07, confirmed 2026-11-28) |
| 2026-12-08 | The station is not placed on prod until the owner validates the model. A staging or test server is needed first. | owner, chat |
| 2026-11-30 | The launcher has no code signing for the closed beta (decided 2026-11-28). Proxy API stays pinned to Velocity 3.4.0, the prod version. | owner, chat |
| 2026-11-29 | The generated graph is imported and published to staging by the agent, by a secure non-browser means if needed. | owner, chat |

## Art direction

| Date | Decision | Source |
|---|---|---|
| 2026-12-24 | Assembly line animation: the ordinary resource it makes is the steel gear (iron, steel, gears, crates). Completes the 2026-12-24 row under "Website and launcher"; see [spec 007](../specs/007-loading-and-title-screen.md), round 5. | agent, under the owner's delegation of 2026-12-21, reversible |
| 2026-12-24 | Machine brick texture: the current one is too simple. It needs more detail and relief. Amends 2026-12-23 "brick reference". | owner, review 2026-12-24 |
| 2026-12-24 | Floating labels: the plate concept, showing the remaining blocks per type or another really useful number. | owner, review 2026-12-24 |
| 2026-12-24 | Ports and controllers: the display window version of the controller. The Assembler piston is in 3D. The energy socket takes a size between the old and new ones, with no lightning on the sides of the front face and no arrows on the other sides. Valve and gauge are good concepts that need more detail. | owner, review 2026-12-24 |
| 2026-12-23 | Chemistry vessel: the "bell" model. Heavy press: the "great wheel" model. Every energy needs a visible source, here the steam piping. Closes the look left open on 2026-12-21 (D7). | owner, chat 2026-12-23 |
| 2026-12-23 | Smelter screen: accepted once the points from the in-game visit are fixed ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/pull/250)). | owner, chat 2026-12-23 |
| 2026-12-23 | All machines share a kit of common parts (inputs, outputs, chimneys, bricks), each part validated once. Machine inputs and outputs use the art direction of the hand-placed blocks. A few variants are kept for diversity. | owner, chat 2026-12-23 |
| 2026-12-23 | Brick reference for all machines: the Assembler chimney brick, several colours, not too detailed, no black dots or noise. A black brick is black on every face. | owner, chat 2026-12-23 |
| 2026-12-23 | The team star effect is set aside: almost frightening and with no clear use. The rocket leaving far away is enough. | owner, chat 2026-12-23 |
| 2026-12-22 | Hand-placed machine blocks (casings, ports, controllers): direction A, the metal frame, is the base, rated 5 to 6 out of 10, not to be merged as is. Corrections asked: no big arrows; what a block does and which way must be easy to read, for example blue for an input and orange for an output; structure blocks more metallic; less uniform, richer and prettier textures and models. | owner, voice message (via orchestrator) |
| 2026-12-22 | The round 3 look of the ten hand-placed machine blocks (casing, item, fluid, energy and rotation ports, firebox, Smelter and Assembler controllers) is accepted and goes in the mod: "ça a l'air plutôt bien, je te laisse mettre in-game". Look: Arffornia_Assets#38. Blue is an input, orange an output. | owner, evening (via orchestrator) |
| 2026-12-22 | On these blocks, flames, rollers and drip stand still while the machine is idle, and on a block that is not part of a machine. The front of a port is only its look: a port works from the same sides as before and a structure accepts it turned any way. | orchestrator, under the owner's delegation of 2026-12-21, reversible |
| 2026-12-19 | Smelter GUI arrival, after the owner's in-game test: shorten to about 0.6 s, draw the GUI frame earlier during the dive, and the machine in the world must never disappear during the animation. Amends the 0.85 s arrival ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). | owner, in-game test 2026-12-19 |
| 2026-12-19 | Smelter GUI arrival animation (dive from the player's view, then ignition, 0.85 s) is accepted as is ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). | owner, review page 2026-12-19 round 3 |
| 2026-12-19 | Smelter screen card layout (mockup A) is a good base. The owner will test it in game before final sign-off ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). | owner, review page 2026-12-19 round 3 |
| 2026-12-19 | Smelter screen: short card labels yes. The numbers view is removed. The French name "Bain" is kept for the molten bath. No pixel font ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). | owner, review page 2026-12-19 round 3 |
| 2026-12-19 | Assembler becomes 5 x 2 x 4, one block taller, so the straight chimneys rise about one block above the roof. The extra height goes to the stacks only. The owner followed the recommendation after the 4 px stacks scored 5/10. Supersedes 2026-12-19 "thinner stacks, 4 px" ([Assets#35](https://github.com/Arffornia/Arffornia_Assets/issues/35)). | owner, chat after review page 2026-12-19 round 4 |
| 2026-12-19 | Assembler: the straight stacks become thinner, 4 px instead of 6, so they read taller than wide above the roof (option A). Rejected: lowering the roof by 2 px, keeping as is ([Assets#35](https://github.com/Arffornia/Arffornia_Assets/issues/35)). | owner, review page 2026-12-19 round 4 |
| 2026-12-19 | Assembler v5: direction accepted with a targeted readability pass. Elbowed chimneys are replaced by straight stacks going through the roof, with no 90-degree elbows ([Assets#35](https://github.com/Arffornia/Arffornia_Assets/issues/35)). | owner, review page 2026-12-19 round 3 |
| 2026-12-18 | Smelter GUI arrival: a mix of fly-in and ignition. Frame 0 matches the player's own view of the clicked block, then the camera turns to the GUI pose while the kiln ignites ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). | owner, review page 2026-12-18 round 2 |
| 2026-12-18 | Smelter GUI panel: the current panel around the model is rejected as empty and unstructured. It is to be redesigned in the website and launcher art direction, with a header, a slot grid and a structured status area ([Mods#250](https://github.com/Arffornia/Arffornia_Mods/issues/250)). | owner, review page 2026-12-18 round 2 |
| 2026-12-18 | Assembler v4: the owner likes the faired direction and chose option A, one more pass. The fairing applies to the upper part only, held by pillars or frames and never by full opaque walls. Animations must be visible from every side. Side faces need relief; a flat top is fine ([Assets#35](https://github.com/Arffornia/Arffornia_Assets/issues/35)). | owner, review page 2026-12-18 round 2 |
| 2026-12-18 | Smelter GUI: the interior model ([Assets#36](https://github.com/Arffornia/Arffornia_Assets/issues/36)) is accepted as a first pass. The shell-opening animation on GUI open is rejected. It is replaced by an "arrival" animation that is more standard but very impressive; 3 options are coming. The menu must have every classic machine-menu feature. The owner will test in game before giving more feedback. | owner, review page 2026-12-18 |
| 2026-12-18 | Machine screens: the vanilla-frame screens ([Mods#240](https://github.com/Arffornia/Arffornia_Mods/issues/240), closed) are deprecated. Machine GUIs use 3D "open machine" models, or another 3D presentation when a machine cannot sensibly be opened (for example the particle accelerator). Roll-out to other machines waits until the Smelter version is fully validated. | owner, review page 2026-12-18 |
| 2026-12-17 | Machine screens: the "open machine" concept is the base: the machine's real model, cut open, is the screen's centre, next to the vanilla slots. Brian wants an opening animation and animations inside the screen, and asked about the FPS cost; a throwaway spike measured about 0.06 ms CPU per frame for the cutaway viewport ([Mods#244](https://github.com/Arffornia/Arffornia_Mods/pull/244), not merged). How it combines with the A + B row below is not stated. | owner, chat (via orchestrator, 2026-12-17 morning: "très très très bonne base") |
| 2026-12-17 | Machine screens adopt the open-machine cutaway paradigm, Smelter first; opening duration decided in game. Quote: "Yes, let's do the animated Smelter in the game, it suits me. The opening animation seems really too short: 0.3 s, you don't have time to see it; on the GIF it looks almost instant. It must be fairly fast, but find a good compromise between slow enough to be visual and stylish and fast enough to be practical. Maybe it's only the preview; we'll decide for real in game." | owner, chat |
| 2026-12-17 | Each machine has two models: an exterior-only world model (no interior, element count kept low for lag) and a separate screen model with the interior, part locators and the opening animation, loaded only by its screen. | owner, chat |
| 2026-12-17 | Machine screens: direction A "vanilla schematic" (drawn process window as the hero) with direction B's glass tank gauge. The letters A, B, C are those of the game screens page, not the superseded 2026-12-16 "direction C Schéma vanilla" ([docs#190](https://github.com/Arffornia/docs/pull/190), [game screens](../design/game-screens.md)). | owner, chat (via orchestrator, 2026-12-17) |
| 2026-12-17 | (superseded) Space Elevator screen: concept 1 "Portrait" (the tower full height in a sky window) with concept 2's numbered ladder of the stage's milestones, one numbered stop per milestone of the stage (6 in the mockup) ([docs#190](https://github.com/Arffornia/docs/pull/190)). | owner, chat (via orchestrator, 2026-12-17) |
| 2026-12-16 | Machine and space elevator screens ([Mods#240](https://github.com/Arffornia/Arffornia_Mods/pull/240) and the elevator screens) are rejected as too cheap (owner rated 2-5/10). A new art direction based on a state-of-the-art review of mod GUIs is being made. Mods#240 is on hold. Supersedes 2026-12-16 "Machine screens: direction C" and "Machine GUIs: v1 was too simple" until the new direction lands; those rows are marked superseded. | owner, chat (via orchestrator, 'all good pour tes recommandations', ~18:45) |
| 2026-12-16 | Item icons: set I1 is chosen. | owner, chat |
| 2026-12-16 | Standing rule: no glow or lighting effects in visuals (models, textures, icons, renders). Extends the 2026-12-15 rule for in-game UI panels. | owner, chat |
| 2026-12-08 | Spawn: the current model is too weak and the capsule idea is kept for later. The owner searches for an open-source spawn. | owner, chat |
| 2026-11-08 | Machines: process visible and readable from outside, power from separate generator blocks, mechanics proven by deterministic checks, explicit ports per role, footprint variety. A machine shows the mods it consumes. | owner, chat |
| 2026-11-07 | Quality bar: Oritech, Create or Immersive Engineering level with multiblocks and real animations. "Middle" is not enough. | owner, chat |

## Open questions

| Question | Context |
|---|---|
| Resolved 2026-12-09: place the current station on the playtest slot (ADR 0016, test.arffornia.com:25566) so stage crates can be tested? | On 2026-12-09 the owner said yes to placing it on arcane, but the agent's question called arcane a test server; arcane is production and the 2026-12-08 row keeps the station off prod, so that yes is withdrawn. The playtest slot is the test server to use. Resolved: the owner decided the Station is tested on the playtest slot, not on production (D1). |
| Which spawn to use? | The owner is searching. |
| Machine screens: add direction B's nameplate, and C's "ready" stamp on the elevator? | Open after the 2026-12-17 pick; recommendation in [game screens](../design/game-screens.md): no nameplate on machine screens, possible for the elevator stock and goal titles; no stamp, the full green bars, the green Launch frame and the ready caption already say it. |
| Machine screens: does the "open machine" (2026-12-17) replace the A + B pick of the same day, or keep its slots and tank widget around the cut-open model? | Both rows are dated 2026-12-17; [game screens](../design/game-screens.md) had dropped rendering a model in the GUI. Mods#240 builds A + B; Mods#244 is the open-machine cost spike. |
| Show previews of the custom in-game screens in the website and launcher art direction? | Owner ask, 2026-12-17. Open: which screens, and where (website guide pages, launcher news). See [game screens](../design/game-screens.md). |
| Resolved 2026-12-09: fox pet silhouette, then the sparrow, in Blockbench at P1. | Resolved: agents own the pet models end to end, the owner does not model by hand. |
| Stripe account with Managed Payments, terms of sale, and when to create the micro-enterprise. | Needed before regular sales. |
