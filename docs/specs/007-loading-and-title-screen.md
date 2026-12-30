# 007 · Loading screen and title screen

| | |
|---|---|
| **Status** | Implemented: items 2-10 are merged. A newer title menu, not one of the previews below, replaced theirs on 2026-12-24 ([Mods#319](https://github.com/Arffornia/Arffornia_Mods/pull/319)), and the loading window shows that menu's place since the same day ([round 6](#round-6-2026-12-24-the-loading-window-shows-the-menus-place)) |
| **Milestone** | M3 · Gameplay foundations (client polish; no gameplay dependency) |
| **Repos** | Arffornia_Mods (early-window jar, title screen, test hooks), Arffornia_Launcher (splash and handoff), Arffornia_Provisioning (`fml.toml`, mod list) |
| **Related** | [002](002-machine-framework.md) (machines), [003](003-machine-tier-plan.md) (tiers, palette), research specs in [docs#1](https://github.com/Arffornia/docs/pull/1): [004 in-game testing](https://github.com/Arffornia/docs/blob/docs/tooling-research/docs/specs/004-in-game-e2e-testing.md), [005 3D models](https://github.com/Arffornia/docs/blob/docs/tooling-research/docs/specs/005-3d-model-pipeline.md), [018 UI framework](018-ui-framework.md) |

## Summary

**The loading window and the title screen no longer show the factory described here: see
[round 6](#round-6-2026-12-24-the-loading-window-shows-the-menus-place).** The text below is the original plan.

From the moment the player presses **Play** in the launcher to the moment the title screen
is usable, show one continuous, animated isometric assembly line made of Arffornia's own
machines. The factory **powers on machine by machine as loading progresses**, and the Space
Elevator launches when the game is ready. The title screen keeps the same factory alive
behind a custom menu.

NeoForge 1.21.1 makes this possible, with limits. A normal mod starts too late, but FML
loads a custom **early-window provider** from a separate jar in `mods/`, about a second after
the JVM starts. The few seconds before that belong to the launcher. Five previews (two
loading directions, two title directions, a power-on timeline) are attached for approval
before any mod code is written.

## Previews (to validate first)

All previews are deterministic HTML/canvas renders of mock machines (stand-ins for the
Blockbench models of [005](https://github.com/Arffornia/docs/blob/docs/tooling-research/docs/specs/005-3d-model-pipeline.md)).
The clips compress a 330-mod boot into 14 seconds. Open the interactive pages to see them
live; add `?lang=fr` for French and `?keys=1` to show translation keys.

| Direction | Still (EN) | Clip | Live page |
|---|---|---|---|
| **Loading A · Night Shift**: dark, cinematic, emissive glow; HUD bottom-left, stage graph top-left | ![Loading A](007-loading-and-title-screen/loading-a.en.webp) | [MP4](007-loading-and-title-screen/loading-a.en.mp4) · [animated](007-loading-and-title-screen/loading-a.en.anim.webp) | [open](007-loading-and-title-screen/previews/loading-a.html) |
| **Loading B · Maquette**: light architectural model, brand banner palette, tilt-shift; centred card | ![Loading B](007-loading-and-title-screen/loading-b.en.webp) | [MP4](007-loading-and-title-screen/loading-b.en.mp4) · [animated](007-loading-and-title-screen/loading-b.en.anim.webp) | [open](007-loading-and-title-screen/previews/loading-b.html) |
| **Title A · Control Room**: side menu, server status in the Play button, player progress and news cards | ![Title A](007-loading-and-title-screen/title-a.en.webp) | [MP4](007-loading-and-title-screen/title-a.en.mp4) · [animated](007-loading-and-title-screen/title-a.en.anim.webp) | [open](007-loading-and-title-screen/previews/title-a.html) |
| **Title B · Maquette Hero**: centred logo, bottom dock, chips | ![Title B](007-loading-and-title-screen/title-b.en.webp) | [MP4](007-loading-and-title-screen/title-b.en.mp4) · [animated](007-loading-and-title-screen/title-b.en.anim.webp) | [open](007-loading-and-title-screen/previews/title-b.html) |

French stills: [loading A](007-loading-and-title-screen/loading-a.fr.webp),
[loading B](007-loading-and-title-screen/loading-b.fr.webp),
[title A](007-loading-and-title-screen/title-a.fr.webp),
[title B](007-loading-and-title-screen/title-b.fr.webp); translation keys shown:
[loading A keys](007-loading-and-title-screen/loading-a.keys.webp). Gallery:
[previews/index.html](007-loading-and-title-screen/previews/index.html).

The machines are the tier plan's first line: **Miner → Smelter → Constructor → Assembler →
Space Elevator**, with the **Foundry** feeding steel rods into the Assembler. Ore becomes
ingots, then plates, then reinforced plates, then packages that ride the elevator.

## Goals / non-goals

**Goals**

- One visual story from launcher click to title screen, no red Mojang/NeoForge screen.
- Player-facing text in EN and FR from lang keys, no text baked into images.
- Machines come from the same Blockbench sources as the in-game blocks ([005](https://github.com/Arffornia/docs/blob/docs/tooling-research/docs/specs/005-3d-model-pipeline.md)), so the screens update when a machine is added.
- No measurable boot slowdown; safe fallback to the stock screen on any error.
- Automated screenshots of every phase, compared to approved baselines in CI.

**Non-goals**

- A web (Chromium) title screen. Deferred with the web layer of [018](018-ui-framework.md).
- Replacing later resource reloads (F3+T, resource-pack switch). They keep the vanilla overlay in v1.
- Showing a real world as the menu background (vanilla panorama or a loaded level).

## Research: how a NeoForge 1.21.1 client boots, and who can draw when

Checked against FML 4.0.39 (the version NeoForge 21.1.172 pulls) and NeoForge `1.21.1` sources on 2026-10-29.

```mermaid
sequenceDiagram
  participant L as Launcher (Electron)
  participant J as JVM + ModLauncher
  participant F as FML early window (provider)
  participant M as Minecraft + mods
  L->>J: spawn java (download/verify done before)
  Note over L: only the launcher can draw here
  J->>F: ModDirTransformerDiscoverer.earlyInitialization → ImmediateWindowHandler.load
  Note over F: window appears; provider renders on its own thread (20 Hz)
  F->>M: mod discovery, mixins, mod construction (provider keeps drawing)
  M->>F: Window() → setupMinecraftWindow (handoff, same window)
  M->>F: first resource reload → loadingOverlay(): NeoForgeLoadingOverlay draws the provider framebuffer every frame
  M->>M: fade out (1 s + 1 s) → TitleScreen (ScreenEvent.Opening can replace it)
```

| Step | Fact | Source |
|---|---|---|
| Provider lookup | `ImmediateWindowHandler.load` uses `ServiceLoader` on the **SERVICE** module layer and picks the provider whose `name()` equals `earlyWindowProvider` in `config/fml.toml`; it falls back to a dummy provider (no early window) if none matches. | [ImmediateWindowHandler](https://github.com/neoforged/FancyModLoader/blob/1.21.1/loader/src/main/java/net/neoforged/fml/loading/ImmediateWindowHandler.java) |
| Who reaches the SERVICE layer | Any jar in `mods/` that declares a service for `ImmediateWindowProvider` (or the other FML SPIs) is moved to the SERVICE layer before mods are discovered, and is excluded from mod loading. A normal mod jar cannot be the provider. | [TransformerDiscovererConstants](https://github.com/neoforged/FancyModLoader/blob/1.21.1/loader/src/main/java/net/neoforged/fml/loading/TransformerDiscovererConstants.java), [ModDirTransformerDiscoverer](https://github.com/neoforged/FancyModLoader/blob/1.21.1/loader/src/main/java/net/neoforged/fml/loading/ModDirTransformerDiscoverer.java) |
| Config keys (1.21.1) | `earlyWindowControl`, `earlyWindowProvider` (default `fmlearlywindow`), `earlyWindowWidth`/`Height` (854×480), `earlyWindowFBScale`, `earlyWindowMaximized`, `earlyWindowSkipGLVersions`, `earlyWindowSquir`. No theme key. | [FMLConfig](https://github.com/neoforged/FancyModLoader/blob/1.21.1/loader/src/main/java/net/neoforged/fml/loading/FMLConfig.java) |
| Stock window | Renders into a fixed **854×480 × FBScale** framebuffer, scaled to the window; redraws every **50 ms** on a scheduler thread; GL 4.6 → 3.2 core fallback; centred on the primary monitor; red or black scheme from `options.txt` `darkMojangStudiosBackground`. | [DisplayWindow](https://github.com/neoforged/FancyModLoader/blob/1.21.1/earlydisplay/src/main/java/net/neoforged/fml/earlydisplay/DisplayWindow.java) |
| Handoff and overlay | Minecraft's `Window` asks the provider for the window (`setupMinecraftWindow`). The first resource reload asks it for a `LoadingOverlay`. NeoForge's `NeoForgeLoadingOverlay.newInstance` takes a concrete `DisplayWindow` and blits its framebuffer until the reload ends, then fades for 2 s. | [NeoForgeLoadingOverlay](https://github.com/neoforged/NeoForge/blob/1.21.1/src/main/java/net/neoforged/neoforge/client/loading/NeoForgeLoadingOverlay.java), NeoForge 21.1.172 `Minecraft.java.patch` |
| Later reloads | Only the first reload goes through the provider; later ones construct the vanilla `LoadingOverlay` (Mojang logo). | same patch |
| Title screen | `ScreenEvent.Opening` is cancellable and has `setNewScreen`, so a mod can replace `TitleScreen`. | [ScreenEvent](https://github.com/neoforged/NeoForge/blob/1.21.1/src/main/java/net/neoforged/neoforge/client/event/ScreenEvent.java) |
| Newer versions | FML for 1.21.8+ has data-driven early-screen **themes** (`theme-default.json`, `earlyLoadingScreenTheme`, background image since FML 10.0.33). **Not available on 1.21.1.** | [theme-default.json (1.21.8)](https://github.com/neoforged/FancyModLoader/blob/1.21.8/earlydisplay/src/main/resources/net/neoforged/fml/earlydisplay/theme/theme-default.json), [FML changelog](https://maven.neoforged.net/releases/net/neoforged/fancymodloader/loader/11.0.7/loader-11.0.7-changelog.txt) |
| Fallback switch | `earlyWindowControl=false` disables the early window (NeoForge's advice for driver problems). | [NeoForge display errors](https://neoforged.net/meta/displayerrors/) |

### Limitations

1. **Nothing in Minecraft can draw before ModLauncher starts.** The download/verify phase and JVM start (about 1–3 s, to be measured) belong to the launcher.
2. **A mod jar starts too late.** Only a separate SERVICE-layer jar named in `fml.toml` replaces the early window, and it has no Minecraft classes, renderer, resource packs or language manager: raw OpenGL 3.2 core + LWJGL in an 854×480×scale framebuffer, on its own thread at 20 Hz until the handoff.
3. **No theming API on 1.21.1.** A custom look means subclassing the LGPL-2.1 `DisplayWindow` and reaching private fields by reflection (the approach of Simple Custom Early Loading), because NeoForge's overlay only accepts a `DisplayWindow`.
4. **Per-instance and optional.** `fml.toml` lives in the game folder (Provisioning must ship it); a player who sets `earlyWindowControl=false` gets the stock path; later reloads show the vanilla Mojang overlay.
5. **No real 3D before the title screen.** Machines in the loading screen are baked sprite frames; real-time block rendering starts with the title screen.

### Existing solutions

| Option | What it does on 1.21.1 | Licence | Verdict |
|---|---|---|---|
| [Simple Custom Early Loading](https://modrinth.com/mod/simple-custom-early-loading) ([source](https://github.com/lukaskabc/SimpleCustomEarlyLoading)) | Provider jar (`earlyWindowProvider = "SimpleCustomEarlyLoading"`), `extends DisplayWindow`, positioned images, APNG animation, progress bar toggles; 2.2 for NeoForge 1.21.1 (2026-03-19) | LGPL-2.1+ | Proof that our approach works in production (68k downloads). Too static for a living factory and no i18n of our own. Reference implementation. |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) + [Early Loading Module](https://www.curseforge.com/minecraft/mc-mods/drippy-early-loading-module) | FancyMenu-based overlay customisation; the module customises the NeoForge early screen (described as "very barebones"); 3.1.5 for 1.21.1 (2026-08-01) | DSMSL (custom) | **Already in the pack**, configured with another modpack's logo and background art (DireWolf20). No live scene, no dynamic status. Replace. |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | In-game editor for menus incl. title screen; 3.9.14 for 1.21.1 | DSMSL (custom) | No-code but cannot render our live machine models or server data well. Replace for the title screen. |
| Paladium ("Modded" network) | Replaced native menus with web UI through MCEF ([former lead web developer](https://mathislebonniec.fr/projects/paladium)); launcher in Vue + Electron ([launcher developer](https://gaetan.dezeiraud.com/softwares/paladium/)) | — | Same idea as the deferred web layer of spec 018; no public source for their loading screen. |

### Options and trade-offs

| # | Option | Covers | Pros | Cons |
|---|---|---|---|---|
| L1 | **Launcher splash** (Electron window plays the scene until the game's first frame) | click → early window | Covers download, verify and JVM start; web tech, reuses the preview engine | A second window: needs a careful crossfade; Electron 38 is EOL (upgrade first, launcher audit) |
| L2 | **Custom early-window provider** (`arffornia-earlywindow.jar`, SERVICE layer) | ~1 s after JVM start → title screen | Same window for the whole boot, full control, keeps NeoForge's overlay and handoff | Reflection into FML internals: pin and test every NeoForge bump; LGPL subclass; 20 Hz before handoff unless rescheduled |
| L3 | Drippy / FancyMenu as today | overlay + barebones early screen | No code | Licence, weight, static, third-party art |
| L4 | Simple Custom Early Loading with an APNG | early window | No code | One heavy APNG, static composition, no factory logic |
| L5 | Mod-only overlay replacement | last ~40 % (reload) | Simple | Starts late; the stock red screen stays |

**Recommendation: L1 + L2 for loading, T1 for the title screen** (below), then remove Drippy
and FancyMenu from the pack.

## Design

### Architecture

```mermaid
flowchart LR
  subgraph Sources
    BB[".bbmodel machines (005)"] --> BAKE[bake: three.js iso renderer, headless]
    SC[scene.json: camera, layers, paths, timeline]
    LANG[lang en_us / fr_fr]
  end
  BAKE --> ATL[sprite atlases + clip sheets]
  SC --> SPL & EW & TS
  ATL --> SPL & EW
  LANG --> SPL & EW & TS
  SPL[Launcher splash · canvas] -->|stdout marker FIRST_FRAME, 300 ms crossfade| EW[arffornia-earlywindow.jar · GL 3.2 quads]
  EW -->|handoff + NeoForge overlay| TS[ArfTitleScreen · real-time block models]
```

| Part | Repo / location | Notes |
|---|---|---|
| `scene.json` | Arffornia_Mods `screens/scene.json` (exported to the launcher at build) | One layout for all three renderers: iso camera, layers, machine anchors, conveyor paths, item kinds, power thresholds. Keeps the handoffs seamless. |
| Baker | Arffornia_Mods `tools/screens-bake/` (Node + three.js, headless Chromium, same runner as 005 turntables) | Renders each `.bbmodel` at the scene's iso camera into trimmed sprites and clip sheets, 1× and 2×. CI fails if outputs are stale. |
| `arffornia-earlywindow` | Gradle subproject of Arffornia_Mods, own jar, no Minecraft deps | `ArffEarlyWindow extends DisplayWindow`, `name() = "arffornia"`. Replaces the stock elements with ours, keeps handoff and overlay. Any exception → log + fall back to the stock elements. Licence note: subclassing LGPL-2.1 code from a separate jar is fine; keep its source public. |
| Title screen | Arffornia_Mods `client/screen/title/` | `ArfTitleScreen` opened through `ScreenEvent.Opening` when the target is `TitleScreen`. Diorama renders the real block models (`BlockRenderDispatcher` in an orthographic iso `PoseStack`), items with `ItemRenderer`, moving parts through the machines' BER/GeckoLib animations. Widgets from the 018 UI framework. Keeps "Copyright Mojang AB. Do not distribute!" and the NeoForge Mods button. |
| Launcher splash | Arffornia_Launcher `src/renderer/splash/` | Canvas engine from these previews, frameless window centred like FML's (854×480 × scale by default). Hides on the `[arffornia-earlywindow] FIRST_FRAME` stdout line (MCLC `data` event), on exit, or after 60 s. Its own steps fill the first 4 % of the bar. |
| Pack config | Arffornia_Provisioning `config/launcher/storage/config/fml.toml` | `earlyWindowProvider = "arffornia"`, `earlyWindowFBScale = 2`. Ship the provider jar in the launcher mod list. Remove FancyMenu/Drippy configs once T1 ships. |

### How each element is rendered

| Element | Launcher splash | Early window (provider) | Title screen |
|---|---|---|---|
| Background, floor slab, grid, far silhouettes | canvas 2D (as previews) | one baked layer PNG per scale | baked layer or real blocks |
| Machine bodies | baked sprites | **baked sprites** from Blockbench | **real-time block models** |
| Moving parts (fan, drill, press, arm, capsule) | sprite clips | sprite-sheet clips (24–48 frames per loop) | BER / GeckoLib animation |
| Conveyor belts | sprite strip | 8-frame belt strip, UV scroll | real conveyor model + `.mcmeta` texture animation |
| Items on belts | sprites on paths | one sprite per item kind, positions computed from the path and the belt clock | `ItemRenderer.renderStatic` on the same paths |
| Glow, light pools, beacon beam | `lighter` compositing | additive quads (`glBlendFunc(GL_ONE, GL_ONE)`), intensity in code | additive render type |
| Smoke, sparks, dust | particles | CPU particles as quads | same |
| Text | web fonts | STB TrueType (FML `SimpleFont`) with Chakra Petch (OFL) | vanilla font for body, Chakra Petch TTF for headings ≥ 2× scale |
| Progress, stage graph, power-on | from launcher steps | from `StartupNotificationManager` progress bars and messages | n/a |

Items follow belts deterministically: position = belt clock × speed + phase, and the phase of
each belt is chained to the machine before it, so a plate leaves the Constructor a fixed
time after an ingot enters it (see `engine.js`, `buildLine`).

### Player experience

1. **Click Play.** The launcher window dims; the splash shows the factory at rest, bar at 0 %, "Starting Java & NeoForge".
2. **Early window.** Same picture in the game window; the splash crossfades out. The Miner powers on (flash), belts start; "Discovering mods · 331 mods found".
3. **Mods load.** Each threshold powers a machine: Smelter 11 %, Constructor 26 %, Foundry 42 %, Assembler 58 %, Space Elevator 76 %. Detail line shows `152 / 331 · Create`. Tips rotate every 5 s.
4. **Resources.** "Stitching atlas 3 / 7". The overlay phase draws the same framebuffer at full frame rate.
5. **Ready.** Bar turns teal, the elevator launches a capsule and the beam surges; the overlay fades into the title screen whose factory is the same scene, now rendered with real models, with the menu sliding in.

### i18n

| Surface | Mechanism |
|---|---|
| Early window | No Minecraft language manager. The provider reads `lang:` from `options.txt` (as `DisplayWindow` already reads `darkMojangStudiosBackground`) and loads `assets/arffornia/lang/early/<code>.json` from its own jar, fallback `en_us`. FML messages are English; we map known progress labels to our stage keys and show mod names as they are. |
| Title screen | Normal lang files, `Component.translatable`, vanilla keys reused where they exist (`menu.singleplayer`, `menu.multiplayer`, `menu.options`, `menu.quit`, `fml.menu.mods`). |
| Launcher splash | vue-i18n, same keys exported from the mod's `en_us`/`fr_fr` at build. |
| Fit | French is ~20 % longer: labels shrink one step instead of wrapping (see the French Title A still); the harness *text-fits* check from 004 applies. |

Keys (all in the previews): `gui.arffornia.brand.tagline`,
`gui.arffornia.loading.stage.{boot,discovery,mods,registries,resources,ready}`,
`gui.arffornia.loading.detail.{found,registries,atlas,ready}`, `gui.arffornia.loading.tip.{label,1,2,3}`,
`gui.arffornia.loading.pip.{java,mods,content,resources,ready}`, `gui.arffornia.loading.memory`,
`gui.arffornia.title.{tagline,play,server.online,progress,tier,next,news,news.date,news.headline,news.body,version}`,
`gui.arffornia.tier.<n>`.

### Configuration

| File | Key | Default | Purpose |
|---|---|---|---|
| `config/fml.toml` (shipped) | `earlyWindowProvider` | `"arffornia"` | select our provider |
| | `earlyWindowFBScale` | `2` | 1708×960 framebuffer for sharp HiDPI |
| `config/arffornia-earlywindow.toml` | `direction` | from D1 | `night` or `maquette` |
| | `maxFps` | `60` | provider redraw rate (stock is 20 Hz) |
| | `reducedMotion` | `false` | static factory, bar only |
| | `tips`, `memory` | `true` | toggles |
| JVM property | `arffornia.earlywindow.testClock` | unset | freeze the animation clock for tests (seconds) |
| `config/arffornia-client.toml` | `titleScreen.enabled` | `true` | fall back to vanilla `TitleScreen` |
| | `titleScreen.server` | `arffornia.com` | Play button target and status ping |
| | `titleScreen.cards` | `progress,news` | API cards (timeouts 3 s, cached) |

### Performance budget

| Item | Budget | How we check |
|---|---|---|
| Boot time | no increase beyond noise (≤ 1 %) vs the stock early window | harness logs phase timestamps; compare 5 runs each |
| Provider CPU | ≤ 5 % of one core; ≤ 2 ms per frame at 1708×960 | provider logs frame time; probe measured 3.7 ms/frame for simple quads on **software** llvmpipe at 854×480 |
| Provider memory | ≤ 64 MB textures (static bodies in the background layer, only moving parts in clip sheets), jar ≤ 8 MB | asset report from the baker |
| Title screen | ≥ 60 FPS at 1080p on an Intel UHD 620 / Apple M1 class GPU; ≤ 2,000 block quads in the diorama; no world load | F3 + harness frame-time log |
| Launcher splash | 60 FPS canvas, paused when hidden | Chromium performance trace |

## Testing

### Feasibility, run on 2026-10-29 (software only, no GPU)

| Check | Result |
|---|---|
| Headless GL like the early window: GLFW + GL core under `xvfb-run`, Mesa llvmpipe, offscreen FBO → `glReadPixels` → PNG, pixel assertion | **Pass.** `GL_RENDERER=llvmpipe (LLVM 20.1.2)`, `GL_VERSION=4.5 Core Mesa 25.2.8`, 40 frames, 3.69 ms/frame ([probe image](007-loading-and-title-screen/harness/early-window-probe.png)) |
| FML's real `DisplayWindow` (FML 4.0.39) driven outside Minecraft with fake mod progress, captured with `ffmpeg -f x11grab` at T = 4 s | **Pass.** The stock NeoForge 1.21.1 screen renders headless ([capture](007-loading-and-title-screen/harness/fml-early-window.png)); 117 ticks in 6 s |
| Baseline diff (`shotdiff.py`, tolerance 24/255 per channel, limit 0.5 %) | Identical probe runs: 0.000 % **pass**. Injected 200-px defect: 0.049 % **fail** (limit 0.01 %). Two captures of the stock window: 0.59 % **fail**, still 0.62 % with masks, because the fox animation frame follows the wall clock ([diff](007-loading-and-title-screen/harness/fml-diff-masked.png)) → our provider needs a frozen test clock. |
| Full `runClient` with the Arffornia mod and the 331-mod pack | **Not run**: the provider does not exist yet, and the session's disk was below its free-space floor. First task of the pilot. |

The probe sources (`EarlyWindowProbe.java`, `FmlEarlyWindowShot.java`, `shotdiff.py` and
the shell wrappers) are in [`007-loading-and-title-screen/harness/`](007-loading-and-title-screen/harness/README.md).

### Pipeline

| Layer | What | Where | Time |
|---|---|---|---|
| 1. Provider visual test | Run `ArffEarlyWindow` **without Minecraft** (like `FmlEarlyWindowShot`) with `testClock` and a scripted progress feed; write `loading.<direction>.<locale>.<t>.png` from inside the provider (`glReadPixels`) at t = 0.5, 3, 6, 9, 12, 13.5 | Gradle task `:earlywindow:visualTest` under `xvfb-run` | seconds |
| 2. Full client run | `runClientTest` (dev-only source set, spec 004) with `-Darffornia.screens.test=early@3,overlay@first,title@60f`: provider dumps the early frames; a mod hook takes `Screenshot.takeScreenshot` during the overlay and after the title screen has rendered 60 frames; loops `en_us`/`fr_fr` and GUI scale 2/3/4 on the title screen; asserts `GL_RENDERER` contains `llvmpipe`; logs phase timestamps; exits with a code | `ui-tests.yml` (label `ui` + nightly), `ubuntu-latest`, `apt-get install xvfb mesa-utils libgl1-mesa-dri`, cache `~/.gradle` (incl. `neoformruntime/assets`) | minutes |
| 3. Diff | `shotdiff.py` against `src/test/screens/baselines/*.png`, masks for the memory line; contact sheet + diff images uploaded as artifacts; `make screens-approve` copies new shots to baselines in the same PR | CI | seconds |
| 4. Manual checklist | below | Brian, before a release | 20 min |

### Manual checklist

- [ ] Launcher → game: no red or white flash, splash crossfades into the game window at the same place and size.
- [ ] Windows, Linux, **macOS arm64**: early window appears; handoff works; title screen at 60 FPS.
- [ ] Resize, maximise and move the window during loading; fullscreen option on; 4K/HiDPI sharpness (`earlyWindowFBScale`).
- [ ] `earlyWindowControl=false`: stock path still boots; title screen still ours.
- [ ] French: no overflow at GUI scale 2, 3, 4 and at 854×480.
- [ ] Reduced motion: factory static, bar animates.
- [ ] Crash during mod loading: the error screen still shows (provider must not hide it).
- [ ] F3+T: vanilla overlay, no crash.
- [ ] Server offline / API down: Play button shows "offline", cards hide after 3 s, no stutter.

## Migration

- Provisioning: remove `config/fancymenu/` assets that come from another modpack (logo and
  background art) now; keep FancyMenu/Drippy until the provider and title screen ship, then
  drop both mods and their configs.
- No world or server change. Client-only; servers do not need the provider jar.

## Round 2 (2026-10-31): UI directions, the early window, web menus

Brian's feedback on round 1: the 3D machines are what he wanted; the buttons and panels on top
are not. He wants something modern rather than "gamer", matching the launcher's look (which may
change later). Round 2 keeps the factory and proposes five UI directions over it.

**The machines are now real models.** The mock machines were extracted into Blockbench files
(`.bbmodel`) in the proposed `Arffornia/arffornia-assets` repository, which re-renders every
derived asset (stills, loops, sprite sheets, the GitHub profile's animated SVG, glTF) when a model
changes. All round 2 images come from that pipeline (three.js, deterministic).

| Direction | Idea | Bold choice |
|---|---|---|
| **A · Honeycomb** | The menu is a mosaic of hexagonal tiles that continues the floor grid; the Play tile carries the Space Elevator; loading fills the six tiles clockwise | the hex mosaic Brian liked in an old menu mod |
| **B · Drafting sheet** | The screen is an engineering drawing: leader lines name each machine, the menu is the drawing's title block; loading is a revision table | engineering-drawing conventions as the UI |
| **C · Launcher continuity** | Same tokens as today's launcher (Montserrat, plum, orange): a floating dock, a news card, a status chip | zero visual break between launcher and game |
| **D · Shift board** | No panels: the menu is type (Archivo, wide for actions, narrow for status); the six machines double as the six loading steps | typography only |
| **E · Model studio** | Daylight: the factory is a scale model, the menu a pinned spec sheet with keyboard hints | the light theme |

| | Title | Loading |
|---|---|---|
| A · Honeycomb | ![A title](007-loading-and-title-screen/round2/a-title.webp) | ![A loading](007-loading-and-title-screen/round2/a-loading.webp) |
| B · Drafting sheet | ![B title](007-loading-and-title-screen/round2/b-title.webp) | ![B loading](007-loading-and-title-screen/round2/b-loading.webp) |
| C · Launcher continuity | ![C title](007-loading-and-title-screen/round2/c-title.webp) | ![C loading](007-loading-and-title-screen/round2/c-loading.webp) |
| D · Shift board | ![D title](007-loading-and-title-screen/round2/d-title.webp) | ![D loading](007-loading-and-title-screen/round2/d-loading.webp) |
| E · Model studio | ![E title](007-loading-and-title-screen/round2/e-title.webp) | ![E loading](007-loading-and-title-screen/round2/e-loading.webp) |

Clips and the machine turntables are in the review gallery linked from the PR. Each direction is a
single HTML page over the same rendered factory, so it can be iterated in minutes.

**Early window (before Minecraft starts).** Brian remembered Forge 1.7.10's animated anvil and asked
whether a GIF-like animation is possible there. Tested on 2026-10-31:

- FML 1.21.1's stock early window **already plays a 28-frame sprite strip** (the running fox,
  `fox_running.png`, 256×128 per frame, one frame per 20 Hz tick). Putting our strip on the
  classpath under that name made the real FML 4.0.39 window play the Arffornia Constructor press
  instead, at 20 fps (recorded under Xvfb). Proof only: shipping goes through our own provider.
- Our own GL 3.2 renderer drawing exactly what the provider would draw (baked backdrop + one
  sprite quad from a 33-frame sheet + the progress bar): **10 ms per tick on a software renderer**
  (llvmpipe), budget 50 ms; textures 10.6 MB; load and upload 29 ms. A static branded image costs
  the same minus the sprite.
![Our provider frame](007-loading-and-title-screen/round2/early-anim.webp) ![Real FML window with our strip](007-loading-and-title-screen/round2/fml-real-window.webp)

- Conclusion: a 20 fps loop is cheap and safe. Recommendation unchanged on D3 (own provider), with
  the press loop as the "anvil" homage; a static branded image stays the fallback.

**Web menus (Paladium-style).** MCEF embeds Chromium (LGPL, ~150 MB downloaded on first launch from
CinemaMod's server, Windows/macOS/Linux x86_64 and arm64); WebGUI (MIT) builds on it and supports
NeoForge 1.21.1 for HTML/CSS/JS screens and HUDs. TesseraUI (LGPL, NeoForge 1.21.1) takes the
other route: HTML-like templates and CSS rendered as native widgets, no browser, no JavaScript.
Recommendation: native screens for the title and loading screens (they must open instantly, and
the early window cannot use a browser anyway); evaluate TesseraUI for menus and machine GUIs;
keep MCEF/WebGUI for content-heavy pages only (shop, news), loaded on demand, if ever. How
Paladium does it was not verified from a public source.

**D5 done:** the DireWolf20/FTB logo and background are replaced in Provisioning (PR linked below).

## Round 3 (2026-10-31): decided direction, assembly-line early window

Brian's answers on round 2. They replace the round-2 defaults:

- **Title and loading screens:** the **Honeycomb (A) layout in the launcher's colours (C)**. That
  means plum surfaces, lavender text, launcher orange (`#ff7300`) and Montserrat. The factory
  background is graded towards plum, so the game's first screen continues the launcher.
- **Early window:** **our own provider at 20 fps, showing the assembly line**, not the press loop.

![Title, honeycomb in launcher colours](007-loading-and-title-screen/round3/title.webp)
![Loading, the six cells fill clockwise](007-loading-and-title-screen/round3/loading.webp)

**The early window draws the whole tier 0–3 line.** The provider draws three layers on each 20 Hz
tick:

1. one quad from a 60-frame sheet (640×240 per frame, 1:1, no upscaling, transparent background,
   3 s loop);
2. a baked overlay (wordmark, "Starting the factory", bar track, the Mojang disclaimer);
3. the progress bar in launcher orange.

On a software GPU (llvmpipe), a tick takes **9 ms against a 50 ms budget**. The sheet is
3840×2400, about 37 MB of RGBA in VRAM, and loads and uploads in 110–120 ms. Before shipping,
D10 below can halve that.

![Early window with the assembly line](007-loading-and-title-screen/round3/early-window.webp)
![Early window, 20 fps](007-loading-and-title-screen/round3/early-window.anim.webp)

**Mojang disclaimer.** Both screens carry "NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR
ASSOCIATED WITH MOJANG OR MICROSOFT." (Minecraft Usage Guidelines), as Brian decided for mc-screens
d7. The title screen keeps the vanilla copyright line.

**The machines will change.** The art direction research (machines: 5 × 3 directions plus a
synthesis, and a lint that rejects parts passing through each other) is in the assets repository
(`docs/DA.md`). Every image here comes from the render pipeline. Once a direction is picked and the
tier 0–3 machines are remade, these stills, the title clip and the early-window sheet are
re-rendered by the same commands, with no manual step.

Sources: assets repo `ui/directions/f-honeycomb-launcher.html`, `early/line.mjs`,
`early/overlay-line.html`, `early/EarlySpriteProbe.java` (slot and overlay arguments).

## Round 4 (2026-11-01): banner wordmark, MOTD splash, depth, keyboard, Night Shift is back

Brian's notes on round 3, and what changed:

- **Title screen.** The Honeycomb layout and the launcher palette stay. The wordmark block is now the
  org banner's (`scripts/profile_banner.py`): Chakra Petch, the eyebrow "MODDED MINECRAFT · NEOFORGE
  1.21.1" in `#ffb36b`, "ARFFORNIA" in the `#ffb36b → #e0703c` gradient, and the banner's tagline.
  The **MOTD** sits on the wordmark's corner as **vanilla's yellow splash**: `#FFFF00` with its `#3F3F00`
  shadow, −20°, and the `SplashRenderer` pulse (`1.8 − |sin(2π·ms/1000)|·0.1`).
- **Tile depth.** Three treatments: *machined* (bevelled rim, brushed noise, chamfer line),
  *glass* (blurred factory behind, sheen) and *extruded* (machined plus a visible thickness and a
  drop shadow; the selected tile rises). A faint film grain covers the whole frame. The background
  slides a few pixels against the selection, which adds parallax.
- **Keyboard.** Play is selected when the screen opens and Enter activates it. The arrow keys move the
  orange selector to the neighbouring tile: the nearest tile centre within ±60° of the arrow, and the
  upper one on a tie. The selector slides there (240 ms, ease-out-back), grows to 1.04 and squashes to
  0.97 on Enter. Mouse hover moves the same selector, and the cursor hides on the first key press.
  Play keeps an orange rim when it is not selected.
- **Loading screen.** Back to **Night Shift** (round 1, A), unchanged except for the banner's title
  colours and eyebrow, and a **"Did you know?" card**. Each tip comes with a close-up of the machine it
  talks about. The engine draws that machine alone (`cam.only`), with its belts and products, so the card
  never repeats the big scene. One tip shows every 8 s in game (4.6 s in the 14 s clip). The card has a
  fixed height of three lines, and progress dashes.
- **Early window.** It was cut across the middle: the 640×240 sheet cell was smaller than the line
  (424×269 px over the loop, sitting 44 px below the camera target), so every frame lost about 60 px at
  the bottom. That was a framing bug, not a GL texture limit. The cell is now 480×288 with the line
  centred. `early/check-sheet.py` fails the build when any frame touches its cell edge, or when the
  sheet is wider than 4096 px. The sheet is 2880×2880 (33 MB) and a tick takes 8.5 ms on llvmpipe.
  The title has the banner treatment, the MOTD line sits under it, and the bar fill is the banner
  gradient.

| Title, extruded tiles (default) | Selection moved with the keyboard |
|---|---|
| ![Title, extruded](007-loading-and-title-screen/round4/title.extruded.webp) | ![Selection on Mods](007-loading-and-title-screen/round4/title.extruded.selected-mods.webp) |
| **Machined** | **Glass** |
| ![Title, machined](007-loading-and-title-screen/round4/title.machined.webp) | ![Title, glass](007-loading-and-title-screen/round4/title.glass.webp) |

Clip: [keyboard and mouse navigation, 10 s](007-loading-and-title-screen/round4/title.keyboard.mp4). The
keycap in its corner is a demo overlay, not part of the game.

![Loading, Night Shift with the Did you know card](007-loading-and-title-screen/round4/loading.en.webp)

Clip: [loading, 14 s](007-loading-and-title-screen/round4/loading.en.mp4) ·
[French still](007-loading-and-title-screen/round4/loading.fr.webp) · live page:
[previews/loading-a.html](007-loading-and-title-screen/previews/loading-a.html) (`?dyk=8` for the in-game tip period).

![Early window, round 3 (left, cut) and round 4 (right)](007-loading-and-title-screen/round4/early-window.before-after.webp)

Clip: [early window at 20 fps](007-loading-and-title-screen/round4/early-window.20fps.mp4).

**Independent review.** A fresh-context Opus session, briefed as a senior UI/game art director, got
only the renders and Brian's goals. Applied:

- a stronger left scrim behind the tagline;
- Play marked when unselected, with its render on a dark disc;
- selector scale and press timings, a scale-and-fade intro instead of the rotating settle;
- larger keycaps;
- the splash capped at 460 px and split in two over 28 characters, never under an 18 px cap height;
- close-ups instead of crops in the card, with a fixed card height and visible dashes;
- the loading scene 25 px lower, so the miner clears the stage tracker;
- the early window recentred, with a readable disclaimer.

Declined:

- a plum vignette on the loading screen (Brian asked to keep Night Shift as it is);
- moving the copyright line bottom-left (vanilla keeps it bottom-right);
- a separate subject for the title background. That one is D11(b), after the machine remake.

**How it ships in game.**
- **Tiles:** pre-baked textures (plate, rim, side, selector) drawn with `blit`; no shader per tile.
- **Splash:** the vanilla font renderer. The mock-ups use Monocraft (OFL) as a stand-in, and it runs about
  10 % wider than the real font.
- **MOTD:** line 2 of the server-list ping the title screen already makes for "Server online", with
  colour tags stripped, cached for the early window.
- **Early window:** draws the eyebrow, the MOTD, the status, the bar and the disclaimer live (round 4b: the eyebrow and the disclaimer moved out of the baked overlay); the stills show them as sample text.

Sources: assets repo (Arffornia/Arffornia_Assets), branch `feat/ui-round4`, rounds 4 and 4b (`ui/directions/g-honeycomb-r4.html`, `ui/render-r4.mjs`,
`early/window-line.html`, `early/check-sheet.py`, `early/line.mjs`); loading: `previews/` here.

## Round 4b (2026-11-01): the crafting-table logo, a smaller splash

Brian approved round 4 ("une très très bonne itération") and asked for micro-changes:

- **The logo is the crafting table.** `profile/brand/crafting-table.png` (the same file as
  `Crafting_Table.png` in the website and the launcher) now sits left of the wordmark on all three
  screens. It replaces the drawn iso cube on the loading screen, which did not read as a logo.
- **Title screen:** the logo is left of "ARFFORNIA", at the wordmark's cap height. The wordmark is
  120 px instead of 132 px so the row keeps clear of the hex grid.
- **Splash a bit smaller:** at most 380 px wide (was 460), two lines over 28 characters, cap height
  never under 15 px. It is anchored 14 px further right, so it touches the "A" without covering it.
- **Early window:** back to round 3's long lockup, logo then title in one row, with round 4's
  banner treatment. Only the logo, the wordmark and the empty track are baked into the overlay. The
  eyebrow, the MOTD line, the status and the disclaimer are drawn live by the provider, in the
  language from `options.txt`, so no PNG carries text a player reads.

| Title screen | Early window, round 4 (left) and 4b (right) |
|---|---|
| ![Title, round 4b](007-loading-and-title-screen/round4b/title.extruded.webp) | ![Early window, round 4 and 4b](007-loading-and-title-screen/round4b/early-window.before-after.webp) |

![Loading, round 4b](007-loading-and-title-screen/round4b/loading.en.webp)

Clips: [title, keyboard](007-loading-and-title-screen/round4b/title.keyboard.mp4) ·
[loading](007-loading-and-title-screen/round4b/loading.en.mp4) ·
[early window, 20 fps](007-loading-and-title-screen/round4b/early-window.20fps.mp4) ·
[French loading still](007-loading-and-title-screen/round4b/loading.fr.webp).

The **tile** question (D12) was not clear. The tiles are the hexagonal buttons (Play, Singleplayer,
Options…), and D12 is only about their surface:

![The same buttons in the three looks](007-loading-and-title-screen/round4b/tiles-explained.webp)

## Decisions needed

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | Loading screen look (scene) | (a) A · Night Shift; (b) B · Maquette; (c) mix | **Decided (round 4): (a) Night Shift**, unchanged, with the banner's title colours and the D16 card |
| D1b | UI direction over the scene (round 2) | A Honeycomb; B Drafting sheet; C Launcher continuity; D Shift board; E Model studio; or a mix | **Decided (round 3): A Honeycomb layout in C's launcher colours**; from round 4 for the title screen only (loading is D1) |
| D2 | Title screen layout (round 1) | (a) A · Control Room; (b) B · Maquette Hero | superseded by D1b |
| D3 | How to take over the early window | (a) own provider jar; (b) keep Drippy + FancyMenu; (c) Simple Custom Early Loading + APNG | **Decided (round 3): (a), 20 fps, showing the assembly line** |
| D9 | Web-rendered menus | (a) native screens, TesseraUI for menus/GUIs; (b) MCEF/WebGUI for all menus; (c) MCEF only for content pages | **(a)** |
| D4 | Launcher splash to cover JVM start | (a) yes, after the Electron upgrade; (b) no | **(a)** |
| D5 | Third-party art currently shipped in `config/fancymenu/assets` | (a) remove now; (b) keep until replaced | **(a)** |
| D6 | Which machines appear before their models exist | (a) tiers 0–3 as teasers, mocks replaced as 005 models land; (b) only released machines | **Decided (2026-11-23): (a)**: both screens show the tier 0–3 mocks from Arffornia_Assets |
| D7 | Small "Mojang Studios" credit on the loading screen | (a) keep, small; (b) remove | **Decided: the Usage Guidelines disclaimer on every screen with the brand** (round 3); the title keeps the vanilla copyright line |
| D10 | Early-window sheet size | (a) 1:1, 60 frames, now 480×288 cells in a 2880×2880 sheet (33 MB VRAM, round 4 framing fix); (b) 640×240, 30 frames at 10 fps logic, held 2 ticks (18 MB); (c) 427×240 upscaled (25 MB, soft) | **(a)** for the first build; switch to (b) if a low-end report shows a slow first frame |
| D11 | Title background colour | (a) the night render graded to plum in the screen (no extra render); (b) a dedicated "launcher" look in the renderer | **(a)** now; (b) once the machine art direction is picked and the scene is re-rendered anyway |
| D12 | Title tile treatment (round 4) | (a) extruded; (b) machined; (c) glass | **Open: re-asked with a picture (round 4b).** Default **(a)**: reads as physical blocks next to the iso machines, the reviewer's pick, plain textures in game; glass needs a blur pass per tile and lowers text contrast |
| D13 | Where the title splash's MOTD comes from | (a) line 2 of the server-list ping, cached to disk; (b) a website endpoint | **Decided (round 4b): (a).** No copy of the MOTD ships in the mod: with no cache yet, the splash shows the banner tagline (same rule as D18). `motd.yml` in Provisioning stays the only source |
| D14 | Splash colour | (a) vanilla yellow, MOTD colour tags stripped; (b) keep the MOTD's colours | **Decided (round 4b): (a)**: the yellow is what makes it read as the vanilla splash; MOTD colours are tuned for the server list |
| D15 | Splash size | (a) at most 460 px wide, two lines over 28 characters; (b) vanilla's scale only | **Decided (round 4b): (a), set to 380 px** after "le MOTD est peut-être un poil gros" (cap height ≥ 15 px): at 1080p vanilla's scale gives a ~600 px diagonal across the menu (review) |
| D16 | Variety on the loading screen | (a) "Did you know?" card, one machine close-up per tip, 8 s each, Night Shift scene unchanged; (b) the main camera visits each machine as it powers on; (c) text tips only | **Decided (round 4b): (a)**: variety without touching the scene Brian wants kept; (b) would change Night Shift |
| D17 | Keyboard navigation | (a) spatial (nearest tile within ±60°, upper on a tie), Play pre-selected, hover and keys share one selection; (b) a fixed ring order | **Decided (round 4b): (a)**: arrows go where the tile is; works for any future tile layout |
| D18 | Early-window line under the title | (a) the MOTD cached by the last title screen, the banner tagline on first launch; (b) the tagline always | **Decided (round 4b): (a)**: same message as the title splash and the server list, no network before Minecraft starts |
| D8 | UI test cadence | (a) label `ui` + nightly; (b) every PR | **Decided (2026-11-23): (a)**: `ui-tests.yml` |

## Implementation (2026-11-23)

Built from the decided rounds (D1 Night Shift scene, D1b honeycomb in launcher colours, D3 own provider at
20 fps, D4 launcher splash, D7 disclaimer, D9 native, D10–D18 as recommended or decided, D6 (a) and D8 (a) confirmed on 2026-11-23). The owner tests the PRs in one batch.

| Part | Where | PR | What it does |
|---|---|---|---|
| Baked inputs | Arffornia_Assets | [Assets#9](https://github.com/Arffornia/Arffornia_Assets/pull/9) | `early/line.mjs` sheet (60 × 480×288, 20 fps), `early/window-line.mjs` layers at 1x and 2x, `ui/title/background.mjs` (night factory graded to plum, D11 a). The Assets pipeline is the baker (item 2); the mod vendors its outputs |
| Early window | Arffornia_Mods `earlywindow/` | [Mods#87](https://github.com/Arffornia/Arffornia_Mods/pull/87) | `arffornia-earlywindow.jar`, `ArfforniaEarlyWindow extends DisplayWindow`, round 4b layout, live EN/FR text from `options.txt`, MOTD line (D18), monotonic bar from FML's progress bars, `FIRST_FRAME` stdout marker, `testClock`. Verified in a real dev client |
| Title screen | Arffornia_Mods `client/screen/title/` | [Mods#88](https://github.com/Arffornia/Arffornia_Mods/pull/88) | `ArfTitleScreen` via `ScreenEvent.Opening`: honeycomb, extruded tiles (D12 a), MOTD splash (D13–D15), spatial keys (D17), server ping of the first listed server, progression card, 3 s timeouts |
| Screen tests | Arffornia_Mods | [Mods#89](https://github.com/Arffornia/Arffornia_Mods/pull/89) | `make screens`: layer 1 (provider alone) + layer 2 (`clientScreens` dev run, EN/FR, GUI 2 and 4), baselines, 1 % limit, `ui-tests.yml` (D8 a) |
| Launcher splash | Arffornia_Launcher_V.5.2 | [Launcher#107](https://github.com/Arffornia/Arffornia_Launcher_V.5.2/pull/107) | Night Shift canvas with the "Did you know?" card (D16), 854×480 at the early window's place, hides on `FIRST_FRAME`, exit or 60 s |
| Shipping | Arffornia_Provisioning | [Provisioning#65](https://github.com/Arffornia/Arffornia_Provisioning/pull/65) | `config/fml.toml`, provider jar in the launcher list, FancyMenu, Drippy and Melody removed. Merged only after the Mods PRs and a release |

Differences from the design above, on purpose:

- **One implementation, no fallbacks** (owner rule): no `arffornia-earlywindow.toml` (`direction`, `maxFps`,
  `reducedMotion`), no `titleScreen.enabled` switch back to vanilla, no fallback to FML's stock elements.
- **No power-on timeline** in the early window: the decided round 4b window is one baked loop of the whole line.
- **Title diorama is the baked render**, not real-time block models: the tier 0–3 machines are not blocks yet (D6).
- **Cards**: Play joins the first server of `servers.dat` (written by the launcher, so it follows the chosen
  environment); no Multiplayer or Realms tile (owner, 2026-11-23). The Milestones tile shows the open stage's
  milestones against its threshold with the mock-up's bar, from `GET /players/{uuid}/progression/state`. The
  News tile shows the latest headline from `GET /api/news/latest`
  ([Website#180](https://github.com/Arffornia/Arffornia_Website/pull/180)), cached in
  `<game>/arffornia/news.json`, and opens its page; offline it shows the cache or a link to `/news`.
- **Fonts**: as on the mock-ups: Montserrat (OFL, TTF in Arffornia_Assets `ui/fonts/`) for tiles, status lines,
  key hints and footer; Chakra Petch for the brand block (eyebrow, wordmark, tagline).
- **Launcher splash** opens when MCLC spawns Java (its `arguments` event), after MCLC's own asset check, so a
  first install does not hit the 60 s timeout. The "Did you know?" card is only in the launcher splash.

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Remove other-modpack art from the FancyMenu config | Provisioning | No third-party logo/background in `config/launcher/storage/config/fancymenu/assets`; neutral placeholder | S |
| 2 | `scene.json` + baker (Blockbench → iso sprites and clip sheets, 1× and 2×) | Mods | Bakes the 6 tier 0–3 machines; stale-output check in CI; atlas report ≤ 64 MB | M |
| 3 | `arffornia-earlywindow` subproject: provider shell | Mods | `extends DisplayWindow`, selected by `earlyWindowProvider = "arffornia"`; reflection guarded, falls back to stock elements on error; logs `FIRST_FRAME` | M |
| 4 | Provider renderer: layers, clips, belts, items, glows, text, progress mapping, power-on timeline, i18n, `testClock` | Mods | Layer-1 visual test matches approved stills of D1 in EN/FR | L |
| 5 | Provider frame rate and handoff polish | Mods | ≥ 50 FPS before handoff (or documented 20 Hz), no flash at handoff, overlay fade into title | S |
| 6 | `ArfTitleScreen` (D2) with live diorama and menu | Mods | Opens instead of `TitleScreen`; all vanilla actions work; real models; EN/FR fit at scales 2–4; 60 FPS budget | L |
| 7 | Title screen cards: server status, player progress, news | Mods + Website | 3 s timeouts, cache, offline state; no blocking on the render thread | M |
| 8 | Screen tests: layer 1 + layer 2 hooks, `shotdiff`, baselines, `ui-tests.yml` | Mods | CI job uploads contact sheet and diffs; fails on a 1 % change; `GL_RENDERER` asserted | M |
| 9 | Launcher splash + handoff on `FIRST_FRAME` | Launcher | Splash plays from click to first game frame, crossfade ≤ 300 ms, timeout 60 s; EN/FR | M |
| 10 | Ship `fml.toml` and the provider jar; drop Drippy/FancyMenu | Provisioning | Fresh install boots with the new screens; mods removed from both mod lists | S |
| 11 | Perf measurement and manual checklist pass on Windows, Linux, macOS arm64 | all | Table of boot timings stock vs ours; checklist ticked | S |

Order: 1 now; 2–5 (loading) and 6–7 (title) in parallel once D1–D3 are answered; 8 with
the first of them; 9–10 last.

## Round 5 (2026-12-24): one assembly line everywhere

The drawn factory of the rounds above is replaced by the real Smelter and Assembler models. The scene lives in
Arffornia_Assets `scenes/assembly-line/` and `tools/scenes/assembly-line/`; `build.sh` makes the files of every place.

- **What it shows.** Iron ingots go into the Smelter, steel goes into the Assembler, gears leave in crates. Both
  recipes exist in the game (`smelter/blister_steel`, `assembler/steel_gear`). The picture simplifies them: the
  charcoal stays in its bin, and the Assembler takes one ingot instead of three and a cogwheel.
- **Launcher splash.** A video and its still replace the canvas engine; the still is shown under reduced motion.
  The line runs from the first moment: the start "at rest" of the player experience above is dropped.
- **Early window and title screen.** Replaced the same day by round 6. The line had been planned here as a loop of baked
  pictures, 10 per second.
- **Check.** `check.mjs` follows every item over the whole loop and fails when one appears, disappears or jumps in
  plain view, join included.

## Round 6 (2026-12-24): the loading window shows the menu's place

[Mods#329](https://github.com/Arffornia/Arffornia_Mods/pull/329) replaces the factory line of the early window. Going from
loading to the menu now feels like one place.

- **What it shows.** The place saved by the title menu, framed closer, under the loading screen's own logo, wordmark,
  line of the day or tagline, thin bar and texts, which keep their look from before Mods#329 (owner, 2026-12-29,
  [Mods#389](https://github.com/Arffornia/Arffornia_Mods/pull/389)). Smoke, embers and belts move. When the menu is
  ready, the bar says so, these leave and the place glides to the menu's framing.
- **Settings.** It follows the language, the still panorama and the hidden splash options. Without its pictures it shows a
  plain night background, the name and the progress.
- **One source.** `TitlePen` and `TitleScenery` draw both. `earlywindow/build.gradle` copies them, the pictures and the
  fonts into the early window jar at build time. The old factory scene is deleted.
- **Fade.** NeoForge's overlay drew a black quad over the window during its fade; `LoadingOverlayFadeMixin` fixes it.
- **Launcher.** The launcher splash shows this window's first picture, so the player sees one loading screen
  ([Launcher#192](https://github.com/Arffornia/Arffornia_Launcher_V.5.2/pull/192)). The website and the GitHub banner keep round 5.

| Measure, 1 machine | Before | After |
|---|---|---|
| Launch to menu, median of 8 starts, before the review fixes | 17.56 s | 17.50 s |
| GPU memory at the menu | 273 MB | 237 MB |
| Early window jar | 1.43 MB | 3.65 MB |

Not verified: the full pack, a weak GPU, Windows and macOS.
