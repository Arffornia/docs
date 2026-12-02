# Chapter H: legacy and rework candidates

Audited on origin/main as of 2026-12-02 (`git fetch` failed offline for some repos, `gh` worked; commits on origin/main were read as last fetched, newest 2026-12-02 for Website, Mods, docs, keycloak). Nothing was changed.

Caveat on dates: nearly every file shows a last-touched date of 2026-11-28 to 2026-11-30 because of repo-wide passes (lint, i18n, formatting). So "age" below uses the date a file was ADDED plus its commit count, not last-modified. Line counts are on origin/main.

## 1. Age map per repo

### Arffornia_Mods (NeoForge, 210 commits, 2025-07-15 to 2026-12-02, 265 main Java files, about 27k main lines, about 14k test lines, 61 test files, 16 gametest files)
Strong, recently rebuilt: machine framework (`machine/`, `MachineScreen` 95 lines), multiblocks (`multiblock/`, added 2026-11-28/29), achievements (2026-11-30), crates (2026-11-22), progression snapshot model (`progression/`, 2026-11-09 to 11-22), rewards (`shop/RewardHandler` rewritten 2026-11-28 with spec 020, ledger, planner, stash), title screen, ArchitectureTest.

Old kernel, added July/August 2025 and still the shape of the first mod versions:
- `block/entity/SpaceElevatorBlockEntity.java` 299 lines, 17 commits, added 2025-08-06. 70-slot `ItemStackHandler`, hand-written anonymous `IItemHandler` (insert-only), random firework in the block entity, milestone details cached from the HTTP DTO (`ArfforniaApiDtos.MilestoneDetails`).
- `block/spaceelevator/SpaceElevator.java` 210, `SpaceElevatorPartBlock` 128, `screen/SpaceElevatorMenu` 163, `client/screen/SpaceElevatorScreen` 121 (a 176x166 PNG blit, `textures/gui/space_elevator_gui.png`, plain vanilla `Button`).
- `block/crafterblock/*` (CrafterBlock 142, CrafterPartBlock 127), `client/screen/CrafterScreen.java` 314 lines, added 2025-08-09, own `AbstractContainerScreen` with PNG textures (`crafter_gui.png`, hard-coded colours 0x404040, 4210752). It does not use `MachineScreen`, which draws panel, slots and gauge with `graphics.fill` and tokens. So two GUI generations coexist.
- `api/service/ArfforniaApiService.java` 380 lines, 39 commits, added 2025-07-20. Singleton god client: player data, progression state, model fetch, events, graph, news, milestones, team sync, playtime, embed token, plus admin calls (`addUnlockToMilestone`, `setMilestoneRequirements`, `moveMilestoneItem`). Newer code already follows a better pattern (`RewardsClient`/`HttpRewardsClient`, `HttpAchievementsClient`, `ProgressionBackend` interface + `InMemoryProgressionBackend`).
- `command/management/AddUnlockCommand` 252 lines (2025-09-27), `SetRequirementsCommand`, `MoveItemCommand`, `AddMilestoneCommand`, `RemoveMilestoneCommand`, `ListMilestonesCommand`: in-game admin commands that POST to the old website graph endpoints (`/milestones/{id}/add-unlock-from-game`, `set-requirements`, `/milestone-items/move`). These duplicate what the web progression editor (spec 019) does.
- Shop: the `shop/` package is NOT legacy any more (rewards rebuilt 2026-11-21/28). Only `command/shop/ShopCommand` (16 lines) and `ShopConfig` (30) are from 2025-07.
- Smells in new code: `ArfTitleScreen` 645 lines (one class, added 11-28), `Achievements.java` 553 lines (catalogue as code), `ArfforniaGameTests` 836 lines. No TODO/FIXME in `src/main`.

### Arffornia_Website (Laravel 13, PHP 8.5, 508 commits, 2024-04-07 to 2026-12-02, 1701 tracked files of which 763 are `public/progression-fixture`)
Tests: 97 files under `tests/` (80 Feature), 25 Playwright specs in `e2e/`, vitest on `resources/js/test`, phpstan/larastan. Deps are current (Laravel 13, vite 8, TS 6, phpunit 13).
Recently reworked: `app/Progression/*`, `app/Achievements/*`, `app/Rewards/*`, wiki, crash reports, `resources/js/*.ts`, `public/css/tokens.css`, direction 6 home.

