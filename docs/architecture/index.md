# Architecture

One model, several views. Each diagram answers one question and is generated with
[Noodle](../contributing/diagrams.md) from `architecture/arffornia/`.

| View | Question |
|---|---|
| [System context](context.md) | Who uses Arffornia, and which outside systems does it depend on? |
| [Containers](containers.md) | What runs in production (off today), and what talks to what? |
| [Content delivery](content-delivery.md) | How do mods and config files reach servers and players? |
| [Flows](flows.md) | What happens when a player logs in and joins, and when a vote turns into a reward? |
| [Tech stack](tech-stack.md) | What is the platform built with? |
| [Repositories](repositories.md) | Where do I commit to change X? |
| [Preview environments](previews.md) | How would each pull request get its own test server? (superseded by [ADR-0016](../decisions/0016-playtest-slots.md) playtest slots) |

## Key properties

- **The website is the hub.** It owns players, progression, shop, votes and rewards; the mod,
  the proxy plugin and the launcher all call its API. The game server no longer reads the
  website database.
- **Provisioning `main` is live.** Servers resync mods and configs at every start,
  launchers at every launch. Today that reaches the private beta on staging; production is off
  ([infra#225](https://github.com/TheGostsniperfr/infra/pull/225)).
- **GitOps.** Argo CD deploys `HEAD` of the infra repo with auto-sync.
- **Secrets** come from Vault at deploy time; git holds `${CFG_*}` placeholders only.
