# Chapter E: Tech labs

Research date: 2026-12-02. Confidence tags: [HIGH] primary source read, [MED] secondary or search-summary only, [LOW] inferred.
Method note: several pages were only visible through search summaries because fetches timed out or failed (github.com, minecraft.net, dash0.com, cncf.io on some attempts). Those are tagged [MED] at best.

## 1. Alternative server implementations

### Can any of them run NeoForge mods? No.

- FerrumC README states it does not plan to support Java plugins or mods from Paper, Spigot, Bukkit, Forge or Fabric. [HIGH] https://raw.githubusercontent.com/ferrumc-rs/ferrumc/HEAD/README.md
- Pumpkin has its own plugin system (WASM, see section 4). Bukkit/Paper plugins are not natively compatible, only via the separate PatchBukkit project. Mod loaders are not mentioned anywhere. [MED] https://botmonster.com/self-hosting/pumpkin-minecraft-server-in-rust-status/
- Minestom is a library for building custom servers without Mojang code, so there is no Forge/NeoForge loader. [MED] https://www.mintlify.com/minestom/Minestom (unofficial docs mirror)
- Structural reason, [LOW] inferred: NeoForge mods patch the vanilla Java server classes, add registries and blocks, and clients negotiate the mod list at login. A reimplementation has none of that. Conclusion: none of these can host the Arffornia pack, ever.

### Maturity table

| Project | Language | State on 2026-12-02 | Source | Conf |
|---|---|---|---|---|
| Pumpkin | Rust | 13.2k stars, 3,451 commits, 335 open issues, GPL-3.0, "under heavy development", no stable release, no tagged release visible on the repo page. Third-party wiki mentions a 0.2.0 tag on 2026-09-20, unconfirmed. Bedrock, advancements, mobs, animals, villagers all WIP. | https://github.com/Pumpkin-MC/Pumpkin | HIGH |
| FerrumC | Rust | README says "isn't actively maintained", rewrite on hold, targets 1.21.8, not production ready. Treat as dead. | https://raw.githubusercontent.com/ferrumc-rs/ferrumc/HEAD/README.md | HIGH |
| Valence | Rust | Directory listing shows last push 2025-03-11. README warns of breaking changes. No 2026 activity found. [STALE - 2025-03] | https://www.sourceforge.net/projects/valence.mirror | LOW |
| Feather | Rust | Not found. Search returned nothing relevant. | | |
| Minestom | Java | Library, listed as supporting 1.21.11 in an unofficial docs mirror. Real-world lobby projects exist: Titan, custom-lobby, BlueDragonMC. | https://www.mintlify.com/minestom/Minestom , https://github.com/OneLiteFeatherNET/titan | MED |
| Dragonfly | Go | Bedrock only, irrelevant to a Java NeoForge stack. Not researched further. | | |
| NanoLimbo / hpfxd Limbo | Java | Dedicated limbo servers, NanoLimbo advertises app size under 2 MB. | https://github.com/Nan1t/NanoLimbo | MED |

### Measured RAM/CPU vs vanilla Java

Only one quantitative source exists and it is the project's own.
- Pumpkin: starts in about 5 ms, idles near 100 MB RAM and about 0.1% CPU. Paper: about 10 s start, about 1.4 GB. Official server: about 15 s, about 1.8 GB. Conditions: Ryzen 7600X, MC 1.21.1, view distance 10, no pre-loaded world, empty world with idle players. The maintainers call the comparison unfair. No figures for busy servers. Article dated 2026-08-29. [MED] https://botmonster.com/self-hosting/pumpkin-minecraft-server-in-rust-status/
- Conflicting figures: the project benchmark page lists about 25 MB at 1 player and 27 MB at 10 players. A viral video summary claims about 2 GB and 24% CPU vs 27 MB and 1.5% CPU. An unofficial docs site says 2-4 GB for 50 players. Test conditions are unknown for all three. [LOW] https://snowiiii.github.io/Pumpkin-Website/about/benchmarks.html , https://rosetta.to/u/t3dotgg/making-minecraft-100x-faster-by-rewriting-it-in-rust?t=0 , https://www.mintlify.com/Pumpkin-MC/Pumpkin/deployment/performance
- Minestom: 310 ms startup and 2.8 MB library size on the Pumpkin benchmark page (Kotlin 2.0.0). No RAM figure found for an empty Minestom instance. [LOW] https://snowiiii.github.io/Pumpkin-Website/about/benchmarks.html
- Honest read: an idle Java lobby on a trimmed JVM will land in the low hundreds of MB, Pumpkin in the tens to 100 MB. The gap is real but the absolute savings versus one 10-12 GiB modded pod are small. Nobody has published a comparable head-to-head under load. [LOW]

