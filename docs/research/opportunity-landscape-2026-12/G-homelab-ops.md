# Chapter G: Homelab and ops state of the art

Research date: 2026-12-02. Tags: [HIGH] primary read, [MED] secondary or search-summary, [LOW] inferred or from memory and unverified this session.

## 1. Memory safety for JVM game servers on Kubernetes

### Findings
- Container limit covers everything, not just heap: heap, metaspace, thread stacks, code cache, direct buffers, JNI. `-Xmx` or MaxRAMPercentage only caps heap. Pods get OOMKilled (exit 137) with a half-empty heap, often with no Java error in logs. [MED] https://itnext.io/why-a-java-pod-gets-oomkilled-in-kubernetes-with-a-half-empty-heap-e610e92dc9ee , https://dzone.com/articles/java-pod-oomkill-kubernetes
- Sizing rule from one guide: limit = (Xmx + MaxMetaspaceSize + thread stacks + MaxDirectMemorySize) x 1.25. For an 8 GB heap that gives roughly 10 Gi before modded metaspace growth. Set `-XX:MaxDirectMemorySize`, enable `-XX:NativeMemoryTracking=summary`, inspect with `jcmd 1 VM.native_memory summary`. [MED] https://oneuptime.com/blog/post/2026-02-09-container-memory-overhead-java-kubernetes/view
- IBM guidance: limit under 1 GB, heap about 50%; 1-2 GB, limit minus 512 MB. Not relevant at our size, shows the principle. [MED] https://community.ibm.com/community/user/wasdevops/blogs/kevin-grigorenko1/2022/09/19/lessons-from-the-field-21-sizing-container-memory [STALE - 2022-09]
- Kernel 6.12 and newer: CloudBees reports `-XX:MaxRAMPercentage` can resolve against host memory in some setups, workaround is explicit `-XX:MaxRAM` or `-Xmx`. Our hosts run a 6.18 kernel locally but node kernels are unknown. Use explicit `-Xmx`. [MED] https://docs.cloudbees.com/d/kb-1753808050
- itzg image: setting `MEMORY` makes the JVM allocate that heap at start, so `MEMORY` and the container limit must be set together on purpose. [MED] https://waylonwalker.com/minecraft-server-memory/
- Swap: node swap is GA in Kubernetes 1.34. LimitedSwap only gives swap to Burstable pods, Guaranteed and BestEffort pods get none, and the scheduler does not account for swap. So a Guaranteed Minecraft pod cannot use it. Swap could help the sidecars and monitoring, not the game server. [MED] https://kubernetes.io/blog/2026/10/05/scaling-kubernetes-workloads-with-node-swap/ , https://www.kubernetes.io/docs/concepts/cluster-administration/swap-memory-management/
- In-place pod resize is GA in Kubernetes 1.35 (2025-12-19). VPA `InPlaceOrRecreate` is beta, not GA, despite blogs claiming otherwise. A secondary source says memory limit decreases are not supported, unverified. If the node cannot satisfy a resize, VPA can still evict. For a JVM with a fixed `-Xmx`, resizing the container does not change the heap, so VPA gives little for a game server. [HIGH for GA claim] https://kubernetes.io/blog/2025/12/19/kubernetes-v1-35-in-place-pod-resize-ga/ , https://dev.to/vainkop/kubernetes-vpa-in-place-pod-resize-is-ga-heres-what-actually-changes-for-stateful-workloads-42en
- Not found in this session: kubelet eviction defaults, MemoryQoS/`memory.high` status, systemReserved and kubeReserved recommendations. From memory, [LOW, unverified]: default `memory.available` hard eviction is 100Mi, which is far too late on a 16 GiB node running a 12 Gi pod. Check https://kubernetes.io/docs/concepts/scheduling-eviction/node-pressure-eviction/ before relying on it.