Old kernel (added April 2024 and still there):
- `app/Http/Controllers/StagesController.php` 905 lines, 41 commits, 62 mentions of Stage. 35 methods: graph CRUD, stage CRUD, milestone CRUD, link CRUD, unlock CRUD, requirement CRUD, import/export, "FromGame" endpoints, two page loaders. About 25 `/api` routes in `routes/api.php` (lines 34-36, 74-103, 166-170) still point at it.
- `public/js/stages.js` 2007 lines (plain JS, canvas editor), `public/css/pages/stages.css` 837, `resources/views/pages/stages.blade.php` 274, `StagesService` 175, `StagesRepository` 165 (last real change 2025-08).
- `/stages` is already redirected to `/progression` when `config('progression.viewer')` is `fixture` or `api`. The config default is `off` (`config/progression.php:10`), and the controller comment says "production keeps the old page until then". So legacy is the production default today. Tests `StagesRedirectTest`, `PlayerStagesPageTest` keep it alive.
- `UserController.php` 391 lines, 52 commits (most touched file). Mixes profile views, Microsoft OAuth callback, three token endpoints, rankings, online flag, leaderboard.
- Controller/Service/Repository trio from 2024 for User, Home, News, Vote, ShopItems, AdminPanel, Launcher, Stages, Team (10 repositories, mostly thin pass-throughs) next to the newer domain folders `app/Progression`, `app/Achievements`, `app/Rewards` that do not use repositories. Open issue Website#81 "Extract HasRoles trait, API Resources and FormRequests; split StagesController" (P3, L).
- Shop and money: `ShopItemsService` 190 lines (2024-10-27), `ShopItemsController`, `ShopController`, `UserSale`, `ShopItem`, `pages/shop.blade.php` 152, `shop.css`. `users.money` is created as `$table->float("money")` (`0001_20_20_000020_create_users_table.php:25`), cast as float. Only writes in `app/`: initial value from `config('shop.starting_money')` (500, `UserRepository.php:86`) and the purchase decrement (`ShopItemsService.php:137`). No code path earns money. Routes typo `shop/bestSallers`. Purchases now enqueue typed rewards (`PendingReward`, `LegacyCommandConverter`), so the shop sits on top of the new rewards system with a dead-end currency. Issues: #55 (starting money decision), #108 (parked real-money coins), `docs#33` rewards and engagement initiative.
- Old plain-JS in `public/js`: `mod_icons.js` 12, `skin-viewer.js` 10, `stages.js` 2007, versus TS in `resources/js` (including a second `skinviewer.js` 19 lines).
- Repo hygiene on origin/main: `arff_test` is a committed SQLite database (163,840 bytes, root), `sync_textures.sh` at root, `public/css/pages/progression-stats.css` 1144 lines, `resources/views/admin/progression_stats.blade.php` 344 lines. (The local checkout also has untracked `gemini_context.txt`, `revert.sh`, `to_llm.sh`, `TODO.md`, `_ide_helper*.php`: not on origin, ignore.)
- `database/seeders/DatabaseSeeder.php` 362 lines, 24 commits (2024-04-07).

