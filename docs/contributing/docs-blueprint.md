---
type: explanation
status: proposed
---

# Documentation blueprint

| | |
|---|---|
| **Status** | Proposed, 2026-12-17. Revised after two independent reviews (Review notes at the end). Open point 4 is decided (owner, 2026-12-16) and point 6 moves to spec 029; points 1, 2, 3 and 5 wait for Brian. The first slice (landing, nav, C4 context and containers) is [docs#186](https://github.com/Arffornia/docs/pull/186); the rest follows the rollout (section 11). |
| **Owner** | Brian (decides), docs agents (build) |
| **Inputs** | Docs state-of-the-art study and docs inventory of burst 2026-12-16 (`ops/burst-2026-12-16/docs-sota.md`, `docs-inventory.md`), the [decision log](../decisions/log.md), the [diagrams guide](diagrams.md), [spec 021](../specs/021-unified-guide.md), the playable-slice plan (docs PR #183) |
| **Replaces** | Nothing. Once the new nav ships, this page becomes the docs style guide's "why" page. |
| **Does not change** | `docs/AGENTS.md` (the chantiers rule stays) and [ADR-0008](../decisions/0008-chantiers-and-board-projection.md) (still `proposed`). Any edit to them is a separate PR. |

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
   categories, stages and alternative recipes come from a pinned copy of the data the game runs on,
   with Factorio-style infoboxes and numbers (time, power, rates). Hand-written pages never list recipes.
4. **Proofs shown, not claimed**: completability per play style (tech-only, magic plus farming, the
   playable slice) and a balance check that keeps alternatives rewarding, not overpowered.
5. **Architecture as arc42-lite with C4 levels**, drawn with Noodle. Game-design pictures are
   data-generated SVGs in the same palette.
6. **One visual system** for the site and its diagrams, including one fixed colour per mod
   category, always paired with a text label.

Player value comes early: the Player path and the playable-slice page ship in rollout step 2, right
after the pinned data and before contributor infrastructure.

## 1. Principles

| # | Rule | Borrowed from |
|---|---|---|
| P1 | A page answers one kind of need: learn, do, look up, or understand. If it needs two, it is two pages that link. | Diataxis, Kubernetes content types |
| P2 | Reference is generated from code or data; guides are written. A generated page that differs from its source fails CI. | Stripe, Supabase, Factorio infobox |
| P3 | Show first, explain after: render, diagram or table at the top, words under it. | Tailwind, Create Ponder |
| P4 | Same skeleton everywhere. Every component page, machine page and how-to has the same headings in the same order. | Cloudflare, Kubernetes |
| P5 | One home per fact. A rule lives in one page; other pages link to it. The decision log stays the record of owner decisions; explanation pages state the current rule and cite the log row. One home per page too: a page is written once, in one repo ([spec 021](../specs/021-unified-guide.md) goal). | arc42 "decisions", inventory duplicates table |
| P6 | Status is visible as a badge, never buried in prose: `current`, `draft`, `planned`, `retired`. | Rust book badges, Noodle hatched `planned` |
| P7 | One question per diagram, title states scope, legend, both themes, `source:` footer. | C4, Noodle |
| P8 | Agents read the same docs as humans, as Markdown: `llms.txt` plus a raw `.md` per page. | Cloudflare, Supabase |
| P9 | A page states facts from code. When docs and code disagree, fix the doc in the same PR or open an issue. A field with no source renders "non vérifié"; it is never invented. | `docs/AGENTS.md` |

## 2. Audiences

| Audience | Who | Comes with | Language | Lands on |
|---|---|---|---|---|
| **Player** | Someone who plays or might play on Arffornia, alone or with friends | "How do I join, what do I do tonight, which machines do I need for my play style?" | FR and EN | Start here / Player, then the website `/wiki` (live: the in-game guide's pages with item recipes) and the in-game guide (spec 021) |
| **Admin** | Brian and future staff running the server, and the operator of the cluster | "How do I change the progression, give a reward, deploy, roll back, see what broke?" | EN | Start here / Admin |
| **Contributor** | A human who changes code, content, art or docs | "Where do I commit, how does X flow, how do I test, how do I add a machine?" | EN | Start here / Contributor |
| **Agent** | An AI agent with a ticket in one repo | "What are the rules, where is the truth, what proves I am done?" | EN | Start here / Agent, then the repo `AGENTS.md` |

Brian is also the designer of the game. His questions ("is the progression logical and fun,
which machine serves which category, what must I decide?") are served by the Game design and
Game reference sections and linked first from the Admin path.

Players come in four personas (spec 017 `personas-and-playthroughs.md`): the newcomer to modded,
the optimiser, the magic/farming lover, and friends playing 2 h per evening. Section 5.1 and
section 12 serve each one.

**Player docs live where players are.** The project docs stay English ([ADR-0002](../decisions/0002-english-codebase-bilingual-players.md)).
Spec 021 owns the player guide: GuideME Markdown in Arffornia_Mods, generated pages from Mods
datagen, the same files rendered on the website `/wiki`. **This blueprint does not write guide
pages.** The docs site Player path is short and English. It links to the website `/wiki`, which is live
(`routes/web.php:55`, `WikiController`), and to fallback pages on this site for what the guide does
not cover yet (section 5.1).

**What the docs add beyond the in-game recipe browser (EMI/JEI).** EMI shows one recipe at a time.
The Game reference adds why each machine exists and what it is never used for, which categories a
machine serves, total raw cost, the gain of each alternative against its base, routes per play style,
and the proofs. It does not try to replace EMI for browsing single recipes.

## 3. Information architecture

### 3.1 Site map

Each top-level section has one Diataxis kind. **Bold** is new. Eleven top-level entries.

```
Home                          landing (section 4)
Start here                    **4 paths: player, admin, contributor, agent · Playable slice**
Learn          (tutorial)     **Trace an item from raw to a milestone · Your first machine page ·
                                Trace a vote to a reward · Your first agent ticket ·
                                Your first alternative recipe (planned, section 6.4)**
Game design    (explanation)  **Vision · Progression model · Rules we never break ·
                                Arffornia machines and why each exists · Alternative recipes ·
                                Mod categories · Play styles · Personas and playtests**
Game reference (reference,    **Stage map · Milestones · Machines · Materials · Categories ·
               generated)       Mods · Alternative recipes · Routes per play style ·
                                Completability and balance report**
Architecture   (explanation   Context (C4-1) · Containers (C4-2) · **Environments** · Data flows ·
               + reference)     **Progression data path · Release flow · Agent workflow** ·
                                Tech stack · Repositories · **Quality goals · Risks and debt**
Components     (reference)    one page per repo, same skeleton (section 7.6)
How-to         (how-to)       **Play as a team · Add a mod · Tag a mod · Add a machine · Add a material ·
                                Add an alternative recipe (planned) · Refresh the game data ·
                                Run the completability check · Draw a diagram · Release the mod ·
                                Release the website · Release the launcher · Deploy to staging ·
                                Open a playtest slot · Translate a string**
Runbooks       (how-to, ops)  as today + **world backups (from infra) · rollback · incident**
Records                       **Decisions (log + ADRs) · Specs · Research · Archive**
Glossary       (reference)    grown: every term Brian uses, with its French word
```

Nav rules:

- Top level stays at 12 entries or fewer (11 today); Material `navigation.sections` renders them as groups.
- `Records` groups the dated material: Decisions, Specs, Research, and Archive for implemented specs
  (open point 3). URLs stay as they are; only the nav moves.
- Every section has an `index.md` that says in two lines what the section is for and lists its
  pages with one line each (`navigation.indexes` is already on).
- `Chantiers` and `Roadmap` leave the top level. The plan lives in GitHub project 4
  "Arffornia Planning" (root `CLAUDE.md`); the docs link to it from Home and from Admin.
  `chantiers.md` stays reachable from the Admin path and from Records, because `docs/AGENTS.md` still
  requires updating it on initiative changes. This blueprint does not change that rule or ADR-0008.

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
| Specs 002, 003, 022, 025, 026, 027, 028 | Records / Specs; their current rules feed Game design and Game reference | each gets a "Replaced by" line once its reference page exists |
| `roadmap.md`, `chantiers.md` | Admin path and Records, out of top nav | roadmap points to project 4 |
| `glossary.md` | Glossary | Beta, Jalon, Noyau, Assembler, Arffs, staging, test slot, playtest slot, keystone, alternative recipe, category, play style (inventory finding 7) |

### 3.3 arc42 coverage

arc42 is the checklist of questions the Architecture and Game design sections must answer.

| arc42 | Arffornia page | Today |
|---|---|---|
| 1 Goals | Home "Why" + Game design / Vision | partly |
| 2 Constraints | Game design / Rules we never break: power and locks (log 2026-12-09: never force a mod; amended 2026-12-16: never another mod's energy in a base recipe, allowed in an alternative), art rules (log 2026-12-16: no glow, no conveyor belts in tier-1 machines, nothing tall and busy on top; machine screens: direction A with B's glass tank gauge, owner 2026-12-17, [docs#190](https://github.com/Arffornia/docs/pull/190)), platform (NeoForge 1.21.1, one-workstation budget) | no |
| 3 Context | Architecture / Context (A1) | no |
| 4 Solution strategy | Architecture / index "Key properties" | yes |
| 5 Building blocks | Containers (A2), Components, Repositories (A6) | yes, stale |
| 6 Runtime | Data flows (A4, A5, A8, A9), Progression data path (A7) | 2 of 5 |
| 7 Deployment | Environments (A3), Release flow (A10) | partly, stale |
| 8 Crosscutting | Identity planes (A12), i18n, telemetry, data model (A13), Agent workflow (A11) | scattered in ADRs |
| 9 Decisions | Records / Decisions | yes |
| 10 Quality | Quality goals: completability and balance proofs, UX gate, visual quality pipeline, test pyramid (A14) | no |
| 11 Risks | Risks and debt, fed from `ops/beta1-gaps-*.md` and discoveries | no |
| 12 Glossary | Glossary | thin |

## 4. Landing page

The Home page answers, in this order, without scrolling past the second screen on a laptop:

| Block | Content | Notes |
|---|---|---|
| 1. One-paragraph pitch | What Arffornia is: a NeoForge 1.21.1 server of about 330 mods, a Satisfactory-like progression where shared Arffornia machines gate the big milestones of each mod, and alternative recipes reward players who combine mods without forcing them. | Keep today's first paragraph, add the 2026-12-16 vision in one sentence. Mod count read from the pinned game data. |
| 2. Four path cards | Player · Admin · Contributor · Agent. Each card: who it is for, the first question it answers, "Start" link. | Material grid cards (`md_in_html` + `attr_list`, both enabled). |
| 3. The picture | Stage map (B1) as the hero image, with the ecosystem diagram (existing `ecosystem.*.svg`) one click away. | Today the hero is the runtime diagram; that is a contributor picture, not a first picture. |
| 4. Status strip | Current jalon (Beta 1), game-data date and modpack version, last completability and balance proof date, links to project 4, the status page, the mod and modpack release pages. | Values that live in this repo (pinned game data, `summary.json`) are generated; values that live in other repos are links, not copied numbers. |
| 5. "I want to…" table | Today's table, extended: play tonight with friends, change the progression, add a machine, add a mod, deploy, find a decision, report a bug. | One row per real task, each pointing to a how-to. |
| 6. At a glance | Today's table, facts refreshed (Laravel 13, PHP 8.5, Java 21, Garage, staging and slots). | Each value cites its file in an HTML comment so a checker can verify it later. |

Not on Home: architecture details, spec list, changelog prose.

## 5. Onboarding paths

Each path is a page under `docs/start/` with numbered steps. A step names the page and what the
reader can do after it. A path ends with a **done-when** line that names an action an evaluator can
check, never "can say what X is".

### 5.1 Player (`start/player.md`) and Playable slice (`start/slice.md`)

| # | Step | Page |
|---|---|---|
| 1 | Join and play: install the launcher, sign in with Microsoft, join the server | website download page and the launcher README "Beta launcher" section |
| 2 | Your first evening: tour, kit choice, Space Elevator, first machine, first milestone | Player journey diagram (B12) + the in-game tutorial (spec 023) |
| 3 | Pick a play style: tech, magic plus farming, or the playable slice; see the route and the power each stage uses | Game reference / Routes per play style + Start here / Playable slice |
| 4 | Play as a team: split roles by category, who builds which multiblock, what fits in one evening | How-to / Play as a team |
| 5 | Which mods are in which category, and why combining them pays | Game reference / Categories + Alternative recipes |
| 6 | Where to read in game and on the web | the website `/wiki` (live) and the in-game guide; the fallback pages above for what they do not cover yet |
| 7 | Where to ask and how to report a bug | community links, crash report flow |

Done when: the reader joined the server and delivered milestone 1 (checked in a playtest by the
evaluator, section 12).

The path is English like the rest of the site. French players get the same content through the
spec 021 guide; until it ships, the Player path page carries a short French summary block at the
top (the one exception to ADR-0002 on this site, open point 5).

**Playable slice page.** One page for the slice of the playable-slice plan (docs PR #183): Create,
AE2, Ars Nouveau and Farmer's Delight (owner decision 2026-12-16). It shows, per stage of the slice: the milestones, the Arffornia machines needed,
the power each accepts, one route per play style, and the alternatives on offer with their gain.
It starts hand-written with status `draft` and becomes generated once gamedoc runs (step 4).

**How-to / Play as a team.** Roles by category (one player on tech, one on magic or farming, one on
logistics and storage), shared team progression (spec 017, ADR-0017), the order of Noyau modules and
Space Elevator deliveries (B11), the multiblocks with their block counts (B10), and an
evening-sized goal list: one row per milestone with a time estimate. Time estimates come from the
persona simulations and playtests of the slice plan; a milestone without a measured time shows
"non vérifié", never a guess. The page tells the reader which parts are worth finding out in game
instead of reading here (spoiler policy, section 6.5).

### 5.2 Admin (`start/admin.md`)

| # | Step | Page |
|---|---|---|
| 1 | Where the truth lives: project 4, the decision log, the newest handoff, the status page | Start here / Admin intro (copied as links, not text, from root `CLAUDE.md`) |
| 2 | The progression as a designer sees it | Game design / Progression model, Stage map (B1), Shared machines coverage (B3) |
| 3 | Change the progression safely: editor draft, validate, publish, completability and balance proof | How-to / Change the progression + Progression data path (A7) |
| 4 | Give a reward, open a crate, manage ranks | How-to pages from specs 008, 009, 020 |
| 5 | Environments: prod, staging, test slot, playtest slots; who may deploy where | Architecture / Environments (A3); owner rule 2026-12-15 "agents may deploy to staging" |
| 6 | Release the mod, the website, the launcher, the modpack | Release flow (A10) + How-to / Release … |
| 7 | When something breaks: observability, backups, rollback | Runbooks |

Done when: the reader moved one milestone in a staging draft, ran the completability check on it,
and wrote down which environment the change reaches first and how to roll it back.

### 5.3 Contributor (`start/contributor.md`)

| # | Step | Page |
|---|---|---|
| 1 | The system in two pictures | Context (A1), Containers (A2) |
| 2 | Where to commit to change X | Repositories (A6) |
| 3 | Set up your machine | How-to / Dev setup (Linux, NixOS, macOS) |
| 4 | Ground rules: English code, FR/EN player text, no secrets, owner libraries kept | Contributing index (today's ground rules) |
| 5 | Tutorial: trace an item from raw to a milestone and run the completability check on it | Learn / Trace an item from raw to a milestone (spec 028 data) |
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
reads the **pinned game data** of this repo and writes `docs/game/**`. Generated pages start with
`<!-- generated by scripts/gamedoc.py from docs/game-data/<date>/ on <date>; do not edit -->` and
show the game-data date in the page header. `make check` regenerates them from the pinned set only
(no game, no network) and fails on a diff.

### 6.1 Pinned game data

CI has no game, and today the only committed progression snapshot is `current-tree-2026-07-31.json`.
The generator therefore reads one committed folder:

```
docs/game-data/<date>/
  recipes.jsonl  items.jsonl  tags.json     # /arffornia dump recipes (DumpCommand.java)
  model.json                                # progression snapshot (GET /api/progression/model)
  machine_info/<id>.json                    # copied from the mod, section 6.2
  summary.json                              # mod jar version, modpack version, mod count, dump date
```

| Question | Answer |
|---|---|
| Who refreshes it | Target: an Arffornia_Mods CI job (the GameTest server workflow already starts a server) runs the dump and uploads it as an artifact; a docs PR copies it in. Until that job exists: a manual "Refresh the game data" PR by whoever holds the game slot, following How-to / Refresh the game data. |
| How often | At each mod release and before each playtest of the slice. |
| Which folder is used | The newest; `game-data/LATEST` names it. Older folders are deleted after one release so the repo stays small. |
| Mod categories | `docs/specs/017-progression-model/mod-tags.json`, read as is. |

**Precedence for Arffornia recipes.** The mod's shipped data recipes, as found in the dump, win.
Spec 028 `items.jsonl` / `recipes.jsonl` are input only for items the dump does not contain yet.
The existing `RECIPES=` override replaces a dump recipe of the same id, so gamedoc filters the spec
file to ids absent from the dump before passing it. Each generated page names the source it
used per recipe ("dump" or "spec 028 proposal"); a spec-sourced recipe renders with the `planned` badge.

### 6.2 Machine metadata (to be specified)

The fields that explain a machine do not exist in code yet. `MachineType` in Arffornia_Mods carries
the id, slot layout, energy capacity, max receive and title key. It has no accepted power sources,
footprint, physical process or process steps. The machine screen direction is direction A with B's glass tank gauge, owner 2026-12-17, [docs#190](https://github.com/Arffornia/docs/pull/190);
direction C was superseded.

Proposal, owned by Arffornia_Mods (a mod spec issue opened in rollout step 1):
`data/arffornia/machine_info/<id>.json`

```json
{
  "id": "arffornia:assembler",
  "power": [{"kind": "firebox", "per_op": "1 coal / 8 ops"}, {"kind": "rotation", "su": 256}, {"kind": "fe", "fe_per_tick": 40}],
  "footprint": [3, 2, 3],
  "process": "tilt hammer",
  "process_steps": ["heat", "hammer", "quench"],
  "never_used_for": ["microelectronics"],
  "categories_served": ["tech", "storage", "farming"]
}
```

Values in this example are illustrative, not data. Until the file exists, B4, B8 and B9 are
`planned`, and the matching infobox fields render "non vérifié". The machine screen and the B9 diagram both read `process_steps`, so they cannot drift.

### 6.3 Outputs

| Output | Infobox and sections |
|---|---|
| `game/machines/<id>.md` | **Power chips at the top**: every accepted source (firebox, FE, rotation, magic flux), so a magic or farming player sees at once whether the machine needs tech power. Render (no glow, per 2026-12-16), purpose in one line, physical process (why a hammer), size, unlocked by, categories served. Numbers: craft time per recipe, power per operation, items per minute at base speed. Process diagram (B9). Recipes: base and alternative, input mods as category chips. Used in. Source. |
| `game/materials/<id>.md` | Made in, recipe with time and power, total raw, used in (reverse lookup), first stage reachable, categories that consume it. |
| `game/categories/<tag>.md` | Mods in the category, Arffornia components it consumes, stages where it appears, alternatives that reward it. Header: tag coverage ("N of M mods tagged") and an "Untagged mods" list at the end, so the page never looks complete when it is not. |
| `game/mods/<mod>.md` | Categories (or "untagged"), first milestone stage, machines it feeds, exclusions (`excluded-mods.md`). |
| `game/stages.md` | Stage map (B1), milestone counts per stage against the target curve. |
| `game/routes.md` | For each play style (section 6.4), one route through each milestone: machines used, power used, mods used. A milestone with no route for a style is listed first, in red text, as a gap for Brian. |
| `game/alternatives.md` | Every alternative recipe: base vs alternative, mods and energies combined, gain (yield, time, power), balance result (section 6.4), and proof the base path stays completable. Planned until the alternative-recipe data shape is specified. |
| `game/completability.md` | Latest proof per stage and per play style, balance findings, failing items if any, game-data date. |

Numbers come from the dump's recipe JSON (counts, processing time, energy where the recipe type
carries them) and from `machine_info`. `recipe_graph.py` ignores counts and energy for the
completability proof; gamedoc reads them only for display. A recipe type whose JSON has no time or
energy field shows "non vérifié".

### 6.4 Proofs per play style and balance

**Play styles.** Each style is a set of allowed mods and power kinds, in
`docs/specs/017-progression-model/play-styles.json`:

| Style | Mods allowed | Power allowed |
|---|---|---|
| tech-only | all mods tagged tech, power, processing, logistics, storage, automation, plus vanilla | FE, rotation, firebox |
| magic plus farming | all mods tagged magic, farming, food, plus vanilla | magic fluxes, firebox |
| slice | the four slice mods plus vanilla | whatever those mods provide, plus firebox |

`recipe_graph.py check --style <name>` filters recipes to the style's mods and drops machines whose
`machine_info.power` has no allowed kind. A milestone that fails for a style is not a CI failure
(not every milestone must suit every style) but it lands on `game/routes.md` as a gap. The
rule "never another mod's energy in a base recipe" (log 2026-12-09, amended 2026-12-16) is checked:
an Arffornia machine whose base recipes need one mod's energy fails CI; its alternatives may.

**Balance** (`recipe_graph.py balance`), so alternatives stay "rewarded, not overpowered":

| Check | Fails when |
|---|---|
| No loop | A cycle of recipes, counted with item amounts, returns more of an item than it consumes. |
| Gain cap | An alternative's yield exceeds its base by more than the cap. Spec 029 ([docs#185](https://github.com/Arffornia/docs/pull/185), not merged) owns the bands (gain 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0 in raw cost per output, no speed gain; its D2, open) and its `scripts/alternatives.py` ([docs#187](https://github.com/Arffornia/docs/pull/187), not merged) lints them; this check reuses that code rather than a second cap file. |
| Category not made pointless | An alternative makes the base output of a whole category's machine cheaper than that machine's own cheapest route, at the same stage. Warning, reviewed by a person. |
| Never the only route | Removing all alternatives leaves every milestone completable (already the base-path proof). |

Results show on `game/alternatives.md` and `game/completability.md`. Until the alternative-recipe
data shape is specified, the balance check runs on the 3 optional combo recipes of spec 028 (log
2026-12-09) as its fixtures.

**Alternative recipes need a spec first.** Only spec 028's combo recipes and the 2026-12-09
principle (3) exist. Before B6, B7, `game/alternatives.md` and the tutorial "Your first alternative
recipe" become generated, a spec must define the alternative-recipe data shape and how
`recipe_graph` tells base from alternative. Until then B6 is a hand-drawn proposal with the
`planned` badge.

### 6.5 Spoiler policy

One policy for every page and every output: **show everything, fold what comes later.** A static
page cannot know a player's unlocks, so nothing is hidden. Recipes and alternatives of stages later
than the page's own stage sit in a collapsed `??? spoiler "Stage N"` block. Team play and routes
pages fold the same way. The spec 021 guide decides its own in-game behaviour; this blueprint only
asks that it does not claim to hide what the public site shows.

## 7. Page templates

### 7.1 Front matter (every page)

```yaml
---
type: tutorial | howto | reference | explanation | component | runbook | spec | adr | research
status: current | draft | planned | retired
audience: [player, admin, contributor, agent]   # one or more
owner: brian | docs-agent | <github login>
reviewed: 2026-12-16                            # last time someone checked it against code
sources: [scripts/recipe_graph.py]              # files the page states facts from; optional for explanation
---
```

ADRs and specs keep their own status vocabulary. For `type: adr` the existing
`status: proposed | accepted | superseded | rejected` stays and `doccheck` maps it to the badge
(accepted → current, proposed → draft, superseded or rejected → retired). For `type: spec` the
header-table status maps the same way (implemented → current, proposal → draft). ADR and spec pages
are exempt from the four-value enum.

A `scripts/doccheck.py` step in `make check` fails when `type` or `status` is missing, when a
page's required headings (below) are missing, or when a page under `game/` differs from its
generated output. It warns when `reviewed` is older than 90 days on a `current` page whose
**docs-repo** `sources` changed since (warning first, error after the rollout). Docs CI does not
check out other repos, so cross-repo staleness (for example a page citing
`Arffornia_Website/routes/api.php`) is checked only by the agent-kit `automations/doc-gardener.md`
run, which has the whole workspace and opens a docs PR. Material renders `status` as a badge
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
A tutorial teaches only what exists in the game data; a tutorial about a planned feature carries
the `planned` badge and is not linked from a path.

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
<power chips>                                                   (machines only, first line)
<infobox: render | made in | power | time | rate | unlocked by | categories>   (Material grid card, right column)
<one-line purpose>
## Process                 (machines only; B9 diagram)
## Recipes                 (tabbed: base | alternatives; later stages folded per 6.5)
## Used in
## Routes                  (one line per play style)
## Unlocked by
## Categories
## Source                  (generator, game-data date, recipe source per row)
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
reference. ADRs keep `decisions/template.md` and their front matter (section 7.1).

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
| A7 | `progression-data-path` | How does a progression go from the editor to a locked recipe in game and back to the viewer? Draft, validate, publish; datapack and model served; mod loads them; `arffornia:staged` lock; delivery in the Space Elevator; state synced to the team and shown on the website. | sequence (numbered request path, lettered background sync) | `Arffornia_Website/routes/api.php:45-54,108-127` (`progression/model`, `progression/datapack`, drafts, state, embed); `Arffornia_Mods/.../recipe/pack/`, `recipe/staged/`, `progression/` (`Progressions` refresh/sync); ADR-0006; ADR-0017; spec 017 | new, highest priority of the A list |
| A8 | `progression-proof` | How do we prove the graph is completable and balanced? Dump recipes, pin in `game-data/`, compact, check per play style, balance, report, CI gate, docs reference. | topology, pipeline band (in `arffornia-delivery`) | `Arffornia_Mods/.../graph/DumpCommand.java`; `docs/scripts/recipe_graph.py`, `progression_gen.py`, `progression_check.py`; `docs/Makefile` `progression-check`; spec 017 `completability.md`, `generator.md` | new |
| A9 | `shop-and-crates` | How do a shop purchase, a crate key and a reward claim share one flow? | sequence | `Arffornia_Website/app/Http/Controllers/{WalletController,PaymentApiController}.php`; rewards routes; `Arffornia_Mods/.../crate/`, `shop/`; specs 008, 020; ADR-0018 | new |
| A10 | `release-flow` | From a merged PR to players: who builds, signs and ships the mod jar, the modpack, the website image and the launcher, and which step is Brian's? | topology, pipeline band (in `arffornia-delivery`) | `Arffornia_Mods/.github/workflows/{build,prerelease}.yml`; `Arffornia_Provisioning/config/server/modList.json` (mod `tag: latest`), `BASE_URL` default `main`; `Arffornia_Website/.github/workflows/build-and-push-images.yml`, `preview-images.yml`; `infra/k8s/config/arffornia/website/values.yaml` (image tag), staging Image Updater in `staging.yaml`; `Arffornia_Launcher_V.5.2/.github/workflows/{release,beta}.yml` (electron-updater); ADR-0013, ADR-0015; root `CLAUDE.md` (tags and prod are Brian's) | new |
| A11 | `agent-workflow` | How does work go from an issue to a merged PR with agents? Orchestrator, implementer in `wt-<repo>-<slug>`, `make check`, `/arffornia:review` stamp, Stop hook, publish, CI, merge; where Brian's gates are. | sequence (in `arffornia-delivery`) | root `CLAUDE.md`; agent-kit `docs/WORKFLOW.md`, `docs/GUARDS.md`, `plugins/arffornia/hooks/hooks.json`, skills `work-ticket`, `review`, `publish`, `handoff`; decision log 2026-11-07 and 2026-11-28 (merge rules) | new |
| A12 | `identity-planes` | Which identities exist (player via Microsoft, Arffornia ID, service clients such as `reward_service`, staff in Keycloak) and who may touch what? | matrix | ADR-0011; `infra/k8s/config/keycloak/README.md`; website roles and Sanctum abilities | new |
| A13 | `data-model` | Which tables hold players, progression, rewards and economy, and which service owns each? | GEN (ER subset from migrations) | `Arffornia_Website/database/migrations/` | new |
| A14 | `test-pyramid` | Which checks prove what (unit, GameTests, completability, balance, playthrough, UX gate, Playwright, Electron e2e) and where they run? | landscape | each repo `Makefile` and `.github/workflows/`; `Arffornia_Mods/.github/workflows/{gametest,ingame-gates,ui-tests}.yml` | new |
| A15 | `content-pipeline` | How a machine goes from function to process sheet, concept, Blockbench model, mod block, GUI and doc page, with Brian's review gates. | topology, pipeline band (in `arffornia-delivery`) | `docs/research/visual-quality-pipeline-2026-12.md`; `Arffornia_Assets/docs/MACHINE-PIPELINE.md` (glow steps to drop first); log 2026-12-16 Assembler rows | new |
| A16 | `content-delivery` | How do mods and configs reach servers and players? | topology | Provisioning README "Changing the modpack", `modList.lock.json`, `config/{shared,server,launcher}`; `infra/k8s/config/arffornia/playtest/pack-files` | exists, **stale** |
| A17 | `tech-stack` | What is it built with? | landscape | `composer.json`, `package.json`, `build.gradle`, infra AGENTS.md | exists, **stale** versions |

Each view follows the house rules of the [diagrams guide](diagrams.md): arrows from client to
listening server, requests only, numbered steps for the request path, letters for background
work, ports as badges, planned items hatched with a target.

### 8.3 GEN diagrams (game design)

| # | ID | Question it answers | Data | Status |
|---|---|---|---|---|
| B1 | `stage-map` | What are the stages, how many milestones each, which mods enter where, where does the magic branch start? One column per stage, mod chips coloured and labelled by category; untagged mods in a grey "untagged" chip. | `game-data/<date>/model.json` + `mod-tags.json` | new, first |
| B2 | `category-map` | Which mods are in each of the 15 categories, how big is each, and how many mods are still untagged? Coverage figure in the subtitle. | `mod-tags.json` + `summary.json` | new |
| B3 | `shared-machines-matrix` | Which Arffornia machines make components for which categories? Rows: the shared machines. Columns: categories. Cell: components. **Shows coverage**; empty columns are the useful output, a list of gaps for Brian. | recipes in game data + spec 028 proposals (badged) | new, first |
| B4 | `machine-fit` | Why this machine for this product? Target rule: the process must fit the product. Examples from existing machines only: tilt hammer at the Assembler (log 2026-12-16), Smelter, Alloy Furnace and Tunnel Kiln. A future delicate-work machine (an engraver for microelectronics) is shown hatched, without glow. | `machine_info` (section 6.2) | **planned** until `machine_info` exists |
| B5 | `materials-tree` | How do the first Arffornia materials chain from raw to components (spec 028 technology story)? | spec 028 `items.jsonl`, `recipes.jsonl`, dump where merged | new, first |
| B6 | `alternative/<id>` | Base recipe left, alternative right: which mods and energies it combines, the gain, the balance result, and proof the base path still works. | recipes + completability and balance report | **planned**; hand-drawn proposal until the alternative-recipe spec exists (6.4) |
| B7 | `alternatives-overview` | Across all alternatives, which mod pairs are rewarded, and is any mod forced? Mods by machines, dashed edges for optional inputs. | recipes | **planned**, same dependency as B6 |
| B8 | `power-sources` | Which power each Arffornia machine accepts, under the 2026-12-09 rule "never force another mod's flux"; one column per play style. | `machine_info` | **planned** until `machine_info` exists |
| B9 | `machine-process/<id>` | What happens inside the machine, step by step? The same steps the machine screen shows (direction A with B's glass tank gauge, owner 2026-12-17, [docs#190](https://github.com/Arffornia/docs/pull/190)), static frames here. | `machine_info.process_steps` | **planned**, one per machine |
| B10 | `machine-structure/<id>` | How do I build the multiblock, layer by layer, with block counts? | structure templates in the mod (spec 021 layer grids) | new |
| B11 | `elevator-and-noyau` | How milestones, Noyau modules and the Space Elevator relate, and in which order a team does them. | specs 025, 026; ADR-0017 | new |
| B12 | `player-journey` | What a new player does in the first two hours, one lane per persona. | specs 023, 027; `personas-and-playthroughs.md` | new |

Order: **B1, B3, B5** first (the stage map for players and Brian, coverage and the materials story
for the 2026-12-16 vision), then **A7, A11, A3, A10** (onboarding and the stale environments), then
the rest with their pages. B4, B6, B7, B8 and B9 wait for their data. A generator ships in the same
PR as its first diagram, and `make check` rebuilds it.

### 8.4 Rules for every diagram

- Title states scope and type ("Container view: Arffornia runtime"); subtitle is the question.
- Legend for every colour, line style and badge. Colour is never the only carrier: every category
  chip carries its text label.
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
| Admonitions | `note` for context, `warning` for things that break, `danger` only for data loss or prod, `??? spoiler` for later stages (6.5). No more than one open admonition per screen. |
| Badges | Status from front matter; mod categories and power sources as chips, always with a text label. |
| Cards | Material grid cards for Home paths and for reference infoboxes. |
| Code | Commands in fenced blocks with copy; one command per line; no prompts (`$`). |
| Screenshots | Real game or real page, light theme by default, GUI scale 2, cropped to the subject, alt text says what the reader should see. |
| Machine renders | Owner art rules apply: no glow or emissive light, no conveyor belts in tier-1 machines, nothing tall and busy on top. A render that breaks a rule does not ship in docs. |
| Links | Relative links checked by `mkdocs build --strict`; external links listed per page under "Sources" when they back a claim. |

### 9.2 One palette for the docs

Noodle already uses Tailwind 400 (dark) / 600 (light) per element kind. GEN diagrams import the
same values from one file, `scripts/palette.json`, so both families read as one system.

**Scope.** The palette is the docs' own. Reuse by the website graph viewer (which already shows tag
chips on `/progression` and `/mods`, without fixed colours) and by the in-game graph is out of scope
here: neither can read the docs repo at build time. When either adopts it, the source moves to
Arffornia_Assets as a published JSON, each consumer copies it, and a drift check in each repo
compares its copy to the source.

**Category hues.** Proposed (Tailwind names; to be confirmed by Brian, open point 2). Before the
table is fixed: list the hues Noodle reserves for element kinds and drop them from this table, so a
category chip never reads as a Noodle element.

| Category | Hue | Category | Hue | Category | Hue |
|---|---|---|---|---|---|
| tech | sky | logistics | indigo | mobility | cyan |
| magic | violet | power | yellow | combat | red |
| farming | lime | processing | orange | building | stone |
| food | amber | automation | blue | exploration | teal |
| storage | emerald | tools | rose | decoration | pink |

Storage and tools moved off slate and zinc, which were indistinguishable from stone. Fifteen hues
are past what colour alone can separate, so the text label on every chip is mandatory, not a
fallback. The validator runs three checks before the table is fixed: contrast on both themes,
pairwise distinguishability (CIEDE2000, categorical mode of the dataviz validator) for normal
vision, and the same for deuteranopia, protanopia and tritanopia simulations. Pairs that fail get
a pattern or icon in diagrams (sky / blue / indigo / cyan / teal are the likely ones).

## 10. Agents and search

- Keep Material's built-in search; add the `tags` plugin keyed on `type`, `audience` and
  category. Algolia DocSearch only if search becomes a real problem.
- Publish `llms.txt` (section list with one line per page) and a raw `.md` next to every HTML page,
  through `mkdocs-llmstxt` or a 30-line script in `make build`.
- Repo `AGENTS.md` files keep only commands, map and repo rules, and link to the docs for anything
  cross-repo. The agent-kit `automations/doc-gardener.md` run checks the `reviewed` dates and the
  cross-repo `sources` diff (section 7.1) and opens a docs PR.

## 11. Rollout

| Step | Work | Size | Proof |
|---|---|---|---|
| 0 | Fix the stale facts first (inventory "suggested fix order" 1-2): stacks, rewards over API, glossary, specs index, board name, Noodle refresh with staging and slots | M | `make check`; `drift.py` clean |
| 1 | Pinned game data: first `docs/game-data/<date>/` from a manual dump, How-to / Refresh the game data. Tag every mod in `mod-tags.json` (about 330; 69 today), or mark the rest untagged in the data. Open the Mods issue for `machine_info` (6.2) and the spec issue for alternative-recipe data (6.4). | M | gamedoc reads the folder offline; coverage figure printed |
| 2 | New nav skeleton (3.1) with index pages; Home rebuilt (4); **Player path and Playable slice page** (5.1), hand-written, fallback pages for spec 021 | M | `mkdocs build --strict`; no dead link on the Player path; newcomer evaluator (12) |
| 3 | Shared `palette.json` with the three validator checks; diagrams **B1** and B2 on `game/stages.md` and `game/categories/` | M | an evaluator reading only B1 says which stage a named mod enters |
| 4 | `scripts/gamedoc.py` + machines, materials, categories, mods pages from pinned data, with numbers and power chips; B3 and B5 | M | generated pages diff-clean in CI; the Assembler page names its recipe source per row (dump or spec 028) |
| 5 | Front matter `type`/`status` on every page with the ADR and spec mapping (7.1), `doccheck.py` in `make check`, status badge override | M | a page without `type` fails CI; ADR pages pass with their own status |
| 6 | Play styles and balance: `play-styles.json`, `recipe_graph.py check --style`, `recipe_graph.py balance`; `game/routes.md`, `game/completability.md`; Playable slice page generated; How-to / Play as a team | M | magic and farming evaluator (12) finds its route to stage 2; balance check fails on a test loop fixture |
| 7 | Game design pages extracted from specs 017/026/027/028 and the decision log, including Rules we never break; specs get "Replaced by" | M | each rule has one home; grep finds no duplicate rule text |
| 8 | `arffornia-delivery` Noodle system; views A7, A11, A3, A10 | M | Noodle lint clean, both themes exported |
| 9 | Admin, Contributor, Agent paths and the tutorial "Trace an item from raw to a milestone" | M | persona evaluation (12) |
| 10 | Once their data exists: `machine_info` pages and B4, B8, B9; alternatives spec pages, B6, B7, `game/alternatives.md`, tutorial "Your first alternative recipe" | M | balance check green; optimiser evaluator (12) |
| 11 | Remaining A and B diagrams with their pages; `llms.txt` | M | link check, lint |
| 12 | Zensical trial (mkdocs-material 9.7 is in maintenance mode) | S | same nav, `make check` green; not during Beta 1 |

Dropped from the first draft: a client-side recipe explorer on `game/`. EMI covers single-recipe
browsing in game, and the material pages give total raw and reverse lookup. It comes back only if
the optimiser evaluation (section 12) fails for lack of a tree view.

## 12. How we know the docs work

Persona-based evaluation, same practice as the game: one fresh evaluator agent per persona, given
only the Home URL and one task, scored on time, wrong turns and the correctness of its answer.
Player tasks are real goals, not definitions. Where a task needs the game, the evaluator's answer
is checked against a playtest run on a playtest slot, never on the shared game slot without its lock.

| Persona | Task | Pass |
|---|---|---|
| Newcomer to modded | "I have never played modded. Get me into the server and through milestone 1." | follows the Player path with no dead link and names the launcher, the server, the first machine and what milestone 1 delivers; in a playtest, the steps work as written |
| Optimiser | "Which alternative for steel gears pays best at stage 2, what does it cost in time and power, and is there a loop to exploit?" | names the alternative, its gain and its numbers from Game reference; reports the balance result instead of a loop |
| Magic and farming lover | "I play magic and farming only. Plan my route to stage 2: which Arffornia machines, with which power?" | a route from `game/routes.md` with no tech-only power, or the gap listed there |
| Friends, 2 h per evening | "We are three, we have 2 hours tonight. What can we finish, and who builds what?" | an evening goal list and a role split from How-to / Play as a team, with times marked measured or "non vérifié" |
| Admin | "A milestone recipe is wrong in prod. Where do you fix it, how do you prove it, how does it reach players?" | names the editor draft, the completability and balance checks, the environments in order |
| Contributor | "Which machine makes the crystal detector, and what unlocks it?" | answers from Game reference in under 3 page views |
| Agent | "You have Mods#NNN. Which checks must pass before you stop, and where do you log a decision?" | `make check`, review stamp, decision log row |

Two rounds below 7/10 on the same path: change the page structure, not the wording.

## 13. Open points for Brian

Point 4 is decided: "Roadmap" and "Chantiers" leave the docs top menu (owner, 2026-12-16,
[decision log](../decisions/log.md)). The others are **open, for Brian**, each with a recommendation.

1. Spoiler policy (6.5): alternatives are already decided visible to all (owner, 2026-12-16). Open: fold
   later stages on the public site rather than hide them. Recommendation: yes; a static page cannot know a
   player's unlocks.
2. Category colours: confirm the table in 9.2 for the docs; website and graph reuse later.
   Recommendation: yes, with icons so colour never carries meaning alone.
3. OK to move implemented specs to Records / Archive once their reference page exists (content
   kept, nav moved)? Recommendation: yes; URLs do not change.
4. **Decided 2026-12-16.** Roadmap and chantiers out of the top nav, with project 4 as the plan.
5. A short French summary at the top of the Player path until spec 021 ships, as the one exception
   to English on this site? Recommendation: yes; players read French first (it needs an exception to ADR-0002, which makes docs English).
6. Balance cap for alternatives: superseded by spec 029 D2 (gain bands, cap 2.0 in raw cost per
   output). Recommendation: answer it there, not here.

## Review notes

Two independent reviews of the first draft (player value 4/10; implementability 5/10). All their
findings were applied except the parts below.

- **Recipe explorer "already on the website".** Partly right: the website `/wiki` shows each item's
  recipe and uses (`WikiController`), and the Player path links to it. A cross-mod recipe explorer is
  dropped from the rollout (section 11) and returns only if the optimiser evaluation needs it.
- **Ship the playable-slice page right after the stage map.** Applied, but the page ships
  hand-written in step 2, before the stage map, because it depends on the slice plan, not on
  gamedoc. It becomes generated in step 6.
- **"No alternative-recipe data exists".** Mostly right; spec 028 does carry 3 optional combo
  recipes (log 2026-12-09). They serve as balance-check fixtures; B6 and the alternatives pages
  still wait for a spec of the data shape.
- **Hide locked alternatives on both outputs.** Not taken: a static site cannot know a player's
  unlocks, so the policy is a spoiler fold, not hiding (6.5). The docs no longer write a player output.
- **Time estimates per milestone.** Applied with a limit: only measured times are shown; unmeasured
  milestones say "non vérifié" rather than an estimate an agent made up.

## Sources

- `ops/burst-2026-12-16/docs-sota.md` (Stripe, Tailwind, Rust book, Kubernetes, Cloudflare,
  Supabase, Vercel, Factorio wiki, Create Ponder, GuideME, Diataxis, C4, arc42; sources listed there).
- `ops/burst-2026-12-16/docs-inventory.md` (stale and missing pages, with file:line evidence).
- [Decision log](../decisions/log.md): 2026-12-09 power and locks principle and spec 028 combos;
  2026-12-15 staging for agents; 2026-12-16 machine screens rejected (direction C superseded), no conveyor belts in tier-1 machines, no glow.
- [Spec 021](../specs/021-unified-guide.md) (guide source in Arffornia_Mods, one source per page);
  [spec 028](../specs/028-first-arffornia-materials.md) items and recipes;
  spec 017 `completability.md` (counts and energy ignored by the proof).
- Playable-slice exec plan, docs PR #183 (slice mods, +100 % yield cap, `mod-tags.json` gaps).
- `docs/mkdocs.yml`, `docs/Makefile` (`progression-check`, `RECIPES=`), `docs/AGENTS.md`, [Diagrams](diagrams.md).
- `Arffornia_Website/routes/api.php`, `packages/progression-graph/src/tags.ts`;
  `Arffornia_Mods/AGENTS.md`, `MachineType`; agent-kit `plugins/arffornia/`.
