# Mod

**Repo:** [Arffornia_Mods](https://github.com/Arffornia/Arffornia_Mods) ·
**Stack:** NeoForge 21.1 for Minecraft 1.21.1, ModDevGradle, Java 21

The `arffornia` mod runs on the server and on clients. It adds the progression system that
balances a large modpack: a graph of **milestones** grouped into **stages**, in the spirit of
Satisfactory. Items "unlocked" by a milestone keep their normal crafting recipe, locked for players until
the milestone is reached (`arffornia:staged`). The Crafter was retired on 2026-12-09: a placed one loads
as a crafting table.

| Feature | What it does |
|---|---|
| Progression graph | Screen on `G`, target milestone in the HUD |
| Space Elevator | A rocket on its pad, one per team. See [below](#space-elevator) |
| Machines | Ten multiblocks with one shared framework. See [below](#machines) |
| Milestone lock | `arffornia:staged` wraps an original crafting recipe with a milestone gate |
| Shop rewards | `/arffornia shop claim_reward` delivers purchases from the website |
| Teams | FTB Teams membership synced to the website |
| JEI | Locked recipes shown with a padlock and the milestone to reach |
| Paths and quests | Four paths: Workshop, Arcane, Grower, Frontier. Each has a kit, quests and a title. Quests come from the website |
| Milestone gifts | Given once per team, for example a meteorite compass after *First automation* |
| Tutorials | `new_player` (tour), `first_steps`, `first_line` (a Smelter feeds an Assembler), `field_guide`. `Ctrl + U` opens the menu, `F8` says what to do now |
| Guide | In-game book in English and French, also rendered by the website at `/wiki` |
| Problem reports | `/bug <sentence>` or "Report a problem" in the pause menu. The server sends it to the website |

!!! note "Releases"
    The last release is [v1.1.0](https://github.com/Arffornia/Arffornia_Mods/releases/tag/v1.1.0) of 2026-12-28. The
    private beta does not use it: it follows the rolling `edge` pre-release, rebuilt on every merge to `main`.

## Space Elevator

| | |
|---|---|
| Start | Craft the kit and place it. It becomes the **launch post**. The quay is on the player's side, the rocket and its tower behind |
| Build | Three phases of stone and metal: quay and pad, tower, rocket. Deliveries open after the first one. The Noyau module opens after the last one |
| Deliver | By hand, or by pipe, hopper or belt through the open front of a **quay port**. A port takes only what the goal, the next build phase or the stage module still needs |
| Launch | The button in the post's screen. The milestone counts at that moment. One goal per flight |
| Flight | Pressing Launch opens the guided view for that player; others within 200 blocks are offered it, and `Ctrl + K` watches or leaves. Players of the same dimension within 1024 blocks see the rocket climb from afar, with a line saying where to look. The boosters and the ship come back and refuel. The next goal's items can wait on the quay meanwhile |
| Growth | Four levels that follow the team's stage. The site only grows upwards, and only where the space is free. Boosters come with stage 3 |

## Machines

Smelter, Assembler, Alloy Furnace, Tunnel Kiln, Settling Tank, Particle Injector, Spectrometer, Calorimeter,
Quantum Trap and Void Analyser. Recipes ship for the first three, and the Settling Tank works without one. The others
can be built, but no recipe runs in them yet. The guide lists only the machines that have something to do in the pack.

- **Machine sheet.** JEI's uses key, `U` by default, on the machine's controller item. It shows the structure in 3D
  and layer by layer, the materials to gather, the recipes and what to connect. The list can be pinned to the HUD.
- **Guided build.** Place the controller, then hold right click on it with an empty hand or a block of its plan. The
  blocks of the inventory go in one by one, lowest layer first.
- **Ports.** Items, fluids and energy, plus a firebox. Rotation needs Create. Gas needs Mekanism, and no recipe uses
  a gas yet ([spec 035](../specs/035-gas-port.md)).

## Talks to

- **Website API** (`https://arffornia.com/api`): public reads (profiles, progression,
  recipes) from server *and* clients; authenticated writes from the server with a service
  account (Sanctum token).
- **Rewards** come through the website API (`/api/rewards/*`, service account with
  `reward_service`). The mod has no database access.

## Develop

```bash
./gradlew build                 # ~8 min the first time
./gradlew runClient             # dev client
./gradlew runGameTestServer     # headless GameTests, also run in CI
make check
```

## Direction

- More machines on the framework of [spec 002](../specs/002-machine-framework.md). The next two are the Bell Vat and
  the Great Wheel Press of [spec 038](../specs/038-bell-and-great-wheel.md).
- A launch site made of modules the player places: [spec 036](../specs/036-modular-launch-site.md), proposed.