### Recommendations [LOW inferred from the above]
- Game server pod: Guaranteed QoS, request equals limit, about 11-12 Gi for an 8 GB heap, direct memory capped, NMT on during the lab.
- One game pod per 16 GiB worker, set `kubeReserved` and `systemReserved` explicitly, raise eviction-hard memory.available well above the default, and give monitoring and CrowdSec pods lower PriorityClass so they are evicted first.
- Explain the Nov 2026 worker death with evidence: kernel OOM log vs kubelet eviction, which cgroup died, what the RSS was. Not known from this research.
- Hard anti-pattern: limit equal to `-Xmx`.

## 2. GitOps

- CNCF 2025 Argo CD end-user survey: Argo CD runs in nearly 60% of respondent clusters. Flux older figures: 30% in 2021, 16% vs 45% in a 2025 comparison. Both are CNCF graduated. Argo CD about 23.1k GitHub stars vs about 8.2k for flux2 as of mid-2026. Production users, not homelabs. [MED] https://cncf.io/announcements/2025/07/24/cncf-end-user-survey-finds-argo-cd-as-majority-adopted-gitops-solution-for-kubernetes
- Flux is CLI and API first, lighter. Argo CD has a UI and a higher baseline footprint. [MED] https://akuity.io/blog/argo-cd-flux-comparison
- A "91% adoption" figure from a dev.to post is unverified and should not be used. [LOW]
- Fit for us: 16 GiB workers where a game pod claims 12 Gi favors the lighter option. Flux fits an infra-as-code owner who already uses Terraform and Helm. Argo's UI only matters if others review state. [LOW inferred]

## 3. NixOS and Talos nodes

- Talos: Kubernetes-only OS, no SSH, API managed. NixOS can run Kubernetes with one declarative config for the whole host. Recommendation from sources: Talos for pure Kubernetes with low maintenance, NixOS when you want the same declarative model for host and other services. All sources are blogs. [MED] https://najnesnaj.github.io/securesource/talos , https://homelab-guide.pages.dev/homelab-immutable-os-comparison , https://www.virtualizationhowto.com/2026/04/5-operating-systems-i-wouldnt-run-my-home-lab-without-in-2026/
- Some homelabs combine both: Talos nodes plus NixOS for other hosts. [LOW] https://github.com/rwaltr/home-ops
- Not found: measured RAM overhead of Talos vs NixOS vs Ubuntu on a 16 GiB node, nor a NixOS Kubernetes upgrade war story from 2026.

## 4. Observability for Minecraft

- Exporters:
  - FabricExporter: TPS and MSPT sourced from Spark, metric names minecraft_mspt and minecraft_tps. Fabric only. [MED] https://modrinth.com/mod/fabricexporter
  - TickScope: Paper and Folia, ships Grafana dashboard JSON and alert rules, p99 tick duration. [MED] https://modrinth.com/plugin/tickscope
  - Arkrissym/minecraft-exporter: TPS on Paper or Forge, dimension TPS via RCON. [MED] https://github.com/Arkrissym/minecraft-exporter
  - Grafana dashboards 20659 (modded 1.20.1 Forge), 25941, 24440, 22017, 18730. [MED] https://grafana.com/grafana/dashboards/20659
  - sladkoff exporter, Stonebound PrometheusExporter: Bukkit/Sponge. [MED]
- No NeoForge 1.21.1 native exporter confirmed in this research. Maintenance state of each exporter not checked.
- Spark gives MSPT percentiles, GC stats, heap summary, tick monitor. At 20 TPS the budget is 50 ms per tick, so 50 ms is the standard dashboard line. [MED] https://modrinth.com/mod/spark
- OpenTelemetry for Minecraft: a Dash0 post exists (title only seen). Not read. [LOW] https://dash0.com/blog/monitoring-minecraft-with-opentelemetry
- Not found: ready-made SLO guidance for Minecraft, join latency SLIs.

