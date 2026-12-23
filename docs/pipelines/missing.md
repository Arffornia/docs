---
type: reference
status: draft
audience: [contributor, agent]
owner: docs-agent
reviewed: 2026-12-17
sources: [docs/specs/027-player-paths-kits-cosmetic-economy.md, docs/specs/030-daily-orders-and-live-events.md]
---

# Missing pipelines

Proposed designs, in priority order ([priorities](index.md#missing-pipelines-by-priority)). They serve Brian's
vision of 2026-12-16: a logical, tested and fun progression; few shared Arffornia machines that gate big
milestones; alternative recipes that reward using several mods and never force them; a playable Create + AE2 +
magic + farming slice. Every design follows one runtime rule: **AI at authoring time, plain checked data at run
time** ([innovation report](../research/pipelines-2026-12/innovation.md)).

Decided so far (Brian, 2026-12-16): the slice mods; alternatives visible to every player from the start; an
Arffornia machine never requires another mod's energy in its base recipe; spec 030 D1 to D6.

## M1 Machine and component roster

**Priority 1, slice.** Decide which shared machines exist and what each makes, for which mod categories, before
any art.

```mermaid
flowchart LR
    cats["mod-tags.json<br/>categories"] --> comp["Component catalogue<br/>(data)"] --> roster["Machine roster<br/>(data)"]
    roster --> lint["Roster lint"] --> sheet["Process sheet<br/>per machine"] --> owner["Brian: one roster<br/>sitting"]
    owner --> v1["V1 concepts"]
    owner --> m2["M2 alternatives"]
    owner --> c4["C4 code"]
```

| | |
|---|---|
| Maturity | Spec only, data in PR: [docs#184](https://github.com/Arffornia/docs/pull/184) adds `docs/specs/031-machine-catalogue/machines.json` (9 machines, 22 components) with items and recipes; [docs#216](https://github.com/Arffornia/docs/pull/216) adds `017-progression-model/machines.json`, read by its checker |
| Where it would live | the two `machines.json` files above, merged into one; a roster lint in docs `scripts/` (proposed) |
| Gates | machine kinds capped (Q1); each machine serves 3 or more `mod-tags.json` categories; no machine per mod; each item's product class is one its machine may make (Q5); every gating machine runs on the neutral drive |
| Product classes (Q5 proposal) | `hard-metal-part` (hammer, forge), `sheet-press`, `precision-electronic` (laser, etching), `chemical-fluid`, `organic-agri`, `arcane-catalyst` (no glow), `structural` |
| Who decides | The roster and each machine's function: **Brian**, on one page, once. Not image by image |
| Missing | one roster file instead of two; a product-class field and its lint (spec 029 already has `machine_single_category`, docs#216 `machine_process_mismatch`); Brian's one sitting |
| Top improvement | Function fits product as data: a hammer for hard metal parts, etching for microelectronics, checked by a lint instead of a judge |

## M2 Alternative recipes and balance

**Priority 1, slice.** Generate, price and prove alternative recipes; turn persona hours into a CI report.

```mermaid
flowchart LR
    roster["M1 roster"] --> propose["LLM proposes<br/>alternatives offline"] --> proofs["Proofs: never forced,<br/>gain band, no loop,<br/>multi-mod, function fit"]
    proofs -- "reject with reason,<br/>3 retries" --> propose
    proofs --> sim["Persona simulation"] --> report["Hours per stage,<br/>alt uptake"] --> owner["Brian: gain band"]
```

| | |
|---|---|
| Maturity | Spec 029 ([docs#185](https://github.com/Arffornia/docs/pull/185)) and its checker ([docs#216](https://github.com/Arffornia/docs/pull/216)) |
| Where it lives | docs `scripts/alternatives.py` (in docs#216), plumbing in `scripts/recipe_graph.py` |
| Gates | spec 029 lints: gain = base raw cost / alternative raw cost, inside the band of Q4 (proposed 1.15 to 1.5 for one extra currency, 1.5 to 2.0 for two or more, cap 2.0); never the only route (also proved by `make slice-proof` in docs#216); no positive-yield loop. Proposed, not in spec 029: no dominant route |
| Who decides | Gain band and target hours: **Brian** (Q4, spec 029 D2 and others open) |
| Missing | generation and the persona simulation |
| Top improvement | Generate then repair: the LLM proposes, the solver rejects with a reason, 3 bounded retries ([proofs](improvement-plan.md#alternative-recipe-proofs)) |

## M3 Arffornia items

**Priority 1, slice.** One flow for a new Arffornia item from catalogue row to game.

```mermaid
flowchart LR
    row["Component<br/>catalogue row"] --> icon["V4 icon"] --> lang["EN + FR names"] --> recipe["Datagen recipe<br/>from the roster"]
    recipe --> gt["GameTest"] --> dump["Dump and C1 check"]
```

| | |
|---|---|
| Maturity | Missing. Mods#243 added slice items and routes by hand |
| Gates | id in the catalogue; icon lint; lang parity; made by an allowed machine class; no dead end (consumed or a reward) |
| Where it would live | Mods datagen (`make data`); Assets `tools/pix/items/icon.mjs`; docs C1 check |
| Who decides | Names, in a batch: **Brian** |
| Missing | one catalogue row as the single source; today recipe, icon and names are added by hand per PR |
| Top improvement | Refuse an item that nothing consumes and no reward gives |

## M4 Vertical slice integration

**Priority 1, slice.** Take the slice from graph to a playable test for Brian.

```mermaid
flowchart LR
    mods["Slice mods"] --> cut["Pinned order of<br/>the demo"] --> proof["make slice-proof<br/>with and without alts"]
    proof --> build["Recipes, models,<br/>screens in the mod"] --> play["Scripted slice<br/>playthrough"] --> panel["Persona panel<br/>on screenshots"]
    panel --> owner["Brian plays<br/>on a slot"]
```

| | |
|---|---|
| Maturity | Partly automated. Mods#243 (merged) moved seven stage 2-3 components to slice-only base routes; [docs#216](https://github.com/Arffornia/docs/pull/216) adds `make slice-proof` to `make check`; slice plan [docs#183](https://github.com/Arffornia/docs/pull/183) |
| Verified | 2026-12-22, docs#216: full pack 369/369 milestones, with and without alternatives; 2026-12-23, docs#212: pinned demo order 43/43, the demo pack ships no alternative yet |
| Gates | slice completable with slice mods only; every alternative optional; slice playthrough green (missing); server budget per machine (R9) |
| Where it lives | docs `scripts/slice.py`, `make slice-proof` (docs#216); Mods `make playthrough` (slice scenario to add); a playtest slot (R4) |
| Who decides | Slice mods: **Brian** (decided). Playtest verdict: **Brian** |
| Missing | scripted playthrough, persona panel, playtest card |
| Top improvement | Each persona must name, from screenshots and on-screen text only, the next action and where, at each milestone |

## M5 Kits authoring

**Priority 2.** Path and supporter kits that are valid, not gated and fit the inventory.

```mermaid
flowchart LR
    data["Kit JSON"] --> check["content:check"] --> table["Review table"] --> owner["Brian"] --> seed["Seed"]
```

| | |
|---|---|
| Maturity | Spec only (spec 027); the check is in draft [Website#279](https://github.com/Arffornia/Arffornia_Website/pull/279) |
| Gates | ids exist in the pack; items not gated at the kit's stage; path kits hold only their own mods' tools; 36 slots; no overpowered gear; never checked at server start |
| Where it would live | Website `resources/kits`; `content:check` (#279) |
| Who decides | Contents per path level and supporter rank: **Brian** |
| Missing | a review table for Brian; #279 merged |
| Top improvement | Kit candidates generated from content facts (`content:draft` in #279), then checked |

## M6 Quests authoring

**Priority 2.** Side quests that level paths, generated from the graph and evaluable by the mod.

```mermaid
flowchart LR
    paths["Graph + paths"] --> gen["content:draft<br/>deterministic"] --> check["content:check"]
    check --> panel["Persona panel<br/>on quest text"] --> owner["Brian: names<br/>and rewards"] --> seed["Seed + mod<br/>quest consumer"]
```

| | |
|---|---|
| Maturity | Spec only (spec 027); generator and check in draft [Website#279](https://github.com/Arffornia/Arffornia_Website/pull/279) |
| Gates | criteria in the mod's quest grammar; target items craftable at the quest's stage; `team_has` on gated quests. Pacing per spec 030 D2: level 5 stays at 3,000 path XP; quests plus daily orders reach it, plus one late Grower quest |
| Where it would live | Website `resources/paths`, `content:draft` and `content:check` (#279); quest evaluation in Mods |
| Who decides | Names and rewards, in one table: **Brian** |
| Missing | the mod does not evaluate every quest shape |
| Top improvement | Generated from the graph, never FTB Quests (spec 023), read by a persona panel before Brian |

## M7 Events and daily orders

**Priority 2.** Daily orders, weekly team contracts and live events, from idea to review.

```mermaid
flowchart LR
    idea["1 Idea, scored"] --> file["2 Event file"] --> gen["3 Content<br/>(AI drafts)"] --> check["4 content:check<br/>event rules"]
    check --> rehearse["5 Rehearsal<br/>playtest slot"] --> brian["6 Brian approves<br/>and dates"] --> sched["7 Announce"]
    sched --> live["8 Live ops,<br/>kill switch"] --> review["9 Metrics<br/>and review"] --> idea
```

| | |
|---|---|
| Maturity | Spec only: [spec 030](../specs/030-daily-orders-and-live-events.md) accepted, D1 to D6 decided 2026-12-16. Winter Lights 2026 badges shipped by hand (website v0.4.6) |
| Where it will live | Website `content:check` event rules, `events` table, `events:tick`; Mods event runtime and admin commands (spec 030 work items 8 to 16) |
| Gates | an order or event goal never names gated content; events are data checked in CI, never at boot; rehearsal on the playtest slot; contests by vote, cosmetic-only prizes, no crate keys from events |
| Who decides | Each event, its dates and rewards: **Brian**, on one status-page card. AI only prepares events, reviewed before release (spec 030 D6) |
| Missing | spec 030 items 8 to 16 unbuilt; no rehearsal checklist in Arffornia_Playtest |
| Top improvement | One kill switch that stops an event without the website and survives a restart (spec 030 item 14) |

## M8 Shop and cosmetic catalogue

**Priority 3, parked.** From a kept wardrobe item to a priced, previewed catalogue entry.

```mermaid
flowchart LR
    keep["V3 keep"] --> entry["Catalogue entry"] --> render["V5 preview"] --> check["Price and odds lint"] --> owner["Brian: prices"] --> sync["Website + mod sync"]
```

| | |
|---|---|
| Maturity | Missing |
| Gates | earnable without paying (ADR 0018); cosmetic currency only; odds sum to 1; EN and FR |
| Where it would live | proposed: one catalogue file in Website, synced to the mod |
| Who decides | Prices and exclusives: **Brian** |
| Missing | everything after the V3 keep: no price, preview or catalogue step |
| Top improvement | One catalogue file for the website and the mod, linted in CI |

## M9 Mod intake

**Priority 2, after the Bêta 1 items, when a mod is proposed.** A new mod enters the progression, not only the pack.

```mermaid
flowchart LR
    change["R2 modpack change"] --> dump["Fresh dump"] --> diff["Generator diff<br/>for that mod"] --> tags["Tags, keystones"] --> roster["Roster impact"] --> owner["Brian"]
```

| | |
|---|---|
| Maturity | Spec only ([spec 011](../specs/011-mod-intake.md), draft) |
| Gates | completability unchanged elsewhere; mod tagged; never unlock a whole mod at once (2026-11-08); a link to Arffornia components or a reason why not |
| Where it would live | agent-kit `modpack-change`, then docs `make progression-check` on a fresh dump |
| Who decides | The mod and its place: **Brian** |
| Missing | the per-mod generator diff and the roster impact step |
| Top improvement | `make slice-proof`-style proof per new mod: the pack still completes with and without it |

## M10 Feature ideation and innovation

**Priority 3, parked.** Turn the one-off idea burst into a loop.

```mermaid
flowchart LR
    in["Feedback, board,<br/>research"] --> gen["Ideas"] --> score["Wow x feasibility"] --> proto["Docs-only prototype"] --> owner["Brian filters"]
```

| | |
|---|---|
| Maturity | Missing; one-off research in R7 and [docs#175](https://github.com/Arffornia/docs/pull/175) |
| Gates | no duplicate of an idea issue; runtime-AI ideas need gateway, quota and privacy decisions first |
| Where it would live | proposed: an agent-kit automation that files docs `idea` issues |
| Who decides | Which prototypes become board items: **Brian** |
| Missing | a cadence and a scoring step |
| Top improvement | Run at each milestone, at session start when due, never on a timer |

## M11 Player feedback loop

**Priority 3, parked; needs players.** Read telemetry and player reports on a schedule.

```mermaid
flowchart LR
    tel["Tutorial funnel,<br/>stage times, crashes"] --> pulse["Summary"]
    fb["Bug reports,<br/>Discord"] --> pulse
    pulse --> owner["Brian triages"]
```

| | |
|---|---|
| Maturity | Missing |
| Gates | stage times compared to M2 targets; drop-offs above a threshold draft an issue |
| Where it would live | Website `TutorialFunnel` and the beta metrics counters; a summary automation (proposed) |
| Who decides | Triage: **Brian** |
| Missing | players first; then the summary and triage step |
| Top improvement | Starts with the closed beta; compares real stage times to the persona simulation |

## M12 Sound and particles

**Priority 3, parked.** No pipeline makes machine sounds.

```mermaid
flowchart LR
    steps["Process sheet steps"] --> cues["Sound cue per step"] --> source["Licensed or<br/>synthesised"] --> lint["Loudness and<br/>length lint"] --> owner["Brian: palette, once"]
```

| | |
|---|---|
| Maturity | Missing |
| Where it would live | proposed: Assets sound sources, Mods `sounds.json` |
| Gates | loudness and length lint (proposed) |
| Who decides | The sound palette, once: **Brian** |
| Missing | everything |
| Top improvement | One sound per gesture of the process sheet (strike, press, kiln), so sound and animation share one source |
