# Closed beta observability

Scope: what the beta alerts mean and the first command to run for each. Initiative: [#35](https://github.com/Arffornia/docs/issues/35).

Alerts go to Discord through Alertmanager: `arffornia-*` namespaces to the Arffornia channel, everything else by severity. The dashboard is **Arffornia beta** in the Arffornia folder of Grafana (`grafana.arffornia.com`, uid `arffornia-beta`).

## What is measured

| Part | Source | Where it is defined |
|---|---|---|
| Website requests, errors, latency per route group, reward backlog, votes, progression events, scheduler heartbeat | `/_internal/metrics` on nginx port 9145, Service port `metrics`, not routed by the gateway | `Arffornia_Website` `app/Metrics`, `infra` `k8s/config/arffornia/website/monitoring.yaml` |
| TPS, MSPT, players, heap, GC, chunks | Minecraft Prometheus Exporter in the pack, port 19565 | `infra` `k8s/config/arffornia/server/base/servicemonitor.yaml` |
| Rewards delivered, claim results, milestone deliveries, website API errors, outbox size | Arffornia mod `/metrics`, port 19566 | `Arffornia_Mods` `metrics/`, same ServiceMonitor |
| Nodes, disks, Longhorn, Postgres | node exporter and existing rules | `infra` `k8s/config/monitoring`, `k8s/config/postgres` |

Route groups: `rewards`, `votes`, `progression`, `auth`, `shop`, `admin`, `api` (other API), `web`, `unmatched` (every unknown URL, one series).

## Alerts

Commands use the production namespaces, which are off today: the private beta server is in `arffornia-slot` and its website in `arffornia-staging`. Run them from a shell with a read-only kubeconfig.

| Alert | Severity | Means | First command |
|---|---|---|---|
| `WebsiteHigh5xxRate` | critical | Over 5% of website requests fail for 5 minutes | `kubectl -n arffornia-website logs deploy/arffornia-website-chart -c arffornia-website-chart-backend --since=15m \| grep -i -E 'error\|exception' \| tail -30` |
| `WebsiteP95LatencyHigh` | warning | p95 above 2 s for 10 minutes: slow query or saturated php-fpm | `kubectl -n arffornia-website top pod --containers` then the panel "p95 latency by route group" to find the group |
| `WebsiteMetricsTargetDown` | warning | Prometheus cannot scrape port 9145: the RED panels and the app alerts are blind | `kubectl -n arffornia-website get endpoints arffornia-website-chart -o wide` and check that port 9145 is listed |
| `WebsiteSchedulerStalled` | warning | No scheduler heartbeat for 10 minutes: daily jobs (vote IP pruning, token pruning) do not run | `kubectl -n arffornia-website get pod` and confirm the `scheduler` container exists and runs; `scheduler.enabled` must be true in the chart values |
| `RewardApiErrors` | critical | Three or more 5xx answers from `/api/rewards/*` in 10 minutes: players cannot claim | `kubectl -n arffornia-website logs deploy/arffornia-website-chart -c arffornia-website-chart-backend --since=15m \| grep -i rewards \| tail -30`, then `kubectl -n postgres get pod -l application=spilo -L spilo-role` |
| `ModApiErrors` | critical | A game server got 5 or more 5xx or network failures from the website API in 10 minutes. Milestone events wait in the outbox and are retried | `kubectl -n <server namespace> logs deploy/<server>-minecraft -c <server>-minecraft --since=15m \| grep -i 'API' \| tail -30`, then check the website pod |
| `RewardDeliveryFailed` | critical | The website marked a reward claimed and the game threw while giving it. The player lost the reward until you redo it | `kubectl -n <server namespace> logs deploy/<server>-minecraft -c <server>-minecraft --since=30m \| grep 'was claimed but'`. The line has the player and the contents |
| `MinecraftServerTPSLow` | warning | Under 15 ticks per second for 5 minutes while the server should be awake | Dashboard panels "TPS and MSPT", "Loaded chunks", "Heap used". Then `kubectl -n <server namespace> top pod` |
| `MinecraftServerSevereLag` | critical | Over 100 ms per tick for 10 minutes (existing) | Same as above, then look for a stuck mod or an entity spike in the server log |
| `MinecraftServerDown`, `MinecraftServerUnreachable`, `MinecraftProxyDown` | critical | No available pod, no answer to the status ping, or the proxy is down (existing) | `kubectl -n <server namespace> get pod,events --sort-by=.lastTimestamp \| tail -20` |
| `MinecraftBackupFailed` | warning | mc-backup or its verification logged an error in the last hour (existing) | `kubectl -n <server namespace> logs deploy/<server>-minecraft -c <server>-minecraft-mc-backup --since=2h \| grep -v 'Command executed' \| tail -30` |
| `MinecraftBackupStale` | warning | Players joined in the last 12 hours and no archive was verified in 50 hours | Same command as `MinecraftBackupFailed`, then `kubectl -n <server namespace> exec deploy/<server>-minecraft -c <server>-minecraft-mc-backup -- ls -lt /backups` (exec is for Brian) |
| Disk: `NodeFilesystemSpaceFillingUp`, `NodeFilesystemAlmostOutOfSpace`, `LonghornDiskAlmostFull` | warning, critical | A node filesystem or a Longhorn disk is filling (existing) | `kubectl -n longhorn-system get nodes.longhorn.io`, then the "Nodes USE" row, panel "Disk utilization" |
| `PostgresWALArchivingStalled`, `PostgresWALArchivingFailing` | critical | WAL-G cannot archive: backups and point-in-time recovery are at risk (existing) | `kubectl -n postgres get pod -l application=spilo -L spilo-role` then the master pod logs |

## Notes and limits

- `MinecraftBackupStale` reads the logs: mc-backup is silent while players are online and only loops "No players online" when empty. A player who joins once, leaves, and comes back after 50 hours can trip it. The next backup resolves it.
- The website metrics need migration `2026_11_28_000003` (table `metric_counters`). The website does not migrate on start: run it with the other migrations of the [production rollout](rewards-progression-prod-rollout.md). Without it `/metrics` returns an error and requests are served normally; the failed metric writes are logged as `metrics: could not record request`.
- Production chart 0.1.1 runs two containers (`backend`, `frontend`) and no `scheduler`. `WebsiteSchedulerStalled` only fires once a scheduler has beaten at least once.
- The website metric counters live in Postgres, so they are cumulative across pods and restarts. The write is done after the response is sent and never fails a request.
- `arffornia_api_errors_total` does not count 401 answers: they are the normal token refresh.
- A game server that sleeps from 03:00 to 07:00 reports no data in that window. The availability and TPS alerts are gated on `arffornia:server_wanted`.
- The mod endpoint and the website metrics port have no authentication. Keep both as ClusterIP Service ports and out of every HTTPRoute.