### Pumpkin gaps that matter for us
Pistons, sticky pistons and block swapping are marked broken, dispensers, crafters, minecarts, lecterns and sculk sensors are unfinished (as of 2026-08-29). Fine for a lobby, unusable for survival. [MED] https://botmonster.com/self-hosting/pumpkin-minecraft-server-in-rust-status/

## 2. What they could still do for Arffornia

Hard constraint, applies to every non-NeoForge backend: the client has the full modpack installed. A non-modded backend behind Velocity must complete the 1.21 configuration phase with a modded client, and a Velocity plugin exists specifically because clients disconnect during configuration when too many known-packs are sent on heavily modded NeoForge setups. Whether a limbo or Minestom/Pumpkin backend accepts a NeoForge client handshake without a mod list match is not documented in anything I found. [LOW] This is the single biggest unknown for lobby/limbo/tutorial ideas. https://modrinth.com/mod/neovelocity (search summary)

- Lobby/hub: feasible only if the handshake works. Minestom is the best-documented fit.
- Limbo/queue during restarts: same handshake caveat. NanoLimbo or a tiny Minestom app.
- Tutorial instance: only vanilla-representable content. Mod blocks and items from Create/Mekanism/AE2 cannot exist there.
- Status/ping service: realistic and the lowest risk. Answer the server-list ping from a tiny process while the real pod is asleep or restarting. mc-router already does an "asleep" MOTD. [HIGH] https://github.com/itzg/mc-router

## 3. Proxies

| Project | Facts | Source | Conf |
|---|---|---|---|
| Velocity | Current proxy. NeoForge 1.21.1 behind it needs a forwarding mod: NeoVelocity (1.2.5 for 1.21.1), Proxy Compatible Forge (NeoForge 1.20.1-1.21.11), or NeoForged Velocity Support. One open-looking report of login timeouts with Sinytra Connector on Velocity 3.4.0-SNAPSHOT, resolution not shown. | https://modrinth.com/mod/proxy-compatible-forge , https://github.com/Sinytra/Connector/issues/1736 | MED |
| Gate (Go) | 1.1k stars, 1,724 commits, 11 open issues, Apache-2.0, claims "Runs with 10MB" (no benchmark behind it), Lite mode routes by hostname, Java and Bedrock. Docs say it works with NeoForge via Proxy-Compatible-Forge. No Velocity plugin compatibility. | https://github.com/minekube/gate , https://www.mintlify.com/minekube/gate/features/modded-servers | HIGH for repo facts, MED for modded claim |
| Infrarust (Rust) | AGPL-3.0, crate at 1.5.0, domain routing, proxy protocol, rate limiting. Server manager (start on connect, stop on idle) added in v1.3.0, providers: Local, Pterodactyl, Crafty. A Docker provider is reported missing by a secondary source. Nothing found on Kubernetes provider. | https://docs.rs/crate/infrarust/1.5.0 , https://raw.githubusercontent.com/Niki2k1/mcsm/HEAD/docs/infrarust-v2-features.md | MED |
| mc-router (Go) | 984 stars. Kubernetes autodiscovery by Service annotation, StatefulSet scale 0 to 1 on connect, idle scale-down default 10 min, asleep and loading MOTDs, `-auto-scale-wake-hold` holds login for 1.13+ clients, PROXY protocol. Forge handshake behaviour not documented. | https://github.com/itzg/mc-router | HIGH |
| lazymc, enderpearl, mc-gate | Rust wake-on-connect proxies. lazymc is the established one. | https://github.com/timvisee/lazymc | MED |

Verdict [LOW, inferred]: replacing Velocity gains nothing measurable for a small network. Gate and Infrarust are interesting as sleep/wake front doors in front of Velocity, not instead of it. No source gives measured RAM or CPU for any proxy.

## 4. Java side for the modded server