### SLO proposal [LOW, my own, not sourced]
- Availability SLI: synthetic bot or status-ping probe from outside Cloudflare, success of a full login every minute. Target 99% monthly for a hobby project (about 7 h error budget).
- Latency SLI: share of 1-minute windows where p99 MSPT is under 50 ms. Target 95%.
- Tick SLI: TPS at or above 19.5 for 99% of time.
- Restart SLI: planned restart to joinable under N minutes, with N measured in chapter E.
- Page only on SLO burn, not raw TPS, to avoid flapping. TPS Reforged mentions consecutive-bad-checks logic to avoid flapping. [MED] https://www.curseforge.com/minecraft/mc-mods/tps-reforged/files/8086630

## 5. Cost and power
Not found: no sourced wattage or EUR per month figures for homelab Kubernetes with game servers. This needs measurement. Smart plug or RAPL on each worker, with a baseline of idle cluster vs cluster with the game pod active, is the only honest route. [LOW]

## 6. Backups, DR drills, chaos

- Velero drill pattern: restore into a scratch namespace using namespace mapping, check data not just "Completed" status. Velero does not capture everything and GitOps changes what must be backed up. [MED] https://oneuptime.com/blog/post/2026-02-09-velero-disaster-recovery-drills/view
- CNCF blog on Kubernetes DR from three reproducible failure scenarios dated 2026-09-10, content not read (fetch failed). [LOW] https://www.cncf.io/blog/2026/09/10/kubernetes-disaster-recovery-guidance-from-three-reproducible-failure-scenarios/
- Game-world specifics: `save-off`, `save-all flush`, snapshot, `save-on` with a trap. ZFS snapshots shrink the window. See chapter E. [MED]
- Chaos: Chaos Mesh and LitmusChaos are both CNCF incubating. Chaos Mesh PodChaos covers pod kill, container kill, pod failure, and it can stress hosts with an agent. Keep dashboard RBAC on, whitelist target namespaces, deny the chaos namespace. [MED] https://docs.vultr.com/how-to-ensure-cluster-reliability-with-chaosmesh-on-kubernetes
- No homelab game server chaos example found.

## 7. Multi-region and failover for a hobby project
- Verdict [LOW inferred]: not worth it. A persistent world is a single-writer stateful workload. Active failover needs replicated storage and a single-writer guarantee, and an 8+ GB heap pod needs a second 12 Gi target. The cost and complexity are far above the benefit.
- Cheaper alternative with most of the value: offsite restic backup, Terraform plus Flux rebuild runbook, and a measured RTO from a drill.

## Ideas / labs for Arffornia

Scores 1-5. Risk: higher means riskier.

### G1. Memory budget lab with a reproduced worker death
On a test worker, run the real pack at Guaranteed QoS with NMT on, then apply controlled pressure with a memory hog pod. Record kernel OOM vs kubelet eviction, tune kubeReserved, systemReserved, eviction thresholds and PriorityClass. End with a documented limit formula for the pack.
Measures: RSS vs heap vs NMT categories, headroom at peak, which pods die first, time to recover.
Impact 5, Effort 2, Risk 2, Originality 2.

### G2. MSPT/TPS exporter from Spark for NeoForge plus SLO dashboard
Existing exporters target Fabric and Paper. Write a small sidecar or NeoForge mod in Go/Java that exposes Spark statistics to Prometheus, or confirm a working Forge-compatible one. Add a synthetic login probe and burn-rate alerts in the existing Prometheus/Loki stack.
Measures: SLI accuracy vs Spark output, probe success, alert noise over 30 days.
Impact 5, Effort 3, Risk 2, Originality 3.

### G3. Quarterly restore game day
Restore the last backup into a scratch namespace, boot the pack, log in with a bot, compare world checksums. Automate it as a CronJob that fails loudly.
Measures: RTO, RPO, restore success rate, size and time trend.
Impact 5, Effort 2, Risk 1, Originality 2.

### G4. Node-kill chaos drill
Kill the worker that hosts the game pod (VM power off, then Chaos Mesh node or pod faults). Measure detection, reschedule, volume reattach and rejoin through Velocity. Include a RAM-pressure scenario from G1.
Measures: time to first successful login, data loss, alert latency.
Impact 4, Effort 3, Risk 3, Originality 3.

