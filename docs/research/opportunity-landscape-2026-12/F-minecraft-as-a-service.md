# Chapter F: Minecraft as a service

Research date: 2026-12-02. Tags: [HIGH] primary read, [MED] secondary or search-summary, [LOW] inferred.
Method note: the Mojang commercial guidelines and EULA pages timed out on fetch. Legal statements below come from search summaries and must be re-read on minecraft.net before any decision.

## 1. Market

### Panels

| Panel | Facts | Source | Conf |
|---|---|---|---|
| Pterodactyl | Still the default for hosters. Panel plus Wings daemon, Docker based. Needs Docker and Linux networking skills. | https://mineguard.pro/en/blog/pterodactyl-vs-crafty-vs-mcsmanager-2026 | MED |
| Pelican | Started as a Pterodactyl fork, now claims to go beyond it: roles and permissions, webhooks, passkeys, first-party plugin system, tags instead of nests, web installer. Vendor page. 1.0 status unclear, sources conflict (37 betas vs a tag from Aug 2026). | https://pelican.dev/docs/comparison | HIGH for features, LOW for maturity |
| Crafty Controller 4.x | Python, runs game processes natively. Panel roughly 300-400 MB per one blog estimate. | https://mineguard.pro/en/blog/pterodactyl-vs-crafty-vs-mcsmanager-2026 | LOW |
| MCSManager 10.x | Node.js, no Docker required, roughly 100-200 MB for web plus daemon per one blog. Chinese origin. | same | LOW |
| PufferPanel 3.x | Go, aimed at small networks. No detailed 2026 comparison found. | https://alternativeto.net/software/pufferpanel/ | LOW |
| AMP (CubeCoders) | Proprietary, paid, Windows and Linux. | https://alternativeto.net/software/application-management-panel-amp-/ | LOW |

None of these is Kubernetes-native. They schedule containers or processes on their own nodes. For our cluster they would duplicate the scheduler, so they matter as a benchmark of UX, not as a tool to adopt.

### Hosting business models
- Aternos: free, funded by ads. Official support page says advertising pays for servers, staff and development. A staff post says 100% ad funded. Free tier limits modpack customization and can queue at startup. [HIGH] https://support.aternos.org/hc/articles/360034748092 , https://board.aternos.org/thread/50267-announcing-exaroton/
- Exaroton: same company (Aternos GmbH), paid, ad-free, pay for runtime hours with credits, server auto-sleeps and starts on join, one-click modpacks (over 500 listed on its site per a search summary). Concrete credit prices: not found. One blog says 1 GB for 1 hour is 1 credit, unverified. [MED] https://exaroton.com
- Minehut: free tier 1 GB RAM, 10 slots, 1 backup, limits conflict across sources (2 GB RAM and 4 h per day on another blog). Ad and monetization details not verified. [LOW]
- CurseForge Servers: CurseForge itself launched one-click modded hosting with friends, which is the direct competitor for "private server of a pack". [MED] https://blog.curseforge.com/the-easiest-way-to-play-modded-minecraft-with-your-friends-curseforge-servers-are-here/
- Commercial hosts (Apex, GameServerKings, G-Portal, Shockbyte, Winternode): ATM10 sold at 8-12 GB plans. Prices not collected. [MED]

### Kubernetes operators and controllers

| Project | State | Source | Conf |
|---|---|---|---|
| itzg/docker-minecraft-server + minecraft-server-charts | The de facto image and Helm chart. Supports Forge/NeoForge via env. The Kubernetes docs show example values with 4Gi request and 6Gi limit, with no stated rationale. MEMORY env makes the JVM allocate that heap up front. | https://mintlify.com/itzg/docker-minecraft-server/deployment/kubernetes | MED |
| itzg/mc-router | 984 stars. Routes by hostname, scale 0 to 1 for StatefulSets. | https://github.com/itzg/mc-router | HIGH |
| Shulker (jeremylvln) | 414 stars, 1,324 commits, 10 open issues, AGPL-3.0, author says commercial use requires contacting them. Targets Paper, Velocity, BungeeCord. No NeoForge or Forge mention. One source shows last push March 2026. | https://github.com/jeremylvln/shulker | HIGH repo, LOW for NeoForge fit |
| JamesLaverack/kubernetes-minecraft-operator | Apache-2.0, simple MinecraftServer CRD, unofficial. | https://pkg.go.dev/github.com/jameslaverack/minecraft-operator | MED |
| kmdkuk/MCing | Operator with kind quickstart. Activity unknown. | https://github.com/kmdkuk/mcing | LOW |
| Agones | Fleet, GameServer, allocation, Packed scheduling. Version claims conflict: v1.60.0 on 2026-08-12 vs v1.61.0 on 2026-09-24 from tutorial blogs. Nothing found about Minecraft Java on Agones in 2026. Built for ephemeral match-based servers, not persistent worlds. | https://agones.dev/site/docs/advanced/scheduling-and-autoscaling/ | MED |

