# Content delivery

![Content delivery](../assets/diagrams/content-delivery.light.png#only-light)
![Content delivery](../assets/diagrams/content-delivery.dark.png#only-dark)

1. A change to `config/` is pushed to `Arffornia_Provisioning` `main`.
2. A workflow regenerates `index.json` (SHA-1 of every stored file) and `modList.lock.json` (resolved downloads) and
   commits them.
3. **Servers:** at pod start the `config-updater` init container runs Nexus_Mods: it reads
   the lock, resolves live only what the lock lacks (GitHub releases among them), downloads what
   changed, copies stored files and removes what is no longer listed. The server image then
   fills `${CFG_*}` placeholders from Secrets.
4. **Players:** the launcher runs the same library against the launcher pack before each launch,
   and installs Java (Azul) and NeoForge if needed.

!!! warning
    There is no release channel: a merge to `main` reaches every server and player. Mod and
    proxy jars are pulled from their latest GitHub release.
