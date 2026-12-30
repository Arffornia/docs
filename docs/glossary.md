# Glossary

| Term | Meaning |
|---|---|
| **Arcane** | The production game server (Kubernetes overlay `arcane`). Off since 2026-12-28; the private beta runs on staging. |
| **Nexus** | A second server overlay, currently disabled. Also the prefix of the owner's libraries (Nexus_Mods, Nexus_Java…). |
| **Milestone** | A node of the progression graph. Completing it unlocks items or recipes. |
| **Stage** | A group of milestones; a tier of the progression. |
| **Unlock** | An item gated by a milestone. It keeps its original crafting recipe, locked for players until the milestone is done (`arffornia:staged`). Automated crafts pass. |
| **Space Elevator** | The rocket and its launch site, one per team. Players deliver items there to complete a milestone. |
| **Launch post** | The control block of the Space Elevator. Its screen shows the goal and holds the Launch button. |
| **Quay** | The loading side of the launch site. Its ports take what the team still has to deliver. |
| **Port** | A block of a machine or of the quay where items, fluids, energy, rotation or gas go in or out. |
| **Machine sheet** | The building sheet of a machine: structure, materials, recipes and connections. Opened with JEI's uses key, `U` by default. |
| **Path** | A play style a player picks: Workshop, Arcane, Grower or Frontier. It gives a kit, quests and a title. |
| **Crafter** | The first Arffornia machine, a powered 3×3 crafter for unlocked recipes. Retired by owner decision 2026-12-09: a placed one loads as a crafting table. |
| **Progression** | A progression record (per player or team) holding completed milestones and the current target. |
| **Modpack / mod list** | `modList.json` in Provisioning: the mods servers and launchers install. |
| **Small pack** | The pack prepared for the private beta: 39 mods on the server, 42 in the launcher. Cut from the full pack by `config/demo/profile.json` in Provisioning. |
| **config-updater** | Init container that syncs mods and config into a server or proxy volume at start. |
| **Playtest slot** | A capped test server and website for one pull request, started with `playtest up <pr>` ([ADR-0016](decisions/0016-playtest-slots.md)). It replaced the planned preview environments. During the private beta, the beta server holds the test slot on port 25566. |
| **Service account** | Credentials a game component uses to call the website API (Sanctum token). |
| **NuVotifier** | Protocol and plugin that receives votes from server-listing sites. |
| **FE** | Forge Energy, the energy unit machines consume. |
| **GameTest** | Minecraft's built-in automated test framework, run headless with `runGameTestServer`. |
| **Chantier** | A group of PRs and decisions reviewed as one unit from one summary page, then merged in order by an orchestrator. See [operating model](contributing/operating-model.md). |
| **Lane** | Board column of the operating model: Inbox, Agent queue, In flight, Awaiting Brian, Merging, Done. |
| **ADR** | Architecture Decision Record, see [Decisions](decisions/index.md). |
| **Agent-ready** | Issue label: scoped with acceptance criteria, an AI agent may implement it. |
