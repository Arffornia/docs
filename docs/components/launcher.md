# Launcher

**Repo:** [Arffornia_Launcher_V.5.2](https://github.com/Arffornia/Arffornia_Launcher_V.5.2) ·
**Stack:** Electron, electron-vite, Vue 3, Pinia, vue-i18n (plain JavaScript)

The desktop app players install. It signs the player in with Microsoft, installs a Java 21
runtime, the NeoForge installer and the modpack, then starts Minecraft 1.21.1. It also shows
shop, ranking and server-status data, the progression graph, and lets players browse and install shaders.

```mermaid
flowchart LR
  subgraph Renderer [Renderer · Vue 3]
    Pages --> Stores --> API[arffornia / modrinth / mcstatus clients]
  end
  Renderer -- "window.api (preload)" --> IPC
  subgraph Main [Main process]
    IPC[IPC handlers] --> MC[minecraftManager] & SH[shaderManager] & AUTH[msAuthManager]
    MC --> NJ[nexus_java] & NM[nexus_mods] & NF[NeoForge downloader] & MCLC[minecraft-launcher-core]
    AUTH --> MSMC[msmc] & NS[nexus_saver]
  end
```

## Talks to

| What | Where | Notes |
|---|---|---|
| Website API, reads | `arffornia.com/api/…` profile, rankings, shop, launcher images | no auth |
| Website API, crash reports | `POST /api/crash-reports` | sent when the player accepts |
| Mod list and files | `Arffornia_Provisioning` `config/launcher/` on GitHub `main` | synced by `nexus_mods` |
| Which pack to install | `config/packs.json` in Provisioning, one entry per environment | read by `main`; not by 0.1.19, the last release |
| Mods | CurseForge, Modrinth, GitHub releases | addresses come from `modList.lock.json`; only what the lock lacks is resolved live |
| Java runtime | Azul API and CDN, via `nexus_java` | |
| Minecraft | Mojang, NeoForge Maven, Microsoft / Xbox login (msmc) | |
| Updates | GitHub Releases of the launcher (electron-updater) | |

## Develop

```bash
npm ci
npm run dev      # electron-vite dev
make check       # lint + format check + architecture guards + tests + build
```

Game data lives in a per-user folder: `%LOCALAPPDATA%\Arffornia`,
`~/Library/Application Support/Arffornia` or `~/.local/share/arffornia` (`src/main/dataDir.js`).

## Hardening

The renderer runs in a sandbox with context isolation and a content security policy. The main process validates IPC
calls. Session tokens are stored with Electron's `safeStorage`. Installers are not signed yet.
