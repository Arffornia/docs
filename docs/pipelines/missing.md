# Missing pipelines

Proposed designs, ranked by how much they serve the owner's vision of 2026-12-16: a logical, tested and fun
progression; few shared Arffornia machines that gate big milestones; alternative recipes that reward using several
mods and never force them; a playable Create + AE2 + magic + agriculture slice. Every design reuses existing tools
and follows the runtime rule of the [innovation report](../research/pipelines-2026-12/innovation.md): **AI at authoring time, plain validated data at run time**.

Nothing here is decided. Each design names where the owner decides.

## M1 Machine and component roster

**Purpose.** Decide which shared machines exist, what each makes, for which mod categories, before any art.

```mermaid
flowchart LR
    cats["mod-tags.json<br/>categories"] --> comp["Component catalogue<br/>(data)"]
    comp --> roster["Machine roster<br/>(data)"] --> lint["Roster lint"]
    lint --> sheet["Process sheet<br/>per machine"] --> owner["Owner: roster<br/>sitting, once"]
    owner --> v1["V1 concepts"]
    owner --> m2["M2 alt recipes"]
    owner --> c4["C4 code"]
    sheet --> v6["V6 GUI diagram"]
```

| | |
|---|---|
| Inputs | `mod-tags.json`, the dump, spec 028 items, machine inventory |
| Outputs | `components.json` (component, real-world process, consuming categories, stage, producing machine, product class), `machines.json` (function, product classes, components, drives, mods needed, footprint), process sheets |
| Gates | few distinct machine kinds (cap set by owner, see [owner decisions](index.md#owner-decisions-needed)); each kind may appear at many points of the graph (2026-12-08 "many big machines"); every `mod-tags.json` tag covered; each machine serves 3 or more tags; no machine per mod; item product class in the machine's classes; every gating machine runs on the neutral drive plus at least one non-tech option (magic flux), per power and locks (2) |
| Product classes | closed enum in the schema of `components.json`, each mapped to an allowed real-world process. Proposal for owner approval: `hard-metal-part` (hammer, anvil, forge), `sheet-press` (press, roller), `precision-electronic` (laser, etching, inscriber), `chemical-fluid` (mixer, still, reactor), `organic-agri` (mill, press, ferment), `arcane-catalyst` (infusion without glow), `structural` (assembler, crafting table) |
| Tests | `scripts/test_roster_lint.py` in `make check`, with fixtures that fail before the code exists: a machine serving 2 tags, an item whose class the machine cannot make, a gating machine with a tech-only drive |
| Human decides | the roster and each machine's function, on one page, not per image |
| Owner paths | proposed: docs `docs/specs/017-progression-model/components.json`, `machines.json`, `scripts/roster_lint.py` |

## M2 Alternative recipes and balance

**Purpose.** Generate, price and prove alternative recipes. Turn persona hours into a CI report.

```mermaid
flowchart LR
    roster["M1 roster"] --> propose["LLM proposes alts<br/>offline"] --> proofs["Proofs: never forced,<br/>cost band, multi-mod,<br/>function fit"]
    proofs -- "reject with reason,<br/>3 retries" --> propose
    proofs --> pair["Pairwise round<br/>among survivors"] --> sim["Monte Carlo<br/>persona sim"]
    sim --> report["Report: P10/P50/P90,<br/>alt uptake, payback"] --> owner["Owner: band,<br/>reward ceiling"]
```

| | |
|---|---|
| Inputs | compact graph, roster, `cost_units.json` (exchange rates between FE, SU·s, mana and raw items, derived from the pack's generators; an owner-decision row) |
| Outputs | alt recipe data, cost report, persona hours per stage |
| Gates | proofs of the [improvement plan](improvement-plan.md#alternative-recipe-proofs): never forced, every play style, no arbitrage, renewability priced, no dominant route (blocking); an alt that never pays back within its stage is pointless, one that halves a stage is overpowered; first delivery under 20 min (G3) as a test |
| Group play | progression is per team (team-owned machines, 2026-12-09) unless the owner decides otherwise; stage targets are also given as 2-hour session goals with a checkpoint reward; the persona sim runs a team that splits roles (one magic, one Create) and reports whether one supplier can skip the "use more mods" goal for the others |
| Tests | `scripts/test_cost_model.py` in `make check`, with fixtures that fail first: an alt at ratio 0.5, a forced alt, a positive-yield cycle, a farm input priced at zero |
| Human decides | target hours per stage, cost band, reward ceiling |
| Owner paths | proposed: docs `scripts/cost_model.py` (`scipy.optimize.linprog` or a hand LP), `scripts/persona_sim.py` |

The Discovery Bench (idea 1 of the [innovation report](../research/pipelines-2026-12/innovation.md)) is a
player-facing layer on this pool: part of the alts are hidden until a team finds them, credited to the discoverer.
Hidden alts will be datamined within days, so the reward is for the first discovery (credit, cosmetic), not secrecy.
Scope (team or server-wide) is an owner decision. It needs no runtime AI. Prototype in docs only first: 50 candidates for
the slice, accept rate, persona score.

## M3 Arffornia items

**Purpose.** One flow for a new Arffornia item (material, component, part) from catalogue row to game.

```mermaid
flowchart LR
    row["Component<br/>catalogue row"] --> icon["V4 icon<br/>provenance"] --> lang["EN + FR names<br/>i18n-sync"] --> recipe["Datagen recipe<br/>from roster"]
    recipe --> gt["GameTest"] --> dump["Dump and C1 check"]
```

| | |
|---|---|
| Gates | id in the catalogue; icon lint; lang parity; recipe produced by an allowed machine class; no dead end (consumed or a reward) |
| Human decides | names in batch |

## M4 Vertical slice integration

**Purpose.** Take a slice (default Create + AE2 + one magic + one agriculture mod) from graph to a playable owner test.

```mermaid
flowchart LR
    mods["Slice mod list"] --> sub["Generator<br/>SLICE= filter"] --> roster["Roster subset"] --> alts["M2 alts<br/>for the slice"]
    alts --> build["Recipes, models,<br/>GUIs in the mod"] --> play["Scripted slice<br/>playthrough"] --> panel["Persona panel"]
    panel --> card["Generated checklist<br/>card"] --> owner["Owner playtest<br/>on a slot"]
```

| | |
|---|---|
| Gates | sub-graph completable with base mods only; every alt proved; slice playthrough green; server budget per machine and multiblock (TPS and block-entity tick time, measured on the playtest slot with a 3-player base); recipe viewer labels every alt "Alternative, optional, needs X + Y" and a newcomer can tell from on-screen text that alts are never required; mod tags shown as chips on graph nodes and on the Website `/mods` page |
| Persona panel | the five personas of [personas and playthroughs](../specs/017-progression-model/personas-and-playthroughs.md) (Newcomer, Modded veteran, Team player, Min-maxer, Builder) plus a proposed magic-and-farming player. Input: screenshots and on-screen text only, judged by an evaluator that did not build the slice. Pass: every persona names the next action and where it happens at each milestone. The C2 playthroughs become a CI report before the owner test |
| Slice mods | exact `mod-tags.json` tags. Two distinct mods whose first tag is `magic` and `farming`, so one dual-tag mod (botania, mysticalagriculture) cannot fill both. Default proposal: Create + AE2 + Ars Nouveau + Farmer's Delight |
| Human decides | slice mods, the playtest verdict |

## M5 Kits authoring

**Purpose.** Path and supporter kits that are valid, not gated, and fit the inventory.

```mermaid
flowchart LR
    data["Kit JSON"] --> check["check-content<br/>CI only"] --> table["Review table"] --> owner["Owner"] --> seed["Seed"]
```

| | |
|---|---|
| Gates | ids exist in the dump item index; items not gated at the kit's stage (live graph export); path kits hold only their own mods' tools (P9); fits 36 slots; no OP gear (role perks are light conveniences, 2026-12-08); never validated at server start (2026-12-08) |
| Human decides | contents per path level and supporter rank |

## M6 Quests authoring

**Purpose.** Side quests that level paths, generated from the graph and evaluable by the mod.

```mermaid
flowchart LR
    graph["Graph + paths"] --> gen["Quest generator<br/>deterministic"] --> check["check-content:<br/>criteria shape,<br/>reachability"]
    check --> panel["Persona panel<br/>on quest text"] --> i18n["EN + FR"] --> owner["Owner names<br/>and rewards"] --> seed["Seed + mod consumer"]
```

| | |
|---|---|
| Gates | criteria in a shape the mod's matcher evaluates; target items craftable with milestones of the quest's stage (`recipe_graph.py`); every path reaches level 5 from quests; triggers emitted by the mod; `team_has` on gated quests |
| Human decides | names and rewards in one table |
| Notes | no FTB Quests (spec 023); reuse the trigger format of specs 023 and 024 |

## M7 Events and live loop

**Purpose.** Weekly directives, seasonal events, monuments, arenas.

```mermaid
flowchart LR
    def["Event as data:<br/>goal, scaling, rewards,<br/>dates"] --> lint["Event lint"] --> dry["Staging dry run"] --> news["News draft<br/>EN + FR"] --> owner["Owner schedules"]
```

| | |
|---|---|
| Gates | event goals never complete milestones; scaling to active players; rewards through the reward ledger; no paid advantage; arena zones through V8 |
| Human decides | calendar and rewards |
| Related | Weekly Orbital Directive (docs#116), Founders Monument (docs#111); innovation idea 3 (simulated rival) for small player counts |

## M8 Shop and cosmetic catalogue

**Purpose.** From a kept wardrobe item to a priced, previewed, synced catalogue entry.

```mermaid
flowchart LR
    keep["V3 owner keep"] --> entry["Catalogue entry from<br/>meta + earn"] --> render["V5 preview render"] --> check["Loot and price lint"]
    check --> owner["Owner price table"] --> sync["Website + mod sync"]
```

| | |
|---|---|
| Gates | earnable free (ADR 0018); price in cosmetic currency only; supporter and event flags; odds sum to 1; no paid keys; EN and FR |
| Human decides | prices and exclusives |

## M9 Mod intake

**Purpose.** A new mod enters the progression, not only the pack.

```mermaid
flowchart LR
    change["R2 modpack change"] --> dump["Fresh dump"] --> diff["Generator diff<br/>for that mod"] --> tags["Tags + keystones<br/>+ excluded register"]
    tags --> roster["Roster impact:<br/>components consumed<br/>or fed"] --> owner["Owner ok"]
```

| | |
|---|---|
| Gates | completability unchanged elsewhere; mod tagged; never unlock a whole mod (2026-11-08); at least one link to Arffornia components or a reason why not |
| Human decides | the mod and its place |

## M10 Feature ideation and innovation

**Purpose.** Turn the one-off opportunity landscape into a loop.

```mermaid
flowchart LR
    in["Feedback (M11),<br/>board, patch notes,<br/>research"] --> gen["Idea generation"] --> score["ICE + carry cost,<br/>wow x feasibility"] --> proto["Docs-only<br/>prototype"]
    proto --> eval["Persona panel"] --> issues["Idea issues"] --> owner["Owner filter"]
```

| | |
|---|---|
| Cadence | per milestone or monthly, at session start when due, never on a timer |
| Gates | no duplicate of existing idea issues; runtime-AI ideas need the gateway, quota and privacy decisions first; no free chat for minors |
| Human decides | which prototypes become board items |
| First candidates | Discovery Bench and black-box accident reports, docs-only prototypes, no game slot |

## M11 Player feedback loop

**Purpose.** Read telemetry and player reports on a schedule.

```mermaid
flowchart LR
    tel["Tutorial funnel,<br/>stage times, crashes"] --> pulse["player-pulse<br/>automation"]
    fb["Bug reports,<br/>Discord thread"] --> pulse
    pulse --> report["Short report +<br/>proposed issues"] --> owner["Owner triage"]
    report --> m2["M2 targets check"]
```

| | |
|---|---|
| Gates | stage times compared to M2 targets; drop-offs above a threshold open an issue draft |
| Human decides | triage |
| Notes | starts with the closed beta; needs players |

## M12 Sound and particles

**Purpose.** `meta.fx` is a contract for the mod, but no pipeline makes sounds.

| | |
|---|---|
| Proposed | per machine, sound cues from the process sheet steps (hammer strike, press, kiln roar); sourced from licensed packs or synthesised; loudness and length lint; no magic-sounding effects for mechanical machines |
| Human decides | the sound palette once |

## Smaller gaps

- Re-render media on model change (V5).
- Lore and naming style guide with a lint (C7).
- Server performance budget: promoted to a gate of [M4](#m4-vertical-slice-integration).
- Named French review queue.

## M13 Mod categories shown to players

**Purpose.** Players see which kind of mod (tech, magic, farming...) each milestone and alt recipe belongs to, so they
can follow their play style and spot routes that use more mods.

**Exists today (Website `main`).** The `/mods` page has tag chips and a search filter (`resources/js/mods.ts`), and
the graph viewer has a tag filter bar and groups rows by a graph's main tag (`packages/progression-graph/src/tags.ts`),
both built from `mod-tags.json`. **Missing:** chips on graph nodes, categories on alt recipes in game, EN and FR
category names, and a tag on every pack mod. Spec 029 (display categories) and the machine catalogue cover these.

```mermaid
flowchart LR
    tags["mod-tags.json"] --> snap["Graph snapshot"] --> viewer["Graph viewer:<br/>chips on nodes"]
    snap --> site["Website /mods:<br/>chips and filter"]
    tags --> lang["EN + FR tag names"] --> tip["In-game tooltip<br/>on alt recipes"]
```

| | |
|---|---|
| Inputs | `mod-tags.json` (the 15 tags, exactly; no synonyms such as "agriculture" or "energy") |
| Outputs | tag chips on graph nodes, on the Website `/mods` page and in recipe-viewer tooltips of alts |
| Gates | every pack mod has a tag; each tag has an EN and FR name (C7); a generated page lists mods per tag; the viewer and the site read the same file, never a hand copy |
| Human decides | tag display names and colours, once |
