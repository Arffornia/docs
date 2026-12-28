# Repositories

| I want to change… | Commit in | Ships by |
|---|---|---|
| A web page, the shop, votes, the API, the progression editor | `Arffornia_Website` | image → Argo CD |
| The launcher UI, login, game install | `Arffornia_Launcher_V.5.2` | tag → GitHub Release → auto-update |
| Machines, progression, recipes in game | `Arffornia_Mods` | merge → rolling `edge` → private beta at next restart and launch; tag → release → full pack |
| Vote forwarding | `Arffornia_Proxy` | tag → release → proxy mod list |
| Which mods and configs servers and players get | `Arffornia_Provisioning` `config/**` | merge to `main` (live, today on the private beta) |
| How mods are resolved and downloaded | `Nexus_Mods` | npm release |
| Java install, logging, settings in the launcher | `Nexus_Java`, `Nexus_Logger`, `Nexus_Saver` | npm release |
| Kubernetes, secrets, monitoring, backups | `TheGostsniperfr/infra` (`k8s/**/arffornia`) | merge → Argo CD |
| Infra login page theme | `keycloak-theme-arffornia` | image |
| These docs and the diagrams | `docs` | merge → GitHub Pages |
| Org profile, templates, shared workflows | `.github` | merge |