### GC choices
- Mineguard benchmark, dated 2026-04-26, single run, Ryzen 9 5950X, 64 GB, Paper 1.21.4 on Temurin 21.0.5, 200+ players, 3 hours per GC: G1 with Aikar flags 8 GB had avg pause 28 ms, p99 145 ms, max 312 ms. G1 16 GB p99 180 ms. Generational ZGC 16 GB: avg 0.18 ms, p99 0.9 ms, max 2.1 ms. G1 spent about 3.2% CPU in GC, ZGC about 5.8% concurrent. ZGC uses an estimated 10-20% more memory. Caveats: not modded, unequal heaps in the headline comparison, no MSPT, no Shenandoah numbers. [MED] https://mineguard.pro/en/blog/zgc-vs-g1gc-minecraft-java-21-benchmark
- Same article: for Forge/NeoForge it calls G1 "more battle-tested" with heavy dynamic class loading and suggests Shenandoah as a fallback if agents or class transformations break ZGC. Another guide says under 12 GB default to G1 with Aikar flags, test ZGC from 12 GB. [MED] https://www.switchbladegaming.com/minecraft/jvm-arguments/
- Never combine Aikar flags with a ZGC option, the JVM refuses to start with multiple collectors. [MED] https://github.com/KBVE/kbve/pull/9895
- Aikar flags status: a community benchmark repo argues G1 tunes itself and the heap-region flags may hurt, keep only non-heap flags. Paper docs still recommend them per a hosting guide. Conflict, no authoritative current test. [LOW] https://github.com/brucethemoose/Minecraft-Performance-Flags-Benchmarks
- Generational ZGC: introduced in JDK 21 behind `-XX:+ZGenerational`, default in 23, non-generational removed in 24 per a guide. Keep the flag explicit on 21. [MED] https://mineguard.pro/en/blog/zgc-vs-g1gc-minecraft-java-21-benchmark
- Version context: Minecraft 26.1 (2026-03-24) is the first vanilla version requiring Java 25. NeoForge 1.21.1 runs on Java 21. Whether the 1.21.1 NeoForge stack with 200 mods runs on JDK 25 was not found. [MED/LOW]

### Startup: Leyden AOT cache, CRaC, GraalVM
- JEP 483 (JDK 24): AOT class loading and linking, up to 40% faster startup on Spring PetClinic. JEP 514 (JDK 25): one-step cache creation. JEP 515 (JDK 25): AOT method profiling for faster warmup. [HIGH] https://openjdk.org/jeps/483 , https://openjdk.org/jeps/514 , https://openjdk.org/jeps/515
- ZGC was excluded from the AOT cache until JDK 26 (JEP 516) per a search summary. If we want ZGC and AOT cache together, that implies JDK 26 or later. Flag: not verified on the JEP page, fetch returned 403. [MED] https://openjdk.org/jeps/516
- No Minecraft or NeoForge AOT-cache result found. Modpack loading uses custom classloaders and runtime class transformation, which AOT cache handling may reject or skip. [LOW] open question, good lab.
- CRaC: Azul Zulu on Linux x64/arm64, first operation in 40 ms in an Azul demo. Open sockets and files make checkpoint throw. Checkpoint images contain heap contents. No Minecraft/Paper CRaC result found. [MED] https://www.azul.com/blog/superfast-application-startup-java-on-crac/
- GraalVM: community flag repo exists, no credible modded-server benchmark found. https://github.com/Obydux/Minecraft-GraalVM-Flags [LOW]. Native-image is not viable for a mod loader that loads classes dynamically [LOW inferred].

### Performance mods on NeoForge 1.21
| Mod | Finding | Source | Conf |
|---|---|---|---|
| ModernFix | Fabric/Forge/NeoForge, lists 1.21-1.21.1. Claims "roughly twice as fast" launch on Forge 1.16-1.19.2 packs, ATM8 under 3 GB with non-default options. Server-side suitability not stated on page. | https://modrinth.com/mod/modernfix | HIGH for claims, vendor numbers |
| FerriteCore | Fabric/Forge/NeoForge/Quilt, server and client. Heap 1,792 MB to 984 MB in All of Fabric 3 test after world gen and 2 min wait. Savings depend on pack. | https://modrinth.com/mod/ferrite-core | HIGH |
| C2ME | Fabric listing points to a separate c2me-neoforge project. Only latest release fully supported. One source says Moonrise conflicts with it. Mod worldgen may break. | https://modrinth.com/mod/c2me-fabric | MED |
| Lithium | "Lithium (Fabric/NeoForge)" 0.15.4 for 1.21/1.21.1. Vendor claim of sizeable tick improvement, no independent benchmark. | https://www.curseforge.com/minecraft/mc-mods/lithium | MED |
| Noisium | Worldgen optimizer, ships in several NeoForge 1.21 packs. | https://modrinth.com/collection/HQlbzGwF | LOW |
| Lilium | Not found. Searches returned only Lithium. Possible naming confusion. | | |

