---
type: explanation
status: current
audience: [player, admin, contributor, agent]
owner: docs-agent
reviewed: 2026-12-16
---

# Arffornia

Arffornia is a modded Minecraft server (NeoForge 1.21.1, about 330 mods) built around a
**progression inspired by Satisfactory**: milestones delivered in a Space Elevator, and shared
Arffornia machines that gate the big milestones of each mod, so every mod stays worth playing.
Alternative recipes reward players who combine mods, without ever forcing them to. Players
install a custom launcher, sign in with Microsoft and join through a proxy; a website handles
accounts, the shop, votes and the progression editor. Everything runs on a Kubernetes homelab
managed with GitOps.

## Start here

<div class="grid cards" markdown>

-   **Player**

    ---

    You play, or might. How do I join, and what do I do tonight?

    [Start the player path](start/player.md)

-   **Admin**

    ---

    You run the server or design the game. Where is the truth, and how do I change the game safely?

    [Start the admin path](start/admin.md)

-   **Contributor**

    ---

    You change code, content, art or docs. Where do I commit, and how do I test?

    [Start the contributor path](start/contributor.md)

-   **Agent**

    ---

    You are an AI agent with a ticket. Which rules apply, and what proves you are done?

    [Start the agent path](start/agent.md)

</div>

## The picture

[![System context of Arffornia](assets/diagrams/context.light.png#only-light)](assets/diagrams/context.light.drawio.svg)
[![System context of Arffornia](assets/diagrams/context.dark.png#only-dark)](assets/diagrams/context.dark.drawio.svg)

Click the picture for the full-size version.

Who uses Arffornia and what it depends on. A stage map of the progression will replace this
picture once the game data is pinned in this repo. Next: [what runs inside](architecture/containers.md),
the [ecosystem picture](assets/ecosystem.light.svg) of every project, or [where to commit](architecture/repositories.md).

## Status

| | |
|---|---|
| Current milestone | Beta 1 |
| Plan | [GitHub project 4 "Arffornia Planning"](https://github.com/orgs/Arffornia/projects/4) |
| Owner decisions | [Decision log](decisions/log.md) |
| Releases | [mod](https://github.com/Arffornia/Arffornia_Mods/releases), [launcher](https://github.com/Arffornia/Arffornia_Launcher_V.5.2/releases), [modpack](https://github.com/Arffornia/Arffornia_Provisioning) |
| Game data and completability proof | not pinned in this repo yet; see the [completability report](specs/017-progression-model/completability.md) of the current tree |

## I want to…

| I want to… | Read |
|---|---|
| Play tonight, alone or with friends | [Player path](start/player.md) |
| Change the progression | [Admin path](start/admin.md), [spec 019](specs/019-progression-editor-and-stats.md) |
| Add a machine | [Spec 002](specs/002-machine-framework.md), [spec 028](specs/028-first-arffornia-materials.md) |
| Add a mod | [Spec 011](specs/011-mod-intake.md), [content delivery](architecture/content-delivery.md) |
| Deploy or roll back | [Runbooks](runbooks/index.md), [ADR-0016](decisions/0016-playtest-slots.md) for test slots |
| Find out why something is the way it is | [Records](records/index.md) |
| Report a bug | the issue tracker of the [repository](architecture/repositories.md) concerned |

## At a glance

| | |
|---|---|
| Game | Minecraft 1.21.1, NeoForge 21.1.172, Java 21, 327 server mods <!-- Provisioning config/server/modList.json; infra k8s/config/arffornia/server/base/config.yaml:25 (NeoForge), values.yaml:9 (Java 21 image) --> |
| Website | Laravel 13, PHP 8.5, Postgres 17 <!-- Arffornia_Website composer.json; infra k8s/config/postgres/postgres-cluster.yaml --> |
| Launcher | Electron 45, Vue 3 <!-- Arffornia_Launcher_V.5.2 package.json --> |
| Platform | Kubernetes, Argo CD, Vault, Envoy Gateway, Longhorn, Garage S3, Prometheus <!-- infra k8s/apps --> |
| Environments | production, staging, a test slot and three playtest slots <!-- infra k8s/apps/arffornia/staging.yaml, playtest/ --> |
| Players | French and English |
