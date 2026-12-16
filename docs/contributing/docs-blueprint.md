---
type: explanation
status: draft
---

# Documentation blueprint

| | |
|---|---|
| **Status** | Draft, 2026-12-16. Nothing below is built yet; the rollout (section 11) says in which order. |
| **Owner** | Brian (decides), docs agents (build) |
| **Inputs** | Docs state-of-the-art study and docs inventory of burst 2026-12-16 (`ops/burst-2026-12-16/docs-sota.md`, `docs-inventory.md`), the [decision log](../decisions/log.md), the [diagrams guide](diagrams.md) |
| **Replaces** | Nothing. Once the new nav ships, this page becomes the docs style guide's "why" page. |

## Summary

The Arffornia docs today are almost all specs. A spec mixes tutorial, rule, rationale and a
dated history, so nobody can answer "what does the Assembler make, at which stage, for which
mods" without reading spec 028 end to end. The only diagrams show infrastructure, and the
architecture pages have not moved since 2026-11-08.

This blueprint sets the target, modelled on Stripe, Kubernetes, Cloudflare, Supabase and the
Factorio wiki:

1. **Four kinds of page** ([Diataxis](https://diataxis.fr)): tutorial, how-to, reference,
   explanation. Every page declares its kind and status in front matter, and CI checks it.
2. **A landing page with four paths**: player, admin, contributor, agent. Each path is an ordered
   list that ends with something the reader has done, not read.
3. **A Game design section and a generated Game reference.** Machines, materials, mod
   categories, stages and alternative recipes come from the data the game runs on, with
   Factorio-style infoboxes. Hand-written pages never list recipes.
4. **Architecture as arc42-lite with C4 levels**, drawn with Noodle: context, containers,
   environments, data flows, the progression data path, the release flow and the agent workflow.
   Game-design pictures are data-generated SVGs in the same palette.
5. **One visual system** for the site, the diagrams, the website and the in-game graph,
   including one fixed colour per mod category.

## 1. Principles

| # | Rule | Borrowed from |
|---|---|---|
| P1 | A page answers one kind of need: learn, do, look up, or understand. If it needs two, it is two pages that link. | Diataxis, Kubernetes content types |
| P2 | Reference is generated from code or data; guides are written. A generated page that differs from its source fails CI. | Stripe, Supabase, Factorio infobox |
| P3 | Show first, explain after: render, diagram or table at the top, words under it. | Tailwind, Create Ponder |
| P4 | Same skeleton everywhere. Every component page, machine page and how-to has the same headings in the same order. | Cloudflare, Kubernetes |
| P5 | One home per fact. A rule lives in one page; other pages link to it. The decision log stays the record of owner decisions; explanation pages state the current rule and cite the log row. | arc42 "decisions", inventory duplicates table |
| P6 | Status is visible as a badge, never buried in prose: `current`, `draft`, `planned`, `retired`. | Rust book badges, Noodle hatched `planned` |
| P7 | One question per diagram, title states scope, legend, both themes, `source:` footer. | C4, Noodle |
| P8 | Agents read the same docs as humans, as Markdown: `llms.txt` plus a raw `.md` per page. | Cloudflare, Supabase |
| P9 | A page states facts from code. When docs and code disagree, fix the doc in the same PR or open an issue. | `docs/AGENTS.md` |

## 2. Audiences

| Audience | Who | Comes with | Language | Lands on |
|---|---|---|---|---|
| **Player** | Someone who plays or might play on Arffornia | "What is it, how do I join, what do I do first, how does progression work?" | FR and EN | Start here / Player, then the in-game guide and website wiki |
| **Admin** | Brian and future staff running the server, and the operator of the cluster | "How do I change the progression, give a reward, deploy, roll back, see what broke?" | EN | Start here / Admin |
| **Contributor** | A human who changes code, content, art or docs | "Where do I commit, how does X flow, how do I test, how do I add a machine?" | EN | Start here / Contributor |
| **Agent** | An AI agent with a ticket in one repo | "What are the rules, where is the truth, what proves I am done?" | EN | Start here / Agent, then the repo `AGENTS.md` |

Brian is also the designer of the game. His questions ("is the progression logical and fun,
which machine serves which category, what must I decide?") are served by the Game design and
Game reference sections and linked first from the Admin path.

**Player docs live where players are.** The project docs stay English ([ADR-0002](../decisions/0002-english-codebase-bilingual-players.md)).
Players read FR/EN in the in-game guide and the website wiki of [spec 021](../specs/021-unified-guide.md).
The docs site Player path is short, English, and points there. The game reference generator
writes both outputs from one source (section 6).

## 3. Information architecture

### 3.1 Site map

Each top-level section has one Diataxis kind. **Bold** is new.

```
Home                          landing (section 4)
Start here                    **4 paths: player, admin, contributor, agent**
Learn          (tutorial)     **Your first alternative recipe · Your first machine page ·
                                Trace a vote to a reward · Your first agent ticket**
Game design    (explanation)  **Vision · Progression model · Arffornia machines and why each exists ·
                                Alternative recipes · Mod categories · Power and locks ·
                                Art and GUI rules · Personas and playtests**
Game reference (reference,    **Stage map · Milestones · Machines · Materials · Categories ·
               generated)       Mods · Alternative recipes · Completability report**
Architecture   (explanation   Context (C4-1) · Containers (C4-2) · **Environments** · Data flows ·
               + reference)     **Progression data path · Release flow · Agent workflow** ·
                                Tech stack · Repositories · **Quality goals · Risks and debt**
Components     (reference)    one page per repo, same skeleton (section 7.6)
How-to         (how-to)       **Add a mod · Add a machine · Add a material · Add an alternative recipe ·
                                Run the completability check · Draw a diagram · Release the mod ·
                                Release the website · Release the launcher · Deploy to staging ·
                                Open a playtest slot · Translate a string**
Runbooks       (how-to, ops)  as today + **world backups (from infra) · rollback · incident**
Decisions                     log + ADRs (as today)
Specs                         proposals with status; implemented specs get "Replaced by" and move to Archive
Research                      as today
Glossary       (reference)    grown: every term Brian uses, with its French word
```

Nav rules:

- Top level stays at 12 entries or fewer; Material `navigation.sections` renders them as groups.
- Every section has an `index.md` that says in two lines what the section is for and lists its
  pages with one line each (`navigation.indexes` is already on).
- `Chantiers` and `Roadmap` leave the top level. The plan lives in GitHub project 4
  "Arffornia Planning" (root `CLAUDE.md`); the docs link to it from Home and from Admin.
  `chantiers.md` stays reachable from the Admin path while the initiative rule in `docs/AGENTS.md` exists.

### 3.2 Where today's pages go

| Today | Goes to | Change |
|---|---|---|
| `index.md` | Home | rebuilt per section 4 |
| `architecture/runtime.md` | Architecture / Containers | refresh: staging, test slot, playtest slots, previews namespaces (inventory 2.2) |
| `architecture/previews.md` | Architecture / Environments | rewritten around ADR-0016; ADR-0007 history stays in the ADR |
| `architecture/flows.md` | Architecture / Data flows | rewards over `/api/rewards` (inventory finding 2) |
| `architecture/discoveries.md` | Architecture / Risks and debt | open rows move; closed rows deleted |
| `contributing/ai-agents.md`, `operating-model.md` | Start here / Agent + Architecture / Agent workflow | rewritten from root `CLAUDE.md` and agent-kit `docs/WORKFLOW.md`; the docs copies stop restating rules and link |
| `contributing/diagrams.md` | How-to / Draw a diagram | adds the GEN family (section 8.3) |
| `contributing/dev-setup.md`, `standards.md`, `i18n.md`, `workflow.md` | Start here / Contributor + How-to | split by kind; board name fixed |
| `runbooks/*` | Runbooks | statuses fixed (inventory 2.4) |
| `specs/017-*/design-rules.md`, `personas-and-playthroughs.md` | Game design (rules) + Specs (history) | rules extracted; sample runs stay in the spec |
| Specs 002, 003, 022, 025, 026, 027, 028 | Specs; their current rules feed Game design and Game reference | each gets a "Replaced by" line once its reference page exists |
| `roadmap.md`, `chantiers.md` | Admin path, out of top nav | roadmap points to project 4 |
| `glossary.md` | Glossary | Beta, Jalon, Noyau, Assembler, Arffs, staging, test slot, playtest slot, keystone, alternative recipe, category (inventory finding 7) |

### 3.3 arc42 coverage

arc42 is the checklist of questions the Architecture and Game design sections must answer.

| arc42 | Arffornia page | Today |
|---|---|---|
| 1 Goals | Home "Why" + Game design / Vision | partly |
| 2 Constraints | Game design / Rules we never break: never force a mod, never force another mod's flux, no glow, no conveyor belts in tier-1 machines, NeoForge 1.21.1, one-workstation budget | no |
| 3 Context | Architecture / Context (A1) | no |
| 4 Solution strategy | Architecture / index "Key properties" | yes |
| 5 Building blocks | Containers (A2), Components, Repositories (A6) | yes, stale |
| 6 Runtime | Data flows (A4, A5, A8, A9), Progression data path (A7) | 2 of 5 |
| 7 Deployment | Environments (A3), Release flow (A10) | partly, stale |
| 8 Crosscutting | Identity planes (A12), i18n, telemetry, data model (A13), Agent workflow (A11) | scattered in ADRs |
| 9 Decisions | Decisions | yes |
| 10 Quality | Quality goals: completability proof, UX gate, visual quality pipeline, test pyramid (A14) | no |
| 11 Risks | Risks and debt, fed from `ops/beta1-gaps-*.md` and discoveries | no |
| 12 Glossary | Glossary | thin |

## 4. Landing page

The Home page answers, in this order, without scrolling past the second screen on a laptop:

| Block | Content | Notes |
|---|---|---|
| 1. One-paragraph pitch | What Arffornia is: a NeoForge 1.21.1 server of about 330 mods, a Satisfactory-like progression where shared Arffornia machines gate the big milestones of each mod, and alternative recipes reward players who combine mods. | Keep today's first paragraph, add the 2026-12-16 vision in one sentence. |
| 2. Four path cards | Player · Admin · Contributor · Agent. Each card: who it is for, the first question it answers, "Start" link. | Material grid cards (`md_in_html` + `attr_list`, both enabled). |
| 3. The picture | Stage map (B1) as the hero image, with the ecosystem diagram (existing `ecosystem.*.svg`) one click away. | Today the hero is the runtime diagram; that is a contributor picture, not a first picture. |
| 4. Status strip | Current jalon (Beta 1), mod version, modpack version, last completability proof date, link to project 4 and to the status page. | Generated by the game reference build from repo data; "non vérifié" if a source is missing. |
| 5. "I want to…" table | Today's table, extended: change the progression, add a machine, add a mod, deploy, find a decision, report a bug. | One row per real task, each pointing to a how-to. |
| 6. At a glance | Today's table, facts refreshed (Laravel 13, PHP 8.5, Java 21, Garage, staging and slots). | Each value cites its file in an HTML comment so a checker can verify it later. |

Not on Home: architecture details, spec list, changelog prose.

## 5. Onboarding paths

Each path is a page under `docs/start/` with numbered steps. A step names the page and what the
reader can do after it. A path ends with a **done-when** line that an evaluator can check.

### 5.1 Player (`start/player.md`)

| # | Step | Page |
|---|---|---|
| 1 | What Arffornia is and how progression feels, in 5 minutes | Game design / Vision (player summary at the top) |
| 2 | Install the launcher, sign in with Microsoft, play | link to the website download page and the launcher README "Beta launcher" section |
| 3 | The first two hours: tour, kit choice, Space Elevator, first machine, first milestone | Player journey diagram (B12) + link to the in-game tutorial spec 023 |
| 4 | Where to read in game and on the web | in-game guide and website `/wiki` (spec 021) |
| 5 | Which mods are in which category, and why combining them pays | Game reference / Categories + Alternative recipes (player view) |
| 6 | Where to ask and how to report a bug | community links, crash report flow |

Done when: a new reader can say what a milestone, a stage and the Space Elevator are, and how to
join the server.

### 5.2 Admin (`start/admin.md`)

| # | Step | Page |
|---|---|---|
| 1 | Where the truth lives: project 4, the decision log, the newest handoff, the status page | Start here / Admin intro (copied as links, not text, from root `CLAUDE.md`) |
| 2 | The progression as a designer sees it | Game design / Progression model, Stage map (B1), Shared machines matrix (B3) |
| 3 | Change the progression safely: editor draft, validate, publish, completability proof | How-to / Change the progression + Progression data path (A7) |
| 4 | Give a reward, open a crate, manage ranks | How-to pages from specs 008, 009, 020 |
| 5 | Environments: prod, staging, test slot, playtest slots; who may deploy where | Architecture / Environments (A3); owner rule 2026-12-15 "agents may deploy to staging" |
| 6 | Release the mod, the website, the launcher, the modpack | Release flow (A10) + How-to / Release … |
| 7 | When something breaks: observability, backups, rollback | Runbooks |

Done when: the reader can say which environment a change reaches first and how to roll it back.

### 5.3 Contributor (`start/contributor.md`)

| # | Step | Page |
|---|---|---|
| 1 | The system in two pictures | Context (A1), Containers (A2) |
| 2 | Where to commit to change X | Repositories (A6) |
| 3 | Set up your machine | How-to / Dev setup (Linux, NixOS, macOS) |
| 4 | Ground rules: English code, FR/EN player text, no secrets, owner libraries kept | Contributing index (today's ground rules) |
| 5 | Tutorial: add your first alternative recipe and prove it completable | Learn / Your first alternative recipe |
| 6 | How work flows: issue, branch, `make check`, review, PR, CI | Agent workflow (A11) applies to humans too |
| 7 | Tests and gates | Quality goals, test pyramid (A14) |

Done when: the reader ran `make check` in one repo and opened a draft PR with a test.

### 5.4 Agent (`start/agent.md`)

Written for an agent that has a ticket and a worktree. Short, imperative, link-heavy.

| # | Step | Source it links to |
|---|---|---|
| 1 | Read the repo `AGENTS.md` first; it wins over this page for repo commands | each repo `AGENTS.md` |
| 2 | Where the truth lives, and what never goes in memory | root `CLAUDE.md` table |
| 3 | Rules you must not break: owner decisions and accepted ADRs | Decision log, Decisions index, Game design / Rules we never break |
| 4 | Workflow: worktree `wt-<repo>-<slug>` from `origin/main`, `make check`, `/arffornia:review` stamp, publish, merge rules | Agent workflow (A11), agent-kit `docs/WORKFLOW.md` |
| 5 | Proof before anything reaches Brian: run it yourself, independent evaluator, "non vérifié" | root `CLAUDE.md` "Proof" section |
| 6 | Machine budget: one game client, one server, `systemd-run` with `MemoryMax` | root `CLAUDE.md` "Machine resources" |
| 7 | Read the docs as Markdown | `llms.txt`, `<page>.md` |

Done when: a fresh agent, given only this page and a ticket, names the checks it must pass and
where it records a decision, without reading any spec.

## 6. Generated game reference

The centrepiece. One generator, `scripts/gamedoc.py` (Python stdlib, next to `recipe_graph.py`),
reads game data and writes `docs/game/**`. Generated pages start with
`<!-- generated by scripts/gamedoc.py from <sources> on <date>; do not edit -->`.
`make check` regenerates them and fails on a diff.

| Input | Path |
|---|---|
| Recipe dump | `/arffornia dump recipes` output (`recipes.jsonl`, `items.jsonl`, `tags.json`), command in `Arffornia_Mods/.../graph/DumpCommand.java` |
| Arffornia items and recipes | spec 028 `items.jsonl` / `recipes.jsonl`, later the mod's data recipes |
| Mod categories | `docs/specs/017-progression-model/mod-tags.json` (15 tags, 69 mods today) |
| Progression | progression snapshot (`GET /api/progression/model`, or the committed snapshot for offline builds) |
| Completability | `recipe_graph.py check` JSON report |
| Machine metadata | machine data in Arffornia_Mods (power accepted, size, process steps); renders from Arffornia_Assets |

| Output | Infobox and sections |
|---|---|
| `game/machines/<id>.md` | Render (no glow, per 2026-12-16), purpose in one line, the physical process it uses (why a hammer, why an engraver), power accepted (firebox, FE, rotation, other), size, unlocked by, categories served. Process diagram (B9). Recipes: base and alternative, input mods as category chips. Used in. Source. |
| `game/materials/<id>.md` | Made in, recipe, total raw, used in (reverse lookup), first stage reachable, categories that consume it. |
| `game/categories/<tag>.md` | Mods in the category, Arffornia components it consumes, stages where it appears, alternatives that reward it. |
| `game/mods/<mod>.md` | Categories, first milestone stage, machines it feeds, exclusions (`excluded-mods.md`). |
| `game/stages.md` | Stage map (B1), milestone counts per stage against the target curve. |
| `game/alternatives.md` | Every alternative recipe: base vs alternative, mods and energies combined, gain (yield, time, power), and proof the base path stays completable. |
| `game/completability.md` | Latest proof per stage, failing items if any, date and dump version. |

The player output of the same generator writes spec 021 guide pages (FR/EN) and hides
alternatives the player has not unlocked yet (open point 1).

## 7. Page templates

### 7.1 Front matter (every page)

```yaml
---
type: tutorial | howto | reference | explanation | component | runbook | spec | adr | research
status: current | draft | planned | retired
audience: [player, admin, contributor, agent]   # one or more
owner: brian | docs-agent | <github login>
reviewed: 2026-12-16                            # last time someone checked it against code
sources: [Arffornia_Website/routes/api.php]     # files the page states facts from; optional for explanation
---
```

A `scripts/doccheck.py` step in `make check` fails when `type` or `status` is missing, when a
page's required headings (below) are missing, when a page under `game/` differs from its
generated output, or when `reviewed` is older than 90 days on a `current` page whose `sources`
changed since (warning first, error after the rollout). Material renders `status` as a badge
through a small `overrides/main.html` block.

### 7.2 Tutorial

```markdown
# <Verb> your first <thing>
What you will build: <one sentence and a screenshot or diagram of the end result>
## Before you start        (tools, 2-3 links, nothing else)
## 1. <step>               (each step ends with something visible: a file, a green check, a render)
## 2. <step>
## What you learned        (3 bullets, each linking to the explanation page)
## Next                    (one link)
```

No rationale inside steps; link to Game design instead (Diataxis "tutorial weighed down by explanation").

### 7.3 How-to

```markdown
# <Do a task>
Goal: <one line>
## Prerequisites
## Steps                   (numbered, one command or action each)
## Verify                  (the command or screen that proves it worked)
## Troubleshooting         (symptom → cause → fix table)
## Related
```

### 7.4 Reference (generated game page)

```markdown
# <Name>
<infobox: render | made in | power | unlocked by | categories>   (Material grid card, right column)
<one-line purpose>
## Process                 (machines only; B9 diagram)
## Recipes                 (tabbed: base | alternatives)
## Used in
## Unlocked by
## Categories
## Source                  (generator, input files, date)
```

### 7.5 Explanation

```markdown
# <Question as a title, e.g. "Why few shared machines?">
Short answer: <2-3 sentences>
## The reasons
## What we rejected        (alternatives and why)
## Rules that follow       (bullets, each citing a decision-log row or ADR)
## See also
```

### 7.6 Component page (one per repo)

```markdown
# <Component>
<one paragraph: what it does for players or the system>
| Repo | Stack (with versions and the file they come from) | Ships as | Environments |
## How it fits             (link to Containers, highlight this node)
## Interfaces              (APIs, packets, events it serves or calls)
## Develop                 (link to repo README/AGENTS.md; no command copies)
## Test                    (what proves it works, where it runs)
## Release                 (link to Release flow and its how-to)
## Known gaps
```

New component pages: Playtest, Assets (model pipeline), agent-kit, keycloak theme.

### 7.7 Runbook

```markdown
# <Operation>
When to use: <trigger>      Risk: <low|medium|high>      Who may run it: <owner|agent on staging>
## Before                  (checks, backups)
## Steps
## Verify
## Roll back
## History                 (date, who, result; newest first, 10 rows max)
```

### 7.8 Spec and ADR

Specs keep today's format (Summary, Goals, Non-goals, Design, Work breakdown, Questions) and add a
**Replaced by** row in the header table once the rules moved to Game design and the data to Game
reference. ADRs keep `decisions/template.md`.

## 8. Diagrams

### 8.1 Two families, one look

| Family | For | Tool | Where |
|---|---|---|---|
| **Noodle** | Anything with a request, a deployment or a pipeline: context, containers, environments, flows, release, agents | Noodle YAML, `noodle render`, draw.io export (see [Diagrams](diagrams.md)) | `architecture/arffornia/` (runtime system) and a new `architecture/arffornia-delivery/` (build, release, agent and content pipelines) |
| **GEN** | Game design: stages, categories, machines, recipes. Not connections, so not Noodle's model. | Python scripts writing SVG, like `scripts/ecosystem.py` and `spec022_diagrams.py`, importing one shared palette file | `scripts/gamedoc_svg.py`, output `docs/assets/game/` |

Why a second Noodle system: the runtime model must keep matching `make discover` against infra.
People, CI jobs and agents are not discovered workloads; mixing them in makes the drift check
noisy. The `Makefile` loops over both systems in `lint-diagrams` and `diagrams`.

### 8.2 Noodle diagrams to draw

Paths are on each repo's `origin/main` of 2026-12-16. Each row is one view. **Facts** are the files a `fact-finder` subagent reads before the YAML is
written; every connection and badge in the view cites one of them in `model.yaml` `references`.

| # | View ID | Question it answers | Noodle type | Facts sources | Status |
|---|---|---|---|---|---|
| A1 | `context` | Who uses Arffornia, and which outside systems does it depend on? Players, admins, contributors and agents; Microsoft sign-in, CurseForge and Modrinth, vote sites, GitHub, Cloudflare, Discord. | topology (C4-1) | `architecture/arffornia/model.yaml`; Microsoft sign-in per ADR-0011 (website auth controllers); `Arffornia_Website/config/services.php` (Discord webhook); `Arffornia_Provisioning/config/*/modList.json`; spec 010 vote sites; infra gateway (Cloudflare-only on proxied hosts, infra commit 2026-11-28) | new |
| A2 | `runtime` → renamed `containers` | What runs, and what talks to what? Game server, proxy, website, Postgres, BlueMap, gateway, Keycloak, monitoring. | topology (C4-2) | `make discover INFRA=../infra` output in `discovered/`; `infra/k8s/apps/arffornia/**`; `Arffornia_Website/routes/api.php:150-153` (rewards API, `reward_service`) | exists, **stale**: rewards no longer read from Postgres; Garage replaced MinIO/AWS |
| A3 | `environments` | Which environments exist (prod, staging, test slot, playtest slots pr1..pr3), what each runs, who may deploy there, what sleeps 03:00-07:00? | topology, groups per namespace | `infra/k8s/apps/arffornia/staging.yaml`, `playtest/arffornia-slot.yaml`, `playtest/arffornia-previews.yaml`; `infra/k8s/config/arffornia/{staging,slot}/networkpolicy.yaml`; `Arffornia_Playtest/README.md`; ADR-0016; log 2026-12-15 (staging for agents) | new, **replaces** `previews` (ADR-0007, superseded) |
| A4 | `player-login` | What happens when a player signs in and joins? | sequence | Launcher `src/main` auth (msmc), `Arffornia_Proxy` source, website auth routes | exists, check |
| A5 | `vote-and-reward` | How does a vote become items in game? | sequence | `Arffornia_Website/routes/api.php:150-153`; `Arffornia_Mods/.../shop/` and reward claim code; infra commit "give the Minecraft service account the reward_service role (#180)" | exists, **stale** (Postgres read) |
| A6 | `repositories` | Where do I commit to change X? Repo map with the "I want to change… commit in…" card. | topology (Noodle repository-map recipe) | GitHub org repo list; each repo `AGENTS.md`; `architecture/repositories.md` | page exists, diagram new |
| A7 | `progression-data-path` | How does a progression go from the editor to a locked recipe in game and back to the viewer? Draft, validate, publish; datapack and model served; mod loads them; `arffornia:staged` lock; delivery in the Space Elevator; state synced to the team and shown on the website. | sequence (numbered request path, lettered background sync) | `Arffornia_Website/routes/api.php:36-49,78-88` (`progression/model`, `progression/datapack`, drafts, state, embed); `Arffornia_Mods/.../recipe/pack/`, `recipe/staged/`, `progression/` (`Progressions` refresh/sync); ADR-0006; ADR-0017; spec 017 | new, highest priority of the A list |
| A8 | `progression-proof` | How do we prove the graph is completable? Dump recipes, compact, generate, check, report, CI gate, docs reference. | topology, pipeline band (in `arffornia-delivery`) | `Arffornia_Mods/.../graph/DumpCommand.java`; `docs/scripts/recipe_graph.py`, `progression_gen.py`, `progression_check.py`; `docs/Makefile` `progression-check`; spec 017 `completability.md`, `generator.md` | new |
| A9 | `shop-and-crates` | How do a shop purchase, a crate key and a reward claim share one flow? | sequence | `Arffornia_Website/app/Http/Controllers/{WalletController,PaymentApiController}.php`; rewards routes; `Arffornia_Mods/.../crate/`, `shop/`; specs 008, 020; ADR-0018 | new |
| A10 | `release-flow` | From a merged PR to players: who builds, signs and ships the mod jar, the modpack, the website image and the launcher, and which step is Brian's? | topology, pipeline band (in `arffornia-delivery`) | `Arffornia_Mods/.github/workflows/{build,prerelease}.yml`; `Arffornia_Provisioning/config/server/modList.json` (mod `tag: latest`), `BASE_URL` default `main`; `Arffornia_Website/.github/workflows/build-and-push-images.yml`, `preview-images.yml`; `infra/k8s/config/arffornia/website/values.yaml` (image tag), staging Image Updater in `staging.yaml`; `Arffornia_Launcher_V.5.2/.github/workflows/{release,beta}.yml` (electron-updater); ADR-0013, ADR-0015; root `CLAUDE.md` (tags and prod are Brian's) | new |
| A11 | `agent-workflow` | How does work go from an issue to a merged PR with agents? Orchestrator, implementer in `wt-<repo>-<slug>`, `make check`, `/arffornia:review` stamp, Stop hook, publish, CI, merge; where Brian's gates are. | sequence (in `arffornia-delivery`) | root `CLAUDE.md`; agent-kit `docs/WORKFLOW.md`, `docs/GUARDS.md`, `plugins/arffornia/hooks/hooks.json`, skills `work-ticket`, `review`, `publish`, `handoff`; decision log 2026-11-07 and 2026-11-28 (merge rules) | new |
| A12 | `identity-planes` | Which identities exist (player via Microsoft, Arffornia ID, service clients such as `reward_service`, staff in Keycloak) and who may touch what? | matrix | ADR-0011; `infra/k8s/config/keycloak/README.md`; website roles and Sanctum abilities | new |
| A13 | `data-model` | Which tables hold players, progression, rewards and economy, and which service owns each? | GEN (ER subset from migrations) | `Arffornia_Website/database/migrations/` | new |
| A14 | `test-pyramid` | Which checks prove what (unit, GameTests, completability, playthrough, UX gate, Playwright, Electron e2e) and where they run? | landscape | each repo `Makefile` and `.github/workflows/`; `Arffornia_Mods/.github/workflows/{gametest,ingame-gates,ui-tests}.yml` | new |
| A15 | `content-pipeline` | How a machine goes from function to process sheet, concept, Blockbench model, mod block, GUI and doc page, with Brian's review gates. | topology, pipeline band (in `arffornia-delivery`) | `docs/research/visual-quality-pipeline-2026-12.md`; `Arffornia_Assets/docs/MACHINE-PIPELINE.md` (glow steps to drop first); log 2026-12-16 Assembler rows | new |
| A16 | `content-delivery` | How do mods and configs reach servers and players? | topology | Provisioning README "Changing the modpack", `modList.lock.json`, `config/{shared,server,launcher}`; `infra/k8s/config/arffornia/playtest/pack-files` | exists, **stale** |
| A17 | `tech-stack` | What is it built with? | landscape | `composer.json`, `package.json`, `build.gradle`, infra AGENTS.md | exists, **stale** versions |

Each view follows the house rules of the [diagrams guide](diagrams.md): arrows from client to
listening server, requests only, numbered steps for the request path, letters for background
work, ports as badges, planned items hatched with a target.

### 8.3 GEN diagrams (game design)

| # | ID | Question it answers | Data | Status |
|---|---|---|---|---|
| B1 | `stage-map` | What are the stages, how many milestones each, which mods enter where, where does the magic branch start? One column per stage, mod chips coloured by category. | progression snapshot + `mod-tags.json` | new, first |
| B2 | `category-map` | Which mods are in each of the 15 categories, and how big is each? | `mod-tags.json` | new |
| B3 | `shared-machines-matrix` | Which Arffornia machines make components for which categories? Rows: the few shared machines. Columns: categories. Cell: components. Proves "few shared machines, many categories". | machine data + recipes | new, first |
| B4 | `machine-fit` | Why this machine for this product? Each machine with its real process (tilt hammer for hard metal parts, laser engraver for microelectronics) and what it is never used for. | machine data | new |
| B5 | `materials-tree` | How do the first Arffornia materials chain from raw to components (spec 028 technology story)? | spec 028 `items.jsonl`, `recipes.jsonl` | new |
| B6 | `alternative/<id>` | Base recipe left, alternative right: which mods and energies it combines (e.g. Create rotation plus another mod's fluid), the gain, and proof the base path still works. | recipes + completability report | new, first |
| B7 | `alternatives-overview` | Across all alternatives, which mod pairs are rewarded, and is any mod forced? Mods by machines, dashed edges for optional inputs. | recipes | new |
| B8 | `power-sources` | Which power each Arffornia machine accepts, under the 2026-12-09 rule "never force another mod's flux". | machine data | new |
| B9 | `machine-process/<id>` | What happens inside the machine, step by step? The same diagram as the animated GUI (direction C, 2026-12-16), static frames here. | the GUI process definition in the mod | new, one per machine |
| B10 | `machine-structure/<id>` | How do I build the multiblock, layer by layer, with block counts? | structure templates in the mod (spec 021 layer grids) | new |
| B11 | `elevator-and-noyau` | How milestones, Noyau modules and the Space Elevator relate, and in which order a team does them. | specs 025, 026; ADR-0017 | new |
| B12 | `player-journey` | What a new player does in the first two hours, one lane per persona. | specs 023, 027; `personas-and-playthroughs.md` | new |

Order: **B3, B1, B6** first (the pictures Brian needs to judge the 2026-12-16 vision), then
**A7, A11, A3, A10** (onboarding and the stale environments), then the rest with their pages.
A generator ships in the same PR as its first diagram, and `make check` rebuilds it.

### 8.4 Rules for every diagram

- Title states scope and type ("Container view: Arffornia runtime"); subtitle is the question.
- Legend for every colour, line style and badge. Colour is never the only carrier: categories
  also carry a label or icon.
- Light and dark exports; the page shows both with `#only-light` / `#only-dark` (as today).
- Footer `source: <files> · generated <date>`.
- Planned things hatched with a target pill; retired things are removed, not greyed.
- One question per diagram. If the subtitle needs "and", split it.
- An independent evaluator, who sees only the PNG, states the answer to the question. Wrong answer
  or below 7/10 means the diagram is redone (root `CLAUDE.md` proof rules).

## 9. Visual style

### 9.1 Site

| Element | Rule |
|---|---|
| Theme | mkdocs-material, deep orange primary, amber accent, light and dark (as today). |
| Typography | Material defaults. Sentence case headings. No full-caps labels (owner rule 2026-12-15 for UI, applied here). |
| Width of text | Short sentences, tables over prose, one idea per paragraph (docs `AGENTS.md`). |
| Admonitions | `note` for context, `warning` for things that break, `danger` only for data loss or prod. No more than one per screen. |
| Badges | Status from front matter; mod categories as chips in the category colour with a text label. |
| Cards | Material grid cards for Home paths and for reference infoboxes. |
| Code | Commands in fenced blocks with copy; one command per line; no prompts (`$`). |
| Screenshots | Real game or real page, light theme by default, GUI scale 2, cropped to the subject, alt text says what the reader should see. |
| Machine renders | Owner art rules apply: no glow or emissive light, no conveyor belts in tier-1 machines, nothing tall and busy on top, vanilla grey GUI frame. A render that breaks a rule does not ship in docs. |
| Links | Relative links checked by `mkdocs build --strict`; external links listed per page under "Sources" when they back a claim. |

### 9.2 One palette for diagrams

Noodle already uses Tailwind 400 (dark) / 600 (light) per element kind. GEN diagrams import the
same values from one file, `scripts/palette.json`, so both families read as one system.
Category colours are fixed once there and reused by the website graph viewer and the in-game
graph (Brian asked for categories to be visible on the website and in the graph).

Proposed category hues (Tailwind names; to be confirmed by Brian, open point 2):

| Category | Hue | Category | Hue | Category | Hue |
|---|---|---|---|---|---|
| tech | sky | logistics | indigo | mobility | cyan |
| magic | violet | power | yellow | combat | red |
| farming | lime | processing | orange | building | stone |
| food | amber | automation | blue | exploration | teal |
| storage | slate | tools | zinc | decoration | pink |

Each hue is checked for contrast on both themes with the dataviz validator before it is fixed.

## 10. Agents and search

- Keep Material's built-in search; add the `tags` plugin keyed on `type`, `audience` and
  category. Algolia DocSearch only if search becomes a real problem.
- Publish `llms.txt` (section list with one line per page) and a raw `.md` next to every HTML page,
  through `mkdocs-llmstxt` or a 30-line script in `make build`.
- Repo `AGENTS.md` files keep only commands, map and repo rules, and link to the docs for anything
  cross-repo. The agent-kit `automations/doc-gardener.md` run checks the `reviewed` dates and the
  `sources` diff (section 7.1) and opens a docs PR.

## 11. Rollout

| Step | Work | Size | Proof |
|---|---|---|---|
| 0 | Fix the stale facts first (inventory "suggested fix order" 1-2): stacks, rewards over API, glossary, specs index, board name, Noodle refresh with staging and slots | M | `make check`; `drift.py` clean |
| 1 | Front matter `type`/`status` on every page, `doccheck.py` in `make check`, status badge override | S | a page without `type` fails CI |
| 2 | New nav skeleton (section 3.1) with index pages; Home rebuilt (section 4) | S | `mkdocs build --strict` |
| 3 | `scripts/gamedoc.py` + machines, materials, categories, mods pages from current data | M | generated pages diff-clean in CI; the Assembler page matches spec 028 |
| 4 | Shared `palette.json`; diagrams B3, B1, B6 | M | an evaluator reading only the PNG says which machine serves which category |
| 5 | Game design pages extracted from specs 017/026/027/028 and the decision log; specs get "Replaced by" | M | each rule has one home; grep finds no duplicate rule text |
| 6 | `arffornia-delivery` Noodle system; views A7, A11, A3, A10 | M | Noodle lint clean, both themes exported |
| 7 | Four Start here pages and the tutorial "Your first alternative recipe" | M | persona evaluation (section 12) |
| 8 | Remaining A and B diagrams with their pages; `llms.txt` | M | link check, lint |
| 9 | Client-side recipe explorer on `game/` (pick an item, see the tree to raw, with or without alternatives) | M | Playwright test on the docs site |
| 10 | Zensical trial (mkdocs-material 9.7 is in maintenance mode) | S | same nav, `make check` green; not during Beta 1 |

## 12. How we know the docs work

Persona-based evaluation, same practice as the game: one fresh evaluator agent per path, given
only the Home URL and one task, scored on time, wrong turns and the correctness of its answer.

| Persona | Task | Pass |
|---|---|---|
| Player | "How do I join, and what is a milestone?" | correct answer from the Player path alone |
| Admin | "A milestone recipe is wrong in prod. Where do you fix it, how do you prove it, how does it reach players?" | names the editor draft, the completability check, the environments in order |
| Contributor | "Which machine makes the circuit board, and what unlocks it?" | answers from Game reference in under 3 page views |
| Agent | "You have Mods#NNN. Which checks must pass before you stop, and where do you log a decision?" | `make check`, review stamp, decision log row |

Two rounds below 7/10 on the same path: change the page structure, not the wording.

## 13. Open points for Brian

1. Should the game reference also be published for players on the website wiki before spec 021
   lands? Recommendation: same generator, two outputs; the player output hides alternatives not
   yet unlocked.
2. Category colours: confirm the table in 9.2, shared by docs, website and graph viewer.
3. OK to move implemented specs to an Archive section once their reference page exists (content
   kept, nav moved)?
4. Roadmap and chantiers out of the top nav, with project 4 as the plan?

## Sources

- `ops/burst-2026-12-16/docs-sota.md` (Stripe, Tailwind, Rust book, Kubernetes, Cloudflare,
  Supabase, Vercel, Factorio wiki, Create Ponder, GuideME, Diataxis, C4, arc42; sources listed there).
- `ops/burst-2026-12-16/docs-inventory.md` (stale and missing pages, with file:line evidence).
- [Decision log](../decisions/log.md): 2026-12-09 power and locks principle; 2026-12-15 staging for
  agents; 2026-12-16 machine GUI direction C, no conveyor belts, no glow.
- `docs/mkdocs.yml`, `docs/Makefile`, `docs/AGENTS.md`, [Diagrams](diagrams.md).
- `Arffornia_Website/routes/api.php`, `Arffornia_Mods/AGENTS.md`, agent-kit `plugins/arffornia/`.