### Spark, pregen, footprint
- Spark supports NeoForge as a separate jar, offers CPU profiler, tick monitor, heap summary and full heap dump. Syntax details come from third-party guides. [MED] https://modrinth.com/mod/spark , https://raw.githubusercontent.com/lucko/spark/master/README.md
- Chunk pregeneration: Chunky is the usual tool. Not verified for NeoForge 1.21.1 in this research. [LOW]
- Footprint of large packs: hosting pages say ATM10 (NeoForge 1.21.1) wants 8-12 GB, one says it reserves 8.7 GB at start so 10 GB minimum. These are marketing pages. [MED] https://www.g-portal.com/wiki/en/?p=28466 , https://www.gamehostbros.com/minecraft-server-hosting/modpacks/1298400 . Our 8 GB heap is at the low end of that range.

## 5. Fun and novel labs: findings

- Sleeping servers: mc-router does this natively in Kubernetes, with wake-hold, loading MOTD, and a caveat that status pings do not reset the idle timer. Fly.io blog shows the same on Fly Machines, notes any TCP traffic wakes it, including port scans. [HIGH] https://github.com/itzg/mc-router , https://fly.io/blog/scale-to-zero-minecraft.md . Infrarust and lazymc are alternatives. Cold start of a 200-mod NeoForge pod: not found anywhere, must be measured. The mc-router docs say the Java client gives up after about 30 s, so a pack that takes minutes needs the kick message or wake-hold.
- Aternos-style hosting uses autostart on connect, the same pattern. [MED]
- CRIU: Docker experimental checkpoint, Podman checkpoint/restore with tarball export, and a Palworld dedicated server checkpoint post on discuss.linuxcontainers.org exist. Kubernetes pod-level checkpoint was explained by Red Hat in 2021 [STALE - 2021-10]. No Minecraft CRIU report found. Open questions: established TCP connections need `--tcp-established`, JVM memory mappings, and snapshot size is about heap size, so 8+ GB per checkpoint. [MED] https://discuss.linuxcontainers.org/t/checkpoint-restore-palword-server/27042 , https://developers.redhat.com/articles/2021/10/07/checkpoint-and-restore-kubernetes
- Live migration between nodes: no Minecraft source. CRIU-based migration would drop all players because TCP state across nodes does not survive IP change. [LOW inferred] Realistic form is "fast restart on another node with shared storage", not live migration.
- Ephemeral per-player instances: Shulker (operator for servers and proxies, AGPL-3.0, 414 stars, 1,324 commits, commercial use requires contacting the author) and Agones (Fleet, allocation, Packed scheduling) are the infrastructure. No Minecraft-on-Agones recent work found. NeoForge pods at 8 GiB each make per-player instances absurd. Only viable with Minestom/Pumpkin-class servers. [HIGH repo facts] https://github.com/jeremylvln/shulker
- Backups: standard flow is `save-off`, `save-all flush`, copy, `save-on`, with a trap to restore autosave. ZFS snapshot makes the save-off window near zero. nicolaschan/minecraft-backup supports restic and RCON. Snapshot plus restic from a clone is described anecdotally. [MED] https://www.github.com/nicolaschan/minecraft-backup , https://github.com/spritsail/mcbackup
- Web maps: BlueMap has NeoForge builds: 5.3 for 1.21-1.21.1 (server-side only), 5.8 for 1.21.6, 5.14 for 1.21.11. BlueMap also has a CLI builder, which allows rendering from a copied world with no game server load. Dynmap and Squaremap on NeoForge 1.21: not found. [MED] https://modrinth.com/mod/bluemap/version/5.3-neoforge
- AI NPCs: many plugins exist (VillagerGPT, NeuroNPC, CraftGPT, NPCSpeak, MineChat). Local-LLM variants have no per-message cost. No latency or cost-per-player-hour measurements found. Main published concern is latency and API rate limits. Security risk is [LOW inferred]: prompt injection through chat, and cost abuse by players. [MED] https://modrinth.com/plugin/villagergpt , https://devpost.com/software/smart-villager
- Wasm plugins: only Pumpkin. Plugins are .wasm files defined by a WIT interface, languages Rust, Python, Go, C, C#, Kotlin. Stable ABI still unchecked on the 1.0 list. Not applicable to NeoForge. [MED] https://respawnhost.com/en/wiki/games/pumpkin-minecraft/pumpkin-plugins/ , https://github.com/Pumpkin-MC/Pumpkin

