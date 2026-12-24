# Provisioning

**Repo:** [Arffornia_Provisioning](https://github.com/Arffornia/Arffornia_Provisioning) ·
**Stack:** TypeScript, Docker, `@arffornia/nexus_mods`

Provisioning is the **modpack definition** and the tool that applies it.

```
config/
  shared/storage/   files that servers and launchers both get
  server/           modList.json · modList.lock.json · overlay/ → storage/ · index.json
  launcher/         same layout, for players' game folders
  proxy/            modList.json · storage/ · index.json, for Velocity
  demo/             profile.json: how the small pack is cut from the full one
  demo-server/      generated: 38 mods
  demo-launcher/    generated: 39 mods
  packs.json        which pack each environment uses
```

- `modList.json` lists mods by source: CurseForge `projectId/fileId`, Modrinth `versionId`,
  GitHub release `owner/repo/tag/asset`.
- `modList.lock.json` holds the resolved download of each mod, so a start does not ask CurseForge or Modrinth again.
- `storage/` holds files copied as-is. For the packs it is generated from `shared/` and `overlay/`: edit those, then run
  `make indexes locks`. `index.json` holds the SHA-1 of each file. A bot commit refreshes indexes and locks on `main`.
- Every environment still points to the full pack in `packs.json`: 327 mods on the server, 331 in the launcher.
- Secrets are never committed: files carry `${CFG_*}` placeholders that the server image
  fills from Kubernetes Secrets (sourced from Vault).

The **config-updater** image runs as an init container before each server and proxy pod. It
calls Nexus_Mods to download what is missing, replace what changed and remove what is no
longer listed.

!!! warning "`main` is production"
    Servers resync at every start (daily, through the off-hours schedule) and launchers at
    every launch. A merge to `main` changes what every player and server runs. There
    is no release channel in between.

See [Content delivery](../architecture/content-delivery.md) for the full flow.
