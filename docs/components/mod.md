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
| Progression graph | screen on `G`, target milestone in the HUD |
| Space Elevator | 19x19 tower, 55 blocks high, raised in three phases; deliver the items, launch, complete the milestone |
| Milestone lock | `arffornia:staged` wraps an original crafting recipe with a milestone gate; recipe banning removes originals for machine-mode unlocks |
| Shop rewards | `/arffornia shop claim_reward` delivers purchases from the website |
| Teams | FTB Teams membership synced to the website |
| JEI | Locked recipes shown with a padlock and the milestone to reach |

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
./gradlew runGameTestServer     # headless tests (suite being added)
make check
```

## Direction

- Recipes as a generated datapack with a real recipe type ([ADR-0006](../decisions/0006-recipes-as-datapack.md)).
- A machine framework (slot layouts, side config, recipe processor) so new machines are data
  plus a model, then Immersive-Engineering-style multiblocks with a futuristic look.
- English and French lang files for every string.
