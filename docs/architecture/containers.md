---
type: reference
status: current
audience: [contributor, admin, agent]
owner: docs-agent
reviewed: 2026-12-29
sources: [architecture/arffornia/views/containers.yaml]
---

# Containers

!!! warning "Production is off (since 2026-12-28)"
    The private beta is played on staging; `arffornia.com` answers with a closed page. This page describes the
    production design ([infra#225](https://github.com/TheGostsniperfr/infra/pull/225), decided 2026-12-25).

What runs in production for Arffornia, and what talks to what (C4 level 2). The level above is
the [system context](context.md).

[![Container view of the Arffornia production runtime](../assets/diagrams/containers.light.png#only-light)](../assets/diagrams/containers.light.drawio.svg)
[![Container view of the Arffornia production runtime](../assets/diagrams/containers.dark.png#only-dark)](../assets/diagrams/containers.dark.drawio.svg)

| Entry | Path |
|---|---|
| Players | `play.arffornia.com:25565` (DNS-only) → router → MetalLB → **Velocity proxy** (modern forwarding) → **arcane** server |
| Browsers | `arffornia.com` is DNS-only: router → **Envoy Gateway** → website (nginx + php-fpm, Laravel 13). `map.arffornia.com` goes through Cloudflare → Envoy → BlueMap web, which reads tiles from the NAS and proxies the arcane live map |
| Vote sites | router → NuVotifier on the proxy → Arffornia plugin → website API |
| Game server to website | in-cluster Service URL, Sanctum service account with role `reward_service`: player, progression, teams, rewards (`/api/rewards/pending`, `/api/rewards/{id}/claim`) |
| Staff | Argo CD, Vault and Grafana sign in with Keycloak (Arffornia ID). Players never use Keycloak |

Background work: Argo CD syncs manifests, vault-secrets-operator turns Vault paths into Secrets,
a backup sidecar archives the world to the NAS every day, Prometheus scrapes the server and
Alertmanager notifies Discord, Postgres and Keycloak back up to Garage.

Not drawn: staging, the test slot and the playtest slots (an Environments view is planned),
the `nexus` server (deployed, but Velocity does not route to it), mc-monitor.

Gaps found in the code are marked `Gx` on the diagram: the website is not behind Cloudflare, one
Vault role for every namespace, no network policies in the production namespaces, an old
credential in git history, an unused database secret on the server.

## Changes since the first version (2026-10-29)

- The mod no longer reads the website database: rewards go over the website API.
- Server and proxy call the website on its in-cluster Service, not through the public hostname.
- Keycloak added; website 0.4.5 on Laravel 13 and PHP 8.5; Prometheus scrapes every 15 s.