Takeaway: nothing off the shelf handles "NeoForge modpack, per-tenant world, progression hooks" as a CRD. A small Go operator that wraps a StatefulSet, PVC, mc-router annotation and a site webhook is the gap. [LOW inferred]

## 2. Could Arffornia offer "your own private Arffornia server"?

### Legal
- Mojang Commercial Usage Guidelines were updated to give community servers more flexibility. The section requiring server purchases to go to covering operating costs was removed. Mojang says running a business is fine within the rules. The test is now whether something sold gives a competitive gameplay advantage or harms another player. Date of the update not confirmed in what I read. [MED] https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated (search summary only, fetch timed out)
- Older coverage: access fees allowed if the same for everyone, cosmetics allowed, gameplay-affecting items forbidden. That is the 2016-2020 era and may be superseded. [STALE - 2016/2020] https://www.pcgamer.com/why-minecrafts-new-eula-is-good-for-the-community
- The EULA also says Mojang can withdraw the permissions at any time. [MED] https://minecraft.net/eula
- Not found: what the current guidelines say about a third party renting out servers (a hosting provider), and whether the buyer, not Arffornia, must hold the Minecraft license. This needs a read of the primary text and probably the Mojang contact form. Do not launch anything paid before that.
- Mod licenses: All The Mods publishes packs as All Rights Reserved on CurseForge only, with specific files listed. JourneyMap forbids re-hosting and bundling. Modrinth puts license compliance on the pack author. AE2 says it can be freely redistributed in a non-commercial pack. Hosts typically pull packs from CurseForge by one-click install rather than redistribute files. Mekanism upstream license: not confirmed in this research. [MED] https://allthemods.github.io/alltheguides/about/license/ , https://journeymap.readthedocs.io/en/latest/about/licensing/ , https://appliedenergistics.org/download
- Implication [LOW inferred]: a commercial private-instance offer needs a per-mod license audit across ~200 mods. Any mod with a non-commercial clause (AE2's wording is explicit) conflicts with a paid offer. This alone may kill a paid version.
- Not legal advice. French consumer law and VAT for a paid digital service were not researched.

### Cost per instance
- Memory: an instance of this pack needs an 8 GB heap, and a safe container limit is 10-12 Gi. One source recommends (Xmx + MaxMetaspaceSize + thread stacks + MaxDirectMemorySize) x 1.25. ATM10 hosting pages say 8-12 GB. [MED] https://oneuptime.com/blog/post/2026-02-09-container-memory-overhead-java-kubernetes/view
- On 16 GiB workers that is one instance per worker, with system reserve. A worker already died of RAM pressure in Nov 2026. So capacity is a handful of instances at best, and prod competes for the same nodes.
- Sleep-on-idle (mc-router scale to zero) is what makes a private-instance model plausible. Exaroton uses exactly this. Cold start for the full pack is unmeasured (see chapter E).
- Euro cost per instance-month: not computed. No VM or power prices were collected. Cheaper than renting is unlikely given 10 GiB of RAM per tenant.
- Storage: world size per instance and backup cost not measured.

### What would be original vs existing hosts
- Existing hosts already sell ATM10, CurseForge servers, and one-click packs. Selling the same thing is not original.
- Original angle [LOW inferred]: a private instance whose progression state (milestones, Space Elevator deliveries per the owner's design notes) is synced to the Arffornia site and Keycloak identity, with leaderboards and shared tech-tree progress across private worlds. No host offers a site-integrated progression layer for a custom pack.

### Verdict (realistic)
- Do not launch a paid product. Reasons: per-tenant RAM of 10-12 Gi on 16 GiB workers, unresolved legal check on selling access and on non-commercial mod clauses, no evidence of demand, and a competitor with the same pack-install workflow (CurseForge Servers).
- Reasonable small version: invite-only "friends instance" for existing community members, free or at cost, max 1-2 running at a time, sleeping when idle, behind the same Velocity and Keycloak, with progression synced to the site. This is a platform lab, and it tests the operator and sleep mechanics that the main server also benefits from.
- Revisit a paid tier only if the player base appears and the license audit comes back clean.

## Ideas / labs for Arffornia

Scores 1-5. Risk: higher means riskier.

### F1. Arffornia instance operator (Go): StatefulSet + PVC + router annotation + site webhook
A small controller with a CRD `ArfforniaInstance` (owner, pack version, size, sleep policy). Generates the StatefulSet, PVC, mc-router annotations, backup schedule, and reports state back to the Laravel site. Compare against writing Helm values per instance and against Shulker.
Measures: time to create an instance, resources per instance, reconcile reliability, lines of code vs Helm approach.
Impact 3, Effort 4, Risk 3, Originality 4.

### F2. Private friends instance pilot with scale-to-zero
Two instances, invite only, sleeping at idle, progression events mirrored to the website. Run for a month with real friends.
Measures: boot-to-join time, idle ratio, RAM headroom on a 16 GiB worker with prod running, number of OOM or eviction events, player feedback.
Impact 3, Effort 3, Risk 3, Originality 4.

### F3. Pack license audit tool
Script that reads the modlist and fetches each mod's license from Modrinth and CurseForge APIs, flags ARR, non-commercial, and unknown. Output: a table that settles whether any commercial offer is even possible and what attribution the launcher needs.
Measures: number of mods per license class, count of blockers.
Impact 4, Effort 2, Risk 1, Originality 3.

### F4. Panel UX benchmark, not adoption
Spin up Pelican on a throwaway VM, use it for one day, steal the UX ideas for the site's server dashboard. Do not run it in prod.
Measures: features users would actually want, RAM of panel plus daemon.
Impact 1, Effort 1, Risk 1, Originality 1.

### F5. Agones feasibility spike for event servers
Only if a minigame or event mode is planned. Test Agones Fleet with a trivial Minestom or Pumpkin game server and an allocation API driven from the site. Likely to conclude that Agones is overkill for a persistent-world project.
Measures: allocation latency, overhead pods and RAM of Agones controllers on a small cluster.
Impact 2, Effort 4, Risk 2, Originality 3.

## Not found
Exaroton credit prices, Minehut monetization details, current Mojang rules for third-party server rental, EULA text on commercial hosting, Shulker NeoForge support, Mekanism upstream license, cost per instance in euros, any measured demand.

## Sources
All accessed 2026-12-02. (summary) means seen only through search-result summaries.
- https://mineguard.pro/en/blog/pterodactyl-vs-crafty-vs-mcsmanager-2026 (summary)
- https://pelican.dev/docs/comparison
- https://alternativeto.net/software/pufferpanel/ (summary)
- https://alternativeto.net/software/application-management-panel-amp-/ (summary)
- https://support.aternos.org/hc/articles/360034748092 (summary)
- https://board.aternos.org/thread/50267-announcing-exaroton/ (summary)
- https://exaroton.com (summary)
- https://blog.curseforge.com/the-easiest-way-to-play-modded-minecraft-with-your-friends-curseforge-servers-are-here/ (summary)
- https://mintlify.com/itzg/docker-minecraft-server/deployment/kubernetes (summary)
- https://github.com/itzg/mc-router
- https://github.com/jeremylvln/shulker
- https://pkg.go.dev/github.com/jameslaverack/minecraft-operator (summary)
- https://github.com/kmdkuk/mcing (summary)
- https://agones.dev/site/docs/advanced/scheduling-and-autoscaling/ (summary)
- https://www.minecraft.net/en-us/article/commercial-usage-guidelines-updated (summary, fetch timed out twice)
- https://www.pcgamer.com/why-minecrafts-new-eula-is-good-for-the-community (summary)
- https://minecraft.net/eula (summary, fetch timed out)
- https://allthemods.github.io/alltheguides/about/license/ (summary)
- https://journeymap.readthedocs.io/en/latest/about/licensing/ (summary)
- https://appliedenergistics.org/download (summary)
- https://oneuptime.com/blog/post/2026-02-09-container-memory-overhead-java-kubernetes/view (summary)
