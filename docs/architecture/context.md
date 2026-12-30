---
type: reference
status: current
audience: [player, admin, contributor, agent]
owner: docs-agent
reviewed: 2026-12-16
sources: [architecture/arffornia/views/context.yaml]
---

# System context

Who uses Arffornia, and which outside systems does it depend on (C4 level 1)? Arffornia has two
parts: the **launcher and game client** on the player's PC, and the **services** on the homelab
(website, proxy, game server, map, Arffornia ID). What runs inside the services is the
[container view](containers.md).

![System context of Arffornia](../assets/diagrams/context.light.png#only-light)
![System context of Arffornia](../assets/diagrams/context.dark.png#only-dark)

| Who or what | Why Arffornia needs it | Called by |
|---|---|---|
| Players, visitors | play, browse the site, vote, buy coins (nothing is on sale today) | |
| Staff | admin pages, Argo CD, Vault; sign in with Arffornia ID (Keycloak) | |
| Contributors and agents | change everything through GitHub | |
| Microsoft sign-in | Microsoft account, Xbox Live, Minecraft ownership and profile | launcher, website |
| Mojang session server | session join and the proxy's check | game client, proxy |
| GitHub | code, CI, mod list, Arffornia jars, launcher updates, container images | launcher, servers, Argo CD |
| Mod hosts | CurseForge through `api.curse.tools`, and Modrinth | launcher, server config-updater |
| Java and game files | Azul JRE, NeoForge installer, Mojang libraries | launcher |
| Vote sites | push votes over Votifier; the website checks serveurs-minecraft.org | |
| Cloudflare | DNS; proxy for `map`, `www` and staff tools. `arffornia.com` itself is DNS-only | browsers |
| Stripe | Arff packs (off unless `PAYMENTS_ENABLED`) | website; Stripe calls the webhook |
| Discord | crash-report and alert webhooks, chat bridge bot | website, Alertmanager, game server |
| Let's Encrypt | TLS certificates (DNS-01 on Cloudflare) | cert-manager |
| Gmail SMTP | Arffornia ID mail | Keycloak |

Facts come from infra@66962ae, Arffornia_Website@ddab672, Arffornia_Launcher_V.5.2@ff15f16,
Arffornia_Proxy@177950e and Nexus_Mods, read on 2026-12-16. Two links are inferred, not read
in code: the proxy's `hasJoined` call and the chat bot's Discord gateway connection.