### G5. One Talos worker next to NixOS workers
Rebuild one worker as Talos from the same Terraform, compare node memory overhead, upgrade steps, and day-2 effort against NixOS-based workers.
Measures: idle RAM used by the OS and kubelet, node rebuild time, upgrade downtime, config drift.
Impact 3, Effort 4, Risk 3, Originality 3.

### G6. Power and cost measurement
Smart plug or RAPL on each host, sleep-on-idle experiment from chapter E, compute EUR per month for the cluster with and without sleeping staging.
Measures: watts idle and loaded, EUR per player-hour at current usage.
Impact 2, Effort 2, Risk 1, Originality 3.

### G7. Anti-idea: multi-region failover
Write a one-page ADR explaining why not, with the measured RTO from G3 and G4 as the evidence. Cheap and useful to close the question.
Impact 2, Effort 1, Risk 1, Originality 1.

## Not found
Eviction thresholds and MemoryQoS status in this session, Talos vs NixOS memory numbers, power and cost figures, Minecraft SLO guidance, a maintained NeoForge-native Prometheus exporter, any homelab game-server chaos report.

## Sources
All accessed 2026-12-02. (summary) means seen only through search-result summaries.
- https://itnext.io/why-a-java-pod-gets-oomkilled-in-kubernetes-with-a-half-empty-heap-e610e92dc9ee (summary)
- https://dzone.com/articles/java-pod-oomkill-kubernetes (summary)
- https://oneuptime.com/blog/post/2026-02-09-container-memory-overhead-java-kubernetes/view (summary)
- https://community.ibm.com/community/user/wasdevops/blogs/kevin-grigorenko1/2022/09/19/lessons-from-the-field-21-sizing-container-memory (summary)
- https://docs.cloudbees.com/d/kb-1753808050 (summary)
- https://waylonwalker.com/minecraft-server-memory/ (summary)
- https://kubernetes.io/blog/2026/10/05/scaling-kubernetes-workloads-with-node-swap/ (summary)
- https://www.kubernetes.io/docs/concepts/cluster-administration/swap-memory-management/ (summary)
- https://kubernetes.io/blog/2025/12/19/kubernetes-v1-35-in-place-pod-resize-ga/ (summary)
- https://dev.to/vainkop/kubernetes-vpa-in-place-pod-resize-is-ga-heres-what-actually-changes-for-stateful-workloads-42en (summary)
- https://cncf.io/announcements/2025/07/24/cncf-end-user-survey-finds-argo-cd-as-majority-adopted-gitops-solution-for-kubernetes (summary)
- https://akuity.io/blog/argo-cd-flux-comparison (summary)
- https://najnesnaj.github.io/securesource/talos (summary)
- https://homelab-guide.pages.dev/homelab-immutable-os-comparison (summary)
- https://www.virtualizationhowto.com/2026/04/5-operating-systems-i-wouldnt-run-my-home-lab-without-in-2026/ (summary)
- https://github.com/rwaltr/home-ops (summary)
- https://modrinth.com/mod/fabricexporter (summary)
- https://modrinth.com/plugin/tickscope (summary)
- https://github.com/Arkrissym/minecraft-exporter (summary)
- https://grafana.com/grafana/dashboards/20659 (summary)
- https://modrinth.com/mod/spark (summary)
- https://dash0.com/blog/monitoring-minecraft-with-opentelemetry (title only, fetch failed)
- https://www.curseforge.com/minecraft/mc-mods/tps-reforged/files/8086630 (summary)
- https://oneuptime.com/blog/post/2026-02-09-velero-disaster-recovery-drills/view (summary)
- https://www.cncf.io/blog/2026/09/10/kubernetes-disaster-recovery-guidance-from-three-reproducible-failure-scenarios/ (title only, fetch failed)
- https://docs.vultr.com/how-to-ensure-cluster-reliability-with-chaosmesh-on-kubernetes (summary)