## Ideas / labs for Arffornia

Scores 1-5. Risk: higher means riskier. Originality: higher means rarer.

### E1. Sleeping staging/lab server with wake-on-join and measured cold start
Run a copy of the pack as a StatefulSet at 0 replicas behind mc-router with auto-scale-up, wake-hold, and an asleep MOTD. Compare mc-router against Infrarust and lazymc if time allows. The prod server stays always on. The point is to free 10+ GiB when nobody tests, which directly addresses the Nov 2026 RAM pressure.
Measures: time from first packet to joinable on NeoForge 1.21.1 with the full pack, RAM released, Velocity plus modded handshake behaviour, status-ping wake behaviour, wake storms from scanners.
Impact 4, Effort 2, Risk 2, Originality 3.

### E2. JVM matrix lab: G1 vs generational ZGC vs Shenandoah, JDK 21 vs 25
Scripted load with bots plus Spark and `-Xlog:gc*` on the real pack, 8 GB heap and a 10-12 GiB container. Include FerriteCore, ModernFix, Lithium on and off. Track whether ZGC's roughly 10-20% extra memory fits the pod budget.
Measures: p99 MSPT, GC pause p99, RSS vs heap, startup time, class-transformation breakage under ZGC.
Impact 4, Effort 3, Risk 2, Originality 2.

### E3. AOT cache and CRaC startup experiment for a modpack
Try JDK 25 AOT cache (and JDK 26 with ZGC) on the NeoForge server start, then CRaC on Zulu with a checkpoint after the pack loads. Expect failures at classloader and socket boundaries and document exactly where.
Measures: cold start seconds, cache size, restore time, correctness after restore (tick continuity, player login).
Impact 3, Effort 4, Risk 4, Originality 5. Publishable result either way since no prior art was found.

### E4. Limbo/status front door
A tiny Minestom or NanoLimbo service behind Velocity that answers the ping and parks players during restarts and wake-ups. Starts with the handshake question: does a modded NeoForge client survive a non-modded backend.
Measures: handshake success with the real pack, RAM of the limbo pod, player experience during a 5 minute backend restart.
Impact 3, Effort 3, Risk 4, Originality 3. Kill early if the handshake fails.

### E5. Read-only BlueMap pipeline on the website
Take a ZFS snapshot or restic restore of the world, render with BlueMap CLI in a separate pod, serve static tiles through the Laravel site or Cloudflare. No load on the game server.
Measures: render time per region, tile storage size, render RAM, freshness, impact on MSPT (should be zero).
Impact 4, Effort 2, Risk 1, Originality 2. Needs a check that BlueMap handles modded Create/Mekanism blocks acceptably, [LOW] unverified.

### E6. Backup chain with restore drills: save-off, ZFS snapshot, restic offsite
Implement the standard flush sequence, snapshot, restic to offsite, and time an actual restore into a scratch namespace. Pair with chapter G drills.
Measures: save-off window, snapshot size growth per day, restic dedup ratio, restore RTO, RPO.
Impact 5, Effort 2, Risk 1, Originality 2.

### E7. CRIU checkpoint of a running modded server
Podman or Docker checkpoint of a running container with the pack loaded, restore on a second node. Document snapshot size and what breaks. Treat as a fun lab, not a production path.
Measures: checkpoint size, checkpoint and restore time, player reconnect behaviour, correctness.
Impact 2, Effort 4, Risk 4, Originality 5.

### E8. Pumpkin as a hub and Wasm plugin playground
Run Pumpkin as a non-modded hub for the Velocity network, write one Wasm plugin in Go or Rust. Only if E4 shows the handshake works. Otherwise use it for a vanilla side event server.
Measures: RAM and CPU vs Minestom at equal player counts, plugin build loop, crash behaviour.
Impact 2, Effort 3, Risk 4, Originality 4.

