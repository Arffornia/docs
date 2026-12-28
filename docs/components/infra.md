# Infrastructure

**Repo:** [TheGostsniperfr/infra](https://github.com/TheGostsniperfr/infra) (the maintainer's
homelab; Arffornia lives under `k8s/config/arffornia` and `k8s/apps/arffornia`).

| Piece | Choice |
|---|---|
| GitOps | Argo CD app-of-apps, auto-sync with prune and self-heal on `HEAD` |
| Packaging | Kustomize overlays with Helm charts (itzg `minecraft`, forked `minecraft-proxy`) |
| Game server | `itzg/minecraft-server`, NeoForge 1.21.1, overlay **arcane** (production, scaled to 0 since 2026-12-28) and **nexus** (disabled); the private beta server is `playtest/pack-beta`, on staging |
| Proxy | Velocity on a MetalLB LoadBalancer; NuVotifier port for votes. Off with production |
| Website | nginx + php-fpm behind Envoy Gateway (`arffornia.com` is DNS-only; `map`, `vault`, `argocd` go through Cloudflare) |
| Map | BlueMap web (`map.arffornia.com`) reading the arcane live server |
| Data | Zalando Postgres (WAL-G to in-cluster S3), Longhorn volumes, SMB NAS for world backups |
| Secrets | Vault + vault-secrets-operator (`VaultSecret` CRs), values provisioned with Terraform |
| Observability | kube-prometheus-stack, ServiceMonitor on the server, Alertmanager → Discord |
| Cost | off-hours guard sleeps servers at night; suspended for staging and the beta server during the private beta |

## Render and check the manifests

```bash
kustomize build --enable-helm --load-restrictor=LoadRestrictionsNone \
  k8s/config/arffornia/server/overlays/arcane > arcane.yaml
noodle discover k8s arcane.yaml -o architecture/arffornia/discovered/k8s-arcane.yaml
```

## Open work

Pull requests validate the manifests (`validate-manifests.yml`). Remaining hardening and off-site backups are tracked as
issues in the infra repo.