### Arffornia_Launcher_V.5.2 (Electron 45 + Vue, v0.1.16, 236 commits, 2024-07-20 to 2026-11-30, 201 files)
Hardened recently (ipcValidation, netRetry, packSync, crashReport, splash engine 1496 lines added 2026-11-23, channel, 39 test files, depcruise, smoke and e2e). Front-end is the oldest part:
- `src/renderer/src/pages/Home.vue` 346 lines, 42 commits since 2024-07-20; `Settings.vue` 318 (23 commits); `Podium.vue` 289; `MainLayout.vue` 192 (28 commits); `Highlight.vue` 240; `PlayerCard.vue` 141.
- Shaders feature (added 2026-07-26): `Shaders.vue` 520, `ShaderModal.vue` 499, `ShaderCard.vue` 329, `shaderStore.js` 289, `shaderManager.js` 225. About 1700 lines, the biggest renderer feature, with 56 hard-coded hex colours across 3 files and Modrinth calls in the renderer (`modrinthApi.js`).
- Dead Electron-Vite template CSS: `assets/main.css` (163 lines, untouched since 2024-07-20, defines `.creator`, `.text`, `.tip`, `wavy-lines.svg` background), `assets/electron.svg`, `wavy-lines.svg`. No import found of `main.css` (grep on origin/main only matches itself).
- Hard-coded `#rrggbb` values in 15 renderer files (about 120 occurrences), no token file. Assets in `resources/img/icon/` are raster PNGs of mixed styles (the settings icon is `settings/labour-day.png`, a label-day emoji; `fire/hype-fire.png`, `mail/email_icon.png`).
- `.dependency-cruiser-known-violations.json` 326 lines, 9 baselined violations. `electron-builder.yml` unused, no appId (#48).
- Tests: main-process well covered (`minecraftManager.test.js` 588 lines, `packSync.test.js` 390); renderer only `stores.test.js`, `crashReportModal.test.js`, `networkUi.test.js`. No page or component tests. E2E smoke exists (`test/e2e/smoke.spec.cjs` 152 lines), #46 asks for more.
- Open: #89 rework front-end (spec first, 3 directions, shared tokens with the Keycloak DA), #49 pin mod list manifest, #48, #46, #37 code signing.

### Arffornia_Proxy (Velocity plugin, 35 commits, 2025-10-12 to 2026-11-29, 49 files)
Small and mostly new: MOTD service (2026-10-31, 202 lines + 157 test), vote queue/dispatcher (2026-11-28), `ApiService` 197 lines (2025-10-12, 3 commits) with its own `HttpClient` plumbing (same job as the mod's `ApiHttp` 275 lines, written separately). Tests present for MOTD, votes, ApiService (about 15 test files). Only 1 open issue: #1 rotate the service-account secret (listed as P0 before beta in docs#62). Not a rework target, only a duplicated-HTTP smell.

### Nexus_Mods (npm `@arffornia/nexus_mods` 1.2.0, 118 commits, 2024-08-11 to 2026-11-29, 61 files)
`src/NexusMods.ts` 315 lines (24 commits), `GithubReleasesAPI.ts` 231 (2025-07), `fileUtils.ts` 227, `ModFile.ts` 132. Hardened 2026-10-29 (HttpClient, fileSafety, httpResilience, 9 unit test files, live tests split, CI + security workflows). Launcher also pulls three sibling repos not cloned here: Nexus_Java (^1.0.5), Nexus_Logger (^1.0.3), Nexus_Saver (^1.0.2), each its own repo and npm package, all consumed (as far as I can see) only by the launcher and config-updater. Open: #18 CurseForge endpoint `api.curse.tools` (third party) vs official API, #17 url mod source for preview bundles. `externalFiles/storage/dir1/test2`, `test.a` are sample files committed on main. Unverified: contents of the other three Nexus repos.

### Arffornia_Provisioning (299 commits, 2025-04-26 to 2026-11-30, 784 files, about 24.9 MB tracked)
- `config/server` (378 files) and `config/launcher` (360 files): 355 relative paths exist in both (`storage/kubejs`, `defaultconfigs`, `mods`), byte-identical per issue #25 (P3, M).
- KubeJS legacy: 15 scripts in `config/server/storage/kubejs/server_scripts` added 2025-08-31 in one commit and never touched (n=1 each): `02_mod_specific/15_ftb_colors.js` 1893 lines, `04_extreme_reactors.js` 243, `01_tags.js` 176, `13_create.js` 148, `18_rftools.js` 124, `recipe_removals.js` 120, plus ae2, refined storage, integrated dynamics, xycraft, stellaris, railcraft, twilight forest. Plus about 300 datapack JSONs (railcraft 181, stellaris 48, create 24, oritech 19). This is the pre-progression way to gate and rewrite recipes. It predates the recipe pack (`RecipePackUpdater`), the machine recipes and the generated graph.
- `modList.json` (about 490 entries) and `modList.lock.json` are current. `tsconfig.json/` appears as a directory name in the tree listing (odd, verify).
- Tests: 6 jest files (configConsistency, modLock, secrets, i18n, defaults, updater).

### infra (675 commits, 2024-12-18 to 2026-11-30, 440 files)
253 of the 440 files were touched in 2026-11, so the repo is actively groomed. Oldest still-unchanged: `k8s/config/metallb`, `postgres`, `postgres-operator`, `vault-secrets-operator`, `csi-driver-smb` (2025-01 to 2025-06). Contains unrelated homelab apps next to Arffornia: plex (6 files), immich (9), nextcloud (6), photo-ai (8), ollama, adminer, gitlab (8). Arffornia: `k8s/config/arffornia` 86 files, including two old server overlays `server/overlays/arcane` (2025-04) and `overlays/nexus` (2025-04/09), `bluemap-web`. No issues on the repo (it is not under Arffornia/infra; `Arffornia/ops` has #7 to #16 for the test slot). Unverified: whether the arcane and nexus overlays are still deployed.

### keycloak-theme-arffornia (67 commits, 2026-03-29 to 2026-12-02)
Young. `src/tokens.css` is an exact copy of Website `public/css/tokens.css` (diff empty, 85 lines each). `login.maquette.webm` and `login.night.webm` committed in `assets/da`. Open: #22 Storybook + Playwright. Nothing to rework beyond sharing tokens.

### docs (133 commits, 2026-10-29 to 2026-12-02)
New, 331 files. Not a rework target. Evidence of rework intent: docs#32 initiative "UI framework and shared visual identity", docs#16 chantier C4 "Website: build, security hardening and tests", docs#17 C5 launcher, docs#62 P0 before beta, docs#69 graph generated from pack recipes.

## 2. Features that no longer fit the direction
- Old `/stages` page and editor: replaced by progression viewer (spec 018) and editor (spec 019) but still the production default.
- Milestone gate via Space Elevator is now the only path (memory: milestone single path), yet the Elevator is the least modern block (PNG GUI, 70-slot handler, random firework, HTTP DTO in the block entity).
- Shop currency with no income (money float, 500 start) while rewards, crates, achievements, daily streak and badges grew around it.
- KubeJS recipe rewriting, per-mod, from August 2025, against a direction of generated graph and pack recipes.
- Admin in-game commands that edit the graph over legacy endpoints.
- Launcher visual identity (Home, Podium, Settings, Shaders, PNG icons) against Direction 6 and the Keycloak DA.

## 3. Candidates (impact / effort / risk, 1 to 5)

### C1. Retire the legacy Stages stack and fold the "from game" endpoints into the editor
- Repo: Arffornia_Website (+ Mods commands).
- Wrong today: 905-line controller, 2007-line JS, 837 lines CSS, about 25 API routes, plus Service/Repository, all still served by default because `PROGRESSION_VIEWER` defaults to `off`. Duplicate of the new `DraftEditor` (442 lines) and viewer. Every security pass (C4) must cover both.
- Great: viewer on in prod, `/stages` becomes a permanent redirect, `StagesController`, `stages.js`, `stages.css`, `StagesService/Repository` deleted, `Stage` and `Milestone` writes only through `DraftWriter`/`DraftEditor`. Issue #81 reduced to the remaining controllers.
- Impact 4, effort 3, risk 3 (prod data migration, the mod commands in C4 depend on it).
- Beta: helps and nearly blocks it: fewer write endpoints before opening to testers, and removes a stale admin tool that can corrupt the snapshot model.

### C2. Space Elevator and Crafter onto the machine framework and the Direction 6 GUI
- Repo: Arffornia_Mods.
- Wrong today: kernel from 2025-08 (299 + 210 + 128 + 163 + 121 lines for the Elevator, 314 for CrafterScreen), PNG-based screens while `MachineScreen` is 95 lines of tokenised fills, block entity holds a DTO and fires fireworks itself. Space Elevator is the only milestone path, so it is the first thing every player touches.
- Great: Elevator as a multiblock (CuboidShape or LinkedUnitsShape, wrench hologram) with a `MachineScreen`-style GUI, requirement list with icons and progress, a delivery effect owned by a client event, state through `ProgressionModel` instead of a cached HTTP DTO. Crafter screen merged into `MachineScreen` with recipe selector as a widget.
- Impact 5, effort 4, risk 3 (gametests exist: `TargetMilestoneGameTests`, `CuboidMultiblockGameTests`).
- Beta: helps strongly, it is the first-hour experience (docs#99 tutorial depends on it).

### C3. Launcher front-end rework (issue #89), starting with tokens and cleanup
- Repo: Arffornia_Launcher_V.5.2 (+ keycloak, website for tokens).
- Wrong today: template leftovers (`main.css`, `wavy-lines.svg`, `electron.svg`), 120 hard-coded hex colours in 15 files, mixed PNG icons (a `labour-day.png` for settings), Home.vue 346 lines with 42 commits, Shaders feature 1700 lines styled apart, no component tests, `tokens.css` copied in two repos and absent in the third.
- Great: one tokens package (Website/Keycloak/Launcher), hand-written components, SVG icons, Home, Settings, Shaders, Podium redone page by page with before/after screenshots, animations paused while the game runs, component tests per page.
- Impact 4, effort 4, risk 2 (main process out of scope).
- Beta: helps (first impression, the launcher is the entry point), does not block. Needs Brian's audit marks first (#89 step 1).

### C4. Admin command and API-client cleanup in the mod
- Repo: Arffornia_Mods.
- Wrong today: `ArfforniaApiService` 380 lines singleton mixing player, progression, news, admin and token concerns; 6 admin commands (AddUnlock 252) post to legacy endpoints; two HTTP stacks (`ApiHttp`, plus the Proxy's own).
- Great: per-domain clients behind interfaces like `RewardsClient`; delete commands superseded by the web editor; one small shared HTTP pattern documented for Proxy.
- Impact 3, effort 3, risk 2.
- Beta: helps (less surface, easier gametests), not blocking. Do after C1.

### C5. Shop and money economy: decide, then rework or remove
- Repo: Arffornia_Website (+ Mods rewards).
- Wrong today: `float` money, only a 500 starting grant and a decrement, no income, shop built in 2024-10 (`ShopItemsService` 190 lines), route typo `bestSallers`, `LegacyCommandConverter` still shipped, issues #55 and #108 open, no decision on real money.
- Great: either (a) coins earned through playtime, votes, achievements and daily streak, stored as integer with a ledger like `RewardClaimLedger`, shop items as typed rewards and crates, or (b) shop removed for beta, rewards only via crates and achievements.
- Impact 4, effort 4 (a) or 2 (b), risk 3 (pricing, abuse).
- Beta: not blocking if hidden; decision needed from Brian (docs#33).

### C6. Website domain layer consolidation (UserController, repositories, FormRequests)
- Repo: Arffornia_Website. This is issue #81.
- Wrong today: `UserController` 391 lines and 52 commits mixing profile, MS auth, three token flows, rankings; thin repositories; inline `$request->validate` calls; two code styles side by side.
- Great: `Auth/` controllers (MS OAuth, tokens), `ProfileController`, FormRequests, API Resources, repositories dropped where they only wrap Eloquent, same layout as `app/Progression`.
- Impact 3, effort 4, risk 3. Beta: neither. Do after C1 so StagesController is not split and then deleted.

### C7. Kill the KubeJS legacy layer or port it to the recipe pack
- Repo: Arffornia_Provisioning (with docs#69 generated graph).
- Wrong today: 15 untouched scripts (ftb_colors 1893 lines, extreme_reactors, create, rftools, ae2 cables, refined_storage, railcraft...) and about 300 datapack JSONs (railcraft 181, stellaris 48) hand-written in 2025-08, duplicated in launcher and server trees. They fight the generated graph and recipe pack (recipe_removals, additions).
- Great: an inventory of what each script does, then replaced by pack-recipe generation or deleted; the generated graph "proven completable" (docs#69) is the only source of truth for recipe gating.
- Impact 4, effort 4, risk 4 (a wrong removal breaks progression, no tests on KubeJS).
- Beta: blocks parts of docs#69 and #70. High risk, schedule early.

### C8. Deduplicate launcher and server trees in Provisioning (#25)
- Repo: Arffornia_Provisioning.
- Wrong today: 355 identical paths, about 25 MB repo, 6 jest tests, double review on any change, drift guaranteed.
- Great: `config/shared/` plus per-kind overlay merged by `generateIndexes.ts`; index.json unchanged.
- Impact 3, effort 3, risk 2. Beta: helps. Do after C7 so you deduplicate less.

### C9. Launcher renderer test net and architecture baseline
- Repo: Arffornia_Launcher_V.5.2 (#46, #48).
- Wrong today: only 3 renderer test files; 9 baselined dep-cruiser violations; unused `electron-builder.yml`; `minecraftManager.js` 361 lines (38 commits) and Home.vue (42 commits) are the hot spots.
- Great: component tests for Home, Settings, Shaders, Podium before C3; baseline at zero; Playwright-Electron smoke with security assertions.
- Impact 3, effort 3, risk 1. Beta: helps (and safeguards C3). Do first.

### C10. Shared design tokens across Website, Keycloak, Launcher, Mod
- Repo: new small package or the `Arffornia_Assets` repo; consumers Website, keycloak-theme, Launcher.
- Wrong today: `tokens.css` copied byte for byte in Website and Keycloak; Launcher has none; Mod GUI uses its own constants (PANEL, SLOT in `MachineScreen`).
- Great: one generated tokens file (CSS and Java constants), versioned, linted for drift. Matches docs#32.
- Impact 3, effort 2, risk 1. Beta: helps, and is the first step of C3.

### C11. Website hygiene and old-frontend leftovers
- Repo: Arffornia_Website.
- Wrong today: committed SQLite `arff_test` at root, `sync_textures.sh`, plain JS in `public/js` (`mod_icons.js`, `skin-viewer.js` vs `resources/js/skinviewer.js`), `progression-stats.css` 1144 lines, `DatabaseSeeder` 362 lines, route typo `bestSallers`, `_ide_helper*` generation scripts.
- Great: remove, gitignore, move to TS/Vite, split the stats CSS by component.
- Impact 2, effort 1, risk 1. Beta: neither. Cheap polish pass, safe agent task.

### C12. Nexus libraries: consolidate and fix the CurseForge supply chain
- Repo: Nexus_Mods, Nexus_Java, Nexus_Saver, Nexus_Logger (not all audited).
- Wrong today: four repos, four npm packages, loose `^1.0.x` ranges in the launcher, all consumed by one app; `api.curse.tools` third-party dependency (#18); sample files committed under `externalFiles/storage`; `NexusMods.ts` 315 lines.
- Great: one monorepo (or fold the small ones into the launcher), the official CurseForge API or the Modrinth-only pack, exact pins, same CI as today.
- Impact 3, effort 3, risk 2. Beta: #18 supply-chain item helps (docs#22 D2); the consolidation does not.

### C13. infra: separate Arffornia from homelab apps and prune old overlays
- Repo: infra.
- Wrong today: plex, immich, nextcloud, photo-ai, ollama, gitlab next to the Arffornia stack in `k8s/config`; server overlays `arcane` and `nexus` from 2025-04 and `bluemap-web` possibly retired; new test and playtest slots arriving (ops#13 to #16).
- Great: `k8s/config/arffornia` only holds prod, test and playtest slots, other apps in a `homelab/` tree or their own repo, dead overlays removed after checking ArgoCD.
- Impact 2, effort 2, risk 3 (deleting a live overlay). Beta: neither.

### C14. Split the biggest recent mod files
- Repo: Arffornia_Mods.
- Wrong today: `ArfTitleScreen` 645 lines, `Achievements.java` 553 (catalogue in code), `ArfforniaGameTests` 836. Not legacy, but they will turn into the next legacy.
- Great: title screen split into layout, input, scene; achievements as data (json datagen) with a schema check; gametests by feature.
- Impact 2, effort 2, risk 1. Beta: neither.

## 4. Suggested order
1. C9 and C10 (cheap, unlock the rest), C11 in parallel.
2. C1, then C4 and C6.
3. C2 (biggest player-facing gain) while C7 and C8 run in Provisioning.
4. C3 once tokens and tests exist (Brian's audit marks needed).
5. C5 after Brian decides money. C12, C13, C14 as filler.

## 5. Not verified
Other three Nexus repos, Arffornia_Assets, Arffornia_Playtest, minecraft-oauth, Arffornia_Bootstrap, whether infra overlays are still deployed, the exact value of `PROGRESSION_VIEWER` in production (only the default `off` is known), the Website pages other than home for direction 6 coverage (shop, vote and profile CSS were touched 2026-11-29, so likely tokenised).