### E9. AI guide NPC (low priority)
Local small model or cheap API behind a rate-limited gateway answering progression questions from the mod's own data. Needs prompt-injection and cost caps.
Measures: p95 latency per answer, cost per 100 questions, abuse attempts.
Impact 2, Effort 3, Risk 3, Originality 3.

## Not found
Feather status, Lilium, Dynmap/Squaremap NeoForge 1.21, cold start of a large NeoForge pack, Minestom idle RAM, Infrarust or Gate memory benchmarks, Minecraft CRIU or CRaC reports, Minecraft AOT cache results, independent LLM NPC latency numbers.

## Sources
All accessed 2026-12-02. Items marked (summary) were seen only through search-result summaries.
- https://snowiiii.github.io/Pumpkin-Website/about/benchmarks.html (summary)
- https://www.mintlify.com/Pumpkin-MC/Pumpkin/deployment/performance (summary)
- https://botmonster.com/self-hosting/pumpkin-minecraft-server-in-rust-status/
- https://github.com/Pumpkin-MC/Pumpkin
- https://raw.githubusercontent.com/ferrumc-rs/ferrumc/HEAD/README.md
- https://rosetta.to/u/t3dotgg/making-minecraft-100x-faster-by-rewriting-it-in-rust?t=0 (summary)
- https://www.sourceforge.net/projects/valence.mirror (summary)
- https://www.mintlify.com/minestom/Minestom (summary)
- https://github.com/OneLiteFeatherNET/titan (summary)
- https://github.com/Nan1t/NanoLimbo (summary)
- https://github.com/itzg/mc-router
- https://github.com/minekube/gate
- https://www.mintlify.com/minekube/gate/features/modded-servers (summary)
- https://docs.rs/crate/infrarust/1.5.0 (summary)
- https://raw.githubusercontent.com/Niki2k1/mcsm/HEAD/docs/infrarust-v2-features.md (summary)
- https://github.com/timvisee/lazymc (summary)
- https://fly.io/blog/scale-to-zero-minecraft.md (summary)
- https://github.com/jeremylvln/shulker
- https://modrinth.com/mod/proxy-compatible-forge (summary)
- https://modrinth.com/mod/neovelocity (summary)
- https://github.com/Sinytra/Connector/issues/1736 (summary, issue state not checked)
- https://mineguard.pro/en/blog/zgc-vs-g1gc-minecraft-java-21-benchmark
- https://www.switchbladegaming.com/minecraft/jvm-arguments/ (summary)
- https://github.com/KBVE/kbve/pull/9895 (summary)
- https://github.com/brucethemoose/Minecraft-Performance-Flags-Benchmarks (summary)
- https://github.com/Obydux/Minecraft-GraalVM-Flags (summary)
- https://openjdk.org/jeps/483 , /514 , /515 (summary)
- https://openjdk.org/jeps/516 (fetch returned 403, claim from search summary)
- https://www.azul.com/blog/superfast-application-startup-java-on-crac/ (summary)
- https://discuss.linuxcontainers.org/t/checkpoint-restore-palword-server/27042 (summary)
- https://developers.redhat.com/articles/2021/10/07/checkpoint-and-restore-kubernetes (summary)
- https://modrinth.com/mod/modernfix
- https://modrinth.com/mod/ferrite-core
- https://modrinth.com/mod/c2me-fabric
- https://www.curseforge.com/minecraft/mc-mods/lithium (summary)
- https://modrinth.com/collection/HQlbzGwF (summary)
- https://modrinth.com/mod/spark (summary)
- https://raw.githubusercontent.com/lucko/spark/master/README.md (summary)
- https://www.g-portal.com/wiki/en/?p=28466 (summary)
- https://www.gamehostbros.com/minecraft-server-hosting/modpacks/1298400 (summary)
- https://www.github.com/nicolaschan/minecraft-backup (summary)
- https://github.com/spritsail/mcbackup (summary)
- https://modrinth.com/mod/bluemap/version/5.3-neoforge (summary)
- https://modrinth.com/plugin/villagergpt (summary)
- https://devpost.com/software/smart-villager (summary)
- https://respawnhost.com/en/wiki/games/pumpkin-minecraft/pumpkin-plugins/ (summary)
