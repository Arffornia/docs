# Design rules for the progression graph

| | |
|---|---|
| **Status** | Proposal for Brian. Rules for the generator of [#28](https://github.com/Arffornia/docs/issues/28) and lints for `make progression-check`; nothing is implemented yet |
| **Date** | 28 Nov 2026 |
| **Initiative** | [#27](https://github.com/Arffornia/docs/issues/27) game design, [#28](https://github.com/Arffornia/docs/issues/28) graph tooling |
| **Input** | [spec 017](spec.md), [completability](completability.md), [personas and playthroughs](personas-and-playthroughs.md), [fix batch](fix-batch-2026-11.md), [ADR 0017](../../decisions/0017-milestones-complete-in-the-space-elevator.md), pack mod list (Provisioning `config/launcher/modList.json`, 331 entries) |
| **Binding (Brian)** | Stages of milestones from per-mod graphs. Milestones complete only by delivery to the Space Elevator. Noyau modules cost Arffornia components made by assembly lines that consume several mods. About 2.3 times more per stage, up to millions, never absurd. Counts fixed regardless of team size. No points, no currency. Never break a mod's own mechanics. Mods that do not fit are listed, not forced |

## Summary

- The graph is fun when every milestone **gives a new capability** and **proves the previous one**, when each stage teaches **one to three new mechanics**, and when the time per stage **rises with planned dips**. Flat menus, tier ladders, hand grind and single-mod deliveries are what the personas study found, and what players of other games complain about most.
- This page turns the research into **47 rules** in eight groups, each with a lint code, a metric and a threshold the progression check can compute. Errors block publish like the existing codes; warnings show as editor badges (spec 019).
- The lints need four new inputs from the generator: a milestone **shape**, the **mechanics it teaches**, a **reason** with what it **gives**, and a **throughput register** per item. They are optional schema fields, added in a follow-up PR.
- Each pack mod gets a **fit class** (full, partial, excluded) from a six-question method. Partial mods keep their own mechanics (altars, rituals, bosses) and are asked in small counts only. A first register covering about 50 mods is below.

## Evidence key

Every finding carries a tag. Rules built only on `[O]` are the ones to test first in playtests.

| Tag | Meaning |
|---|---|
| `[E]` | Empirical: peer-reviewed study, survey with a stated method, or measured game data |
| `[D]` | Designer statement or postmortem (developer blog, talk, design book) |
| `[P]` | Player feedback: reviews, forums, Steam threads. Anecdotal, not a sample |
| `[O]` | Our inference or opinion |

## What the research says

### Pacing and difficulty

| # | Finding | Tag | Drives |
|---|---|---|---|
| F1 | Flow needs a challenge matched to skill, rising as skill rises; too hard gives anxiety, too easy gives boredom (Csikszentmihalyi). Chen's *Flow* let players choose their difficulty instead of the game tuning it silently | `[E]` theory with studies, `[D]` for Chen | C4, P3 |
| F2 | The interest curve: strong opening hook, rising tension with dips, a climax near the end, and it is fractal (the same shape inside a level and across the game). A flat stretch late loses the audience | `[D]` Schell | C1 to C6 |
| F3 | "If it's always turned up to eleven, eleven becomes the new five": intensity only registers by contrast with rest | `[D]` Stout | C2 |
| F4 | Four successful puzzle games introduce each skill alone in a simple puzzle, then let the player practise it and combine it with earlier skills; difficulty rises until the next skill appears (a sawtooth) | `[E]` Linehan et al. 2014, video analysis | V3, C4 |
| F5 | Factorio's science pack 3 "suddenly adds the most amount of complexity" (oil, refinery, chemical plant at once) and cost 4.5 times the first two packs combined; the 0.17 rework smoothed the price and spread the new systems | `[D]` FFF #275 | C4, C3 |
| F6 | Factorio players did not notice the intended choice between production and high-tech packs; names and dependencies were reworked so choices are visible | `[D]` FFF #275 | P4 |
| F7 | Satisfactory milestone costs do not rise monotonically in item count: tier 1 about 400 items, tier 5 about 2,050, tier 7 about 1,200 (but of complex parts), tier 9 about 15,500. Complexity per item rises instead | `[E]` game data, wiki | D1, C2 |
| F8 | Satisfactory Space Elevator: phase 1 asks 50 parts, phase 2 2,100, phase 3 3,100, phase 4 1,350, phase 5 2,456. Raw part counts dip while each part's chain deepens | `[E]` game data, wiki | D1, D2 |
| F9 | shapez 2: every regular milestone unlocks exactly one new building or mechanic; counts grow from 1,200 to 150,000 shapes, and the last milestone starts below several earlier ones | `[E]` game data, wiki | V3, C2 |

### Motivation and player types

| # | Finding | Tag | Drives |
|---|---|---|---|
| F10 | Self-Determination Theory: games pull players to the extent they satisfy competence, autonomy and relatedness (PENS) | `[E]` Ryan, Rigby, Przybylski 2006, four studies | P1, P3, T1 |
| F11 | Quantic Foundry, factor analysis on 30,000+ (later 466,000+) gamers: 12 motivations in 6 pairs (Destruction/Excitement, Competition/Community, Challenge/Strategy, Completion/Power, Fantasy/Story, Design/Discovery). Completion is the most age-stable | `[E]` survey, vendor data | T2 |
| F12 | Bartle: achievers, explorers, socialisers, killers, on two axes (acting/interacting, world/players); players drift between types by mood | `[D]` Bartle 1996, built from MUD discussions | T2 |
| F13 | Goal gradient: people speed up as a reward nears, and perceived progress alone accelerates effort | `[E]` Kivetz, Urminsky, Zheng 2006, field data and experiments | C5, R3 |
| F14 | Skill atoms and burnout: players drop a skill when its cost is too high, its benefit too low, or a better option exists | `[D]` Cook 2007 | A3, A4 |

### Rewards and ethics

| # | Finding | Tag | Drives |
|---|---|---|---|
| F15 | Variable-ratio schedules produce the highest response rates; Hopson brought reinforcement schedules to game design and later warned that the tool describes behaviour, it does not justify exploiting it | `[E]` operant research, `[D]` Hopson | R1 |
| F16 | Temporal dark patterns: grinding and playing by appointment prolong play against the player's expectations | `[D]` Zagal, Björk, Lewis 2013 | R2, H1 |
| F17 | Idle games move players from playing to planning; waiting is the mechanic, which is why it feels hollow when there is nothing to plan | `[E]` Alharthi et al. 2018, 66 games | H4 |

### Automation games and modpacks

| # | Finding | Tag | Drives |
|---|---|---|---|
| F18 | Satisfactory: players lose motivation in phase 4 ("never finished the phase 4 requirements"), one says a rebuilt modular factory made it trivial. The wall is scale without a new idea | `[P]` Steam thread | C3, H4 |
| F19 | Factorio Space Age: each planet has its own theme, resource and mechanic. Gleba's spoilage is the most divisive; players accept it on raw fruit, reject it carried into intermediates | `[D]` Wube, `[P]` forums | V3, M4 |
| F20 | GregTech New Horizons: "artificially high difficulty that adds nothing", "the grind to reach Thaumcraft and other fun mods is absurd"; defenders praise the feeling of accomplishment after each quality-of-life milestone. Derived packs advertise less grind | `[P]` reviews | D3, H1, A2 |
| F21 | SevTech Ages: praised staged ages; the Betweenlands gate is "dark and tedious ... just to collect a couple of gems", lacks the pack's usual guidance, and "wander until you find this biome" loses players | `[P]` reviews, GitHub issue | H3 |
| F22 | ATM Star: "very grindy", recipes "altered to feed the Star rather than for balance"; ATM10 2.0 made the shard "hardest yet, but 100 % automatable" | `[P]` reviews, `[D]` changelog | H2, D3 |
| F23 | Enigmatica 2 Expert: 650+ quests, praised for "fair progression" and chapters that explain each step; the endgame "gets pretty involved" | `[P]` reviews | A1, C5 |
| F24 | Dyson Sphere Program: the last matrix consumes all earlier matrices plus antimatter, so the late game reuses the whole factory; guides advise finishing other research first to avoid the grind | `[P]` guides | D1, H4 |

### What we take from it

| Theme | Conclusion | Tag |
|---|---|---|
| Purpose | A milestone is fun when it changes what the player can do next and uses what they just learned (F4, F9, F14) | `[D]` `[E]` |
| Variety | New mechanics in small doses, one to three per stage, then practice and combination (F4, F5, F9) | `[E]` `[D]` |
| Curve | Rising time per stage with planned reliefs; the climax at the end; the same shape inside each stage (F2, F3, F7, F8) | `[D]` `[E]` |
| Scale | Counts grow, but each step adds a new chain, not only more of the same (F7, F8, F18) | `[E]` `[P]` |
| Chores | Players hate hand grind, random searches, ladders of identical tiers, recipes bent to feed a goal (F18 to F22) | `[P]` |
| Autonomy | Visible choices, room to skip a mod, parallel work for teams (F6, F10) | `[E]` `[D]` |
| Ethics | No random gates, no appointments, nothing lost while away, honest progress bars (F13, F15, F16) | `[E]` `[D]` |

## Inputs the lints need

The current check ignores counts and time (completability rules). The design lints need these
fields, set by the generator and editable in the editor. All are optional in the schema; a
milestone without them gets `design_data_missing` (info) and is skipped by the lints that need them.

| Field | On | Type | Meaning |
|---|---|---|---|
| `shape` | milestone | enum, below | What kind of play the milestone asks for |
| `teaches` | milestone | list of mechanic ids, e.g. `create:rotational_power`, `mekanism:ore_x3` | Mechanics the player must use for the first time to deliver it |
| `reason` | milestone | i18n text, one sentence | Why it exists, shown on the card: "Your first automated ore line: doubles every ingot" |
| `gives` | milestone | list of enum, below | Capability the unlocks add |
| `effort` | milestone | integer, existing field | **Minutes** for the reference player (below) to deliver it, setup included |
| `intensity` | stage | `peak`, `normal`, `relief` | The planned role of the stage in the curve |
| throughput register | pack | `progression-throughput.json` next to the dump | Items per minute of one machine for each producible item, from recipe durations when the dump has them (`processingTime`, `time`, `duration`), else a default per machine class, with manual overrides |
| mod fit register | pack | table, [below](#mod-fit-register) | Class of every mod |

### Shapes

| `shape` | Play | Motivation family (F11, F12) |
|---|---|---|
| `tutorial` | First use of a mod with guidance, tiny counts | onboarding |
| `new_machine` | Build and run a machine or multiblock not used before | mastery |
| `new_chain` | Set up a production chain of 3 or more steps | mastery |
| `tier_up` | Better version of a known thing (Elite factory, 4k cell) | power |
| `scale_up` | More of an output the player already makes | completion |
| `logistics` | Move, store, route items, fluids or energy | mastery |
| `power` | A new energy source | mastery |
| `ritual` | A mod's own crafting mechanic: altar, ritual, infusion, forge | fantasy |
| `exploration` | Dimension, structure, biome resource | discovery |
| `combat` | Boss or dangerous mob | action |
| `build` | A large structure where layout matters (multiblock, colony building) | design |
| `capstone` | The closing milestone of a graph in a stage, combining what it taught | completion |

### `gives`

`new_item`, `throughput` (an existing output gets faster), `new_resource`, `automation` (a hand
task becomes a machine task), `power`, `storage`, `mobility`, `combat_power`, `quality_of_life`,
`opens_area` (unlocks a new part of the mod or a dimension).

### Reference player and derived values

| Name | Definition |
|---|---|
| Reference player | The median player of the personas study: competent solo, knows vanilla well, knows no specific mod. The 87 h reference of the study |
| `E(m)` | `effort` of milestone `m`, in minutes |
| Expected path of stage `n` | The `ceil(threshold × count)` milestones of the stage with the lowest `E`, closed under their same-stage prerequisites, plus the module |
| `T(n)` | Hours to open stage `n+1` for the reference player: sum of `E` on the expected path plus module time, divided by 60 |
| `r(n)` | `T(n) / T(n-1)` |
| `M(n)` | New mechanics on the expected path of stage `n`: mechanic ids in `teaches` not taught at any earlier stage |
| `L(n)` | Module load: mod-output items consumed at the Arffornia assembly step for the stage's module, one level deep (personas calibration rule) |
| Raw inputs of a line | For a delivery line `(item, count)`: `count ×` the number of mod-output or world items in one unit, expanded down to the stage's machine outputs |
| `N_ref(n)` | Machines the reference player runs in parallel per line: `min(2^(n-1), 128)` |
| `prod(line, n)` | Minutes to produce a line at stage `n`: `count / (rate(item, n) × N_ref(n))`, with `rate` from the throughput register for the best machine open at `n` |
| `hand(line)` | Minutes of manual work for a line that has no automated route: `raw inputs / 60` (one manual action per second) |

## Rules

Severity follows the existing check: `error` blocks publish unless `accept_rule_errors`, `warning`
is a badge, `info` is shown only in the report. Thresholds are first values, to tune after the
stage 3 playtest.

### A. Every milestone has a reason

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| A1 | Each milestone states its reason and what it gives | `reason_missing` | `reason` empty or `gives` empty | error for `source: tool`, warning for `manual` | F23, Brian's ask |
| A2 | Each milestone gives a new capability, not only a checkbox | `no_new_capability` | `gives` is only `quality_of_life` and `teaches` is empty, and the milestone is not a `capstone` | warning | F20 |
| A3 | Each unlock is used: it is an end-use item (tool, armour, block to build with) or feeds a later delivery or module | `unlock_unused` | unlock not tagged end-use and not in the recipe ancestry of any delivery or module line of stages `n` to `n+2` | warning | F14 |
| A4 | Each milestone proves the capability it builds on: at least one delivery line is made with a machine or item unlocked by one of its prerequisites or an earlier milestone of its own graph | `no_proof` | no delivery line whose production route uses such a machine or item | warning (info for partial mods) | F4, fix batch Q2 |
| A5 | A taught mechanic is used again within two stages | `mechanic_dropped` | mechanic id in `teaches` at stage `n` absent from the production routes of every delivery and module line of stages `n+1` and `n+2` | warning | F4, F14 |
| A6 | No filler: a milestone under 5 minutes with nothing new is merged into its neighbour | `filler` | `E < 5` and `M = 0` and `shape` not `tutorial` | info | personas finding 4 |

### V. Variety

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| V1 | No run of the same shape in a graph | `shape_run` | in a graph ordered by `(stage, depth)`, more than **2** consecutive milestones with the same `shape` | warning | F18, personas finding 8 |
| V2 | No shape dominates a stage | `shape_dominant` | one `shape` is more than **40 %** of a stage's milestones | warning | F18 |
| V3 | Each stage introduces new mechanics, a few at a time | `no_new_mechanic`, `mechanic_spike` | `M(n) = 0` gives `no_new_mechanic` (error); `M(n) > 3` gives `mechanic_spike` (warning) | error, warning | F4, F5, F9 |
| V4 | Tier ladders are collapsed | `tier_ladder` | 3 or more milestones of a graph whose unlocks differ only by a tier token (`basic`, `advanced`, `elite`, `ultimate`, `1k`, `4k`, `16k`... from a token list) | warning | personas finding 8 |
| V5 | Each stage's module adds a new component family (fix batch Q1) | `module_no_new_family` | no component in the module of stage `n` first used at stage `n` | error | F7, F8 |
| V6 | Each stage from 2 offers at least three motivation families | `motivation_mix` | distinct families of the stage's shapes, excluding onboarding, fewer than **3**; `combat` above **15 %** of a stage also warns | warning | F11, F12 |
| V7 | Tech and magic both present from stage 2, if the magic branch is accepted | `branch_missing` | a stage from 2 with no milestone of a `magic` graph, or none of a `tech` graph | warning | personas finding 9 |

### C. Curve: a rising line with dips

The target for 11 stages, reference player, about 86 hours in total (personas reference 87 h):

| Stage | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `T(n)` target, h | 1.5 | 4 | 7 | 5 | 8 | 10 | 7 | 10 | 12 | 8 | 14 |
| `intensity` | normal (tutorial) | normal | peak | relief | normal | peak | relief | normal | peak | relief | peak (finale) |

A relief stage is not empty: it is the stage where a new tool makes old work fast (Satisfactory's
trucks and blueprints, Mekanism's ore x3), so its new mechanics are about throughput, `gives`
contains `throughput` or `automation`, and its milestones are shorter. `[O]`

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| C1 | The curve follows its plan | `curve_off_plan` | `T(n)` outside **0.7 to 1.4 ×** the target of its stage | warning | F2 |
| C2 | After a peak, a relief within two stages; never four stages without one | `no_relief` | a stage with `r ≥ 1.2` or `intensity: peak` not followed by `r ≤ 0.85` within 2 stages; or 4 consecutive stages with `r > 0.85`. The last stage is exempt | warning | F2, F3, F8 |
| C3 | No wall: a stage at most 1.8 times the previous one | `stage_spike` | `r(n) > 1.8` for `n ≥ 3` | error | F5, F18 |
| C4 | Peaks are hard by new mechanics, reliefs easy by new capability | `peak_without_mechanic`, `relief_without_capability` | a `peak` stage with `M < 2`; a `relief` stage where fewer than half the milestones have `throughput` or `automation` in `gives` | warning | F4, F18 |
| C5 | Build to a finale | `no_finale` | the largest `T` is not in the last 3 stages, or the last stage is not `peak` | warning | F2, F13 |
| C6 | Stage 1 is a tutorial | `long_tutorial` | `T(1) > 2` h, more than **8** milestones, or more than **4** graphs at stage 1 | warning | personas finding 4 |

### S. Shape inside a stage (the fractal curve)

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| S1 | A hook at the opening | `no_hook` | fewer than **2** milestones available when the stage opens with `E ≤ 0.5 ×` the stage median, from at least 2 graphs | warning | F2 |
| S2 | A spine, not a flat menu | `flat_stage` | more than **50 %** of the stage available at opening, or fewer than **2** same-stage chains of length 2 or more | warning | personas finding 2 |
| S3 | Long and short mixed | `effort_flat`, `long_run` | coefficient of variation of `E` in the stage below **0.35**; more than **2** consecutive milestones with `E > 2 ×` median in one graph | info, warning | spec 017 player experience |
| S4 | Stage size in a sane band | `stage_size` | fewer than **6** or more than **30** milestones (stage 1: 4 to 8) | warning | personas finding 2 |
| S5 | Something to do while the factory runs | `idle_wait` | fewer than **3** milestones available that do not depend on the module's own production lines, at the moment the module's last component is unlocked | warning | F17, F18, personas newcomer |

### D. Scale and feasibility

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| D1 | Module load grows about 2.3 times per stage | `cost_ratio` | `L(n) / L(n-1)` outside **1.6 to 3.2** (warning), outside **1.2 to 4** (error); `L(1)` about 3,000 | warning, error | Brian, F7, F8 |
| D2 | Never absurd: real work is fine, aberrant values are not (Brian: a huge factory running two weeks AFK is aberrant). Team size and chunk loaders make AFK time vary, so the cap is loose | `module_too_slow` | `max over lines of prod(line, n)` above **72 h**; or module production above **60 %** of `T(n)` (the module would be all the stage) | error, warning | F18, F24, Brian |
| D3 | A milestone line is producible at the mod's realistic rate | `throughput_infeasible` | `prod(line, n) > max(60, 2 × E(m))` minutes | warning | F20, F22 |
| D4 | Low-rate sources only in small counts | `low_rate_bulk` | item whose register rate is below **1 per minute per machine**, or that only a `ritual`, `combat` or `exploration` route makes, asked above **16** per line (64 for the module, as a catalyst) | error | F21, M2 |
| D5 | Milestones ask about half the module load of their stage (personas calibration) | `milestone_load_ratio` | sum of raw inputs of the expected path's milestones outside **0.3 to 0.8 ×** `L(n)` | info | F8 |
| D6 | Counts never depend on team size | `team_scaled_count` | any count expressed per member | error | Brian |

### H. Hand work and automation

Target share of hand work in `T(n)`: `H(n) = sum of hand(line) on the expected path / (60 × T(n))`.

| Stage | 1 | 2 | 3 | 4 to 6 | 7 and later |
|---|---|---|---|---|---|
| Max `H(n)` | none (hand is the point) | 0.5 | 0.3 | 0.15 | 0.05 |

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| H1 | Hand work shrinks as a share of play | `hand_share` | `H(n)` above the table | warning | F16, F20 |
| H2 | No line is a hand grind | `hand_grind` | `hand(line) > 10` min (warning), `> 30` min (error) | warning, error | F20, F22 |
| H3 | Bulk needs an automated route | `no_automation_route` | a line with more than **1,000** raw inputs and no route made only of machines with item input and output open at stage `n` | error | F22 |
| H4 | The Elevator accepts logistics from stage 2, so delivery is never the chore | `manual_delivery_only` | a stage from 2 whose module has no automated Elevator input open (design check on the mod, not on the graph) | error | personas finding 10 |

### P. Autonomy and teams

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| P1 | A player can skip any one mod in a stage | `graph_share` | one graph holds more than `1 - threshold` of a stage's milestones (20 % at the default 0.8) | warning | F10, personas finding 6 |
| P2 | Slack to choose what to skip | `no_slack` | `count - ceil(threshold × count) < 2` from stage 2 | warning | F10 |
| P3 | Few mandatory mods per stage | `mandatory_mods` | more than **4** mods without which the expected path and the module are impossible; the report lists them | warning | F10, F20 |
| P4 | Work for four in parallel | `narrow_stage` | fewer than **4** available milestones from at least **3** graphs at the stage opening | warning | personas team |
| P5 | No delivery item dominates | `delivery_monotony` | one item in the deliveries of more than **25 %** of a stage's milestones, or more than **10 %** of all delivery lines of the tree | warning | personas finding 6 |
| P6 | Deliveries are short lists | `delivery_lines` | a milestone with 0 or more than **4** lines; a module with fewer than 3 or more than **6** | warning | F7 (Satisfactory asks 1 to 4) |

### R. Respect, rewards and ethics

| # | Rule | Lint code | Metric and threshold | Sev | Why |
|---|---|---|---|---|---|
| R1 | No random gate | `random_source` | a delivery item made only by loot, chance outputs or structures, asked above **4**, or whose expected tries exceed **20** | error | F15, F21 |
| R2 | Nothing expires, nothing is daily, nothing is lost while away | (rule, no lint) | the model has no time field; any proposal adding one needs an ADR | | F16 |
| R3 | Progress is honest: the stage bar counts real milestones; no pre-filled or bonus progress | (rule, no lint) | | | F13 used honestly |
| R4 | A mod's own crafting mechanic is never replaced | `replaces_mod_mechanic` | an unlock gives a machine recipe (or a staged equivalent) for an item whose original recipe type is in the mod's own-mechanic list (register column) | error | Brian, F19 |
| R5 | Exploration targets come with a way to find them | `no_locator` | an `exploration` milestone whose target structure or biome is not findable with a locator item open at its stage (Nature's Compass, Structure Compass, Explorer's Compass and mod maps in the pack) | warning | F21 |
| R6 | No vanilla bulk | `vanilla_bulk` | more than **256** of a vanilla natural item (dirt, cobblestone, seeds, logs) in one line | warning | personas newcomer, F20 |
| R7 | The same ask is not repeated | `repeat_ask` | the same item asked by 3 or more milestones of one graph | info | F18 |

### X. Cross-mod alternates and shared machines

From the 2026-12-16 research burst (ops `burst-2026-12-16/progression-sota.md`, section 7, where they
are numbered P1-P14; renumbered X here because P1-P6 above are the autonomy rules). The
[machine catalogue](../machine-catalogue.md) applies them. Proposed with that spec; the lints below
are not implemented yet.

| # | Rule |
|---|---|
| X1 | Every Arffornia component has exactly one base recipe that a single-mod player can make at its stage, using vanilla items, Arffornia items and the neutral inputs of the catalogue. Alternates are extra, never required |
| X2 | An alternate spends a different currency: another mod, raw resource, machine or energy form. "Same inputs, more output" is not an alternate |
| X3 | Bounded gain: an alternate gives 1.25x to 2x of the base output for the same machine time and the same count of the replaced ingredient. The product of gains along one route, from raw input to the keystone, is at most 2x. An alternate whose replaced input is renewable (a farm or crop drop) is at most 1.5x. Never a speed bonus |
| X4 | Breadth is paid in setup, not per-craft grind. Alternates run in machines only, never at the crafting table |
| X5 | Every alternate is visible from the start, dimmed until its machine and inputs are reachable. No random unlock |
| X6 | No dead alternate: each names the situation where it wins |
| X7 | Bonuses are scoped to a machine, never global to every item |
| X8 | Later tech may make earlier components cheaper (a relief beat, rule C2) |
| X9 | Each cross-mod ingredient is a real part of the product (structure, motion, energy, control, storage, binding, organic) |
| X10 | Few shared machines, each with one physical operation; what a machine makes spans many categories |
| X11 | Upgrades inherit: an upgraded machine still runs every older recipe |
| X12 | Exploration gates are one-off, with a locator, then copyable. A crafted master template is a variant: made once, then copied |
| X13 | Unlock by doing where possible: a small first delivery proves the player used the mechanic (ADR 0017 holds) |
| X14 | Categories and alternates show in the graph: category chips per row, a routes panel per component with a gain badge |

| Lint code | Rule | Check | Sev |
|---|---|---|---|
| `alt_only_route` | X1 | A component a milestone or module needs has no base recipe reachable with one mod plus Arffornia machines and neutral inputs at that stage; or a base recipe has `requires_drive` | error |
| `alt_same_currency` | X2 | An alternate uses the same mods, machine, energy form and raw resources as its base | warning |
| `alt_gain_band` | X3 | One step outside 1.0x-2.0x, a chain product above 2.0x, or a renewable-input alternate above 1.5x | error |
| `alt_handcraft` | X4 | An alternate is a crafting-table or player-only recipe (routes marked `legacy` are skipped) | error |
| `alt_dominated` | X6 | An alternate is worse than its base on every axis (raw input, energy, machine count, mods needed) | warning |
| `alt_circular` | X1 | An alternate's input is a keystone that itself consumes the component the alternate makes | error |
| `ingredient_role_missing` | X9 | A cross-mod gate ingredient has no role, or its mod's tags do not match the role | warning |

## How the check reports it

The design pass runs after completability in `scripts/progression_check.py` and adds findings to
the same document (`arffornia.progression-check/1`), so the editor badges need no change. Stage
metrics go in a new `design` block:

```json
{
 "design": {
  "reference": "median solo, effort in minutes",
  "stages": {
   "3": {"T_hours": 7.2, "r": 1.8, "M": 3, "L": 14100, "H": 0.21, "intensity": "peak",
         "shapes": {"new_chain": 4, "scale_up": 3}, "available_at_open": 9, "mandatory_mods": ["create", "mekanism", "ae2"]}
  }
 }
}
```

The generator runs the same pass on each draft and must reach 0 errors before proposing it; a
warning it keeps needs a one-line justification in the milestone's `reason` or the stage note.

## Mod fit

### Classes

| Class | Means | In the graph |
|---|---|---|
| **Full** | Own progression of 3 or more capability steps, outputs automatable in bulk | Own graph over 3 or more stages; outputs feed Arffornia components; capstone per late stage (personas finding 3) |
| **Partial: catalyst** | Strong mechanic, low rate: rituals, altars, bosses, exploration, colonies | Own short graph or milestones in a host graph; counts within D4; may feed a component as a catalyst (1 unit per 64 components); mechanics untouched (R4) |
| **Partial: alternative** | Same function as a full mod (Refined Storage next to AE2) | Shares milestones through variant deliveries (D4 of spec 017) instead of a second graph that doubles the work |
| **Partial: addon** | Extends a full mod (ExtendedAE, Mekanism Generators) | Milestones inside the parent's graph |
| **Partial: end-use** | Tools, armour, mobility (Iron Jetpacks, Mining Gadgets) | Unlocks of a milestone in a host graph, never a delivery requirement |
| **Excluded** | Library, client, worldgen, decoration, quality of life, admin | Listed with the reason; never gated; never asked |

### Method: six questions in order

| # | Question | If yes |
|---|---|---|
| 1 | Is it a library, client-side, performance, worldgen, structure, decoration or admin mod? | Excluded. Note decoration blocks as possible end-use rewards |
| 2 | Does it add items others could consume, made by recipes or machines? | Go on. If no: excluded, or end-use if it gives tools |
| 3 | Does it extend or duplicate a full mod? | Addon or alternative |
| 4 | What is the sustainable rate of its signature output at stage 3 with `N_ref`? At least 1 per second: bulk. Below 1 per minute or only by ritual, boss, loot: catalyst | Bulk goes on; catalyst stops here |
| 5 | How many distinct capability steps does it have, counting new functions, not tier numbers? 3 or more: full. 1 or 2: partial in a host graph | |
| 6 | Does it own a crafting mechanic (altar, ritual, infusion, multiblock, forge)? | Record the recipe types in the register: R4 forbids a replacement recipe for them (the Crafter is retired, 2026-12-09); gate with `wrap` or `lock` (spec 001) |

Also flag **exploit risk**: a mod that makes a gated item or a component input trivially (infinite
generators, duplication, cheap mob-loot simulation). It is not excluded; the check bans the leaking
recipes (completability `leak`) and the register notes the review.

### Register template

One row per mod of the pack. The generator reads it; Brian edits the **Class** and **Decision** columns.

| Mod | mod_id | Class | Branch | Signature mechanics (kept intact) | Own recipe types (R4) | Signature outputs | Rate class | Automatable | Stage span | Host graph | Exploit risk | Decision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | full / catalyst / alternative / addon / end-use / excluded | tech / magic / neutral | | | | bulk / batch / catalyst / none | yes / partly / no | e.g. 1 to 11 | | | Brian, date |

### Mod fit register

Since 29 Nov 2026 the Branch column is replaced by tags (tech, magic, farming, storage, logistics...;
a mod can have several), kept in [`mod-tags.json`](mod-tags.json). The magic tag puts a mod on the
magic branch from stage 2 ([generator](generator.md#decisions-brian-29-nov-2026)).

First pass on about 50 mods of the pack, grouped in 30 rows, from knowledge of the mods. **Provisional**: rates and recipe
types are to verify against the recipe dump and the throughput register before the generator
uses them. The full register (331 entries) is generated from the mod list with question 1
answered automatically for libraries and client mods.

| Mod | Class | Branch | Signature mechanics | Rate class | Note |
|---|---|---|---|---|---|
| Create | full | tech | Rotational power, stress, contraptions, mechanical crafting | bulk | Spine of the early stages; capstones late (trains, large contraptions) |
| Mekanism (+ Generators) | full, addon | tech | Ore x2 to x5, chemicals, fission and fusion | bulk | Generators inside the Mekanism graph; collapse tier ladders (V4) |
| Applied Energistics 2 (+ ExtendedAE, AdvancedAE, MEGA Cells, Applied Flux, Applied Mekanistics) | full, addon | tech | Meteorites, inscriber, autocrafting, quantum | bulk | Storage tiers to 3 milestones (personas finding 3) |
| Refined Storage | alternative | tech | Storage network | bulk | Variant deliveries of the AE2 storage milestones |
| Oritech | full | tech | Machine cores, multiblock addons, particle accelerator | bulk | |
| Immersive Engineering | full | tech | Multiblocks (coke oven, blast furnace, arc furnace) | bulk | Multiblock formation is a `build` shape; not a recipe for the check (known gap) |
| PneumaticCraft | full | tech | Pressure, heat, drones, PCBs | bulk | |
| Industrial Foregoing | full | tech | Plastic, mob and plant automation, laser drill | bulk | Exploit risk: mob duplication and laser drill ores |
| Ender IO | full | tech | Alloys, conduits, soul binding | bulk | |
| Integrated Dynamics (+ Tunnels, Terminals, Crafting) | full, addon | tech | Logic networks, menril | bulk | |
| XyCraft (World, Machines, Override) | full | tech | Kivi, xychorium, machines | bulk | To check in the dump |
| Powah | partial: addon to power | tech | Energizing orb | bulk | `power` milestones in a host graph or a short graph |
| Extreme Reactors | full | tech | Multiblock reactors and turbines | bulk | Cyanite source not a recipe (fix batch G17) |
| Railcraft Reborn | partial | tech | Rails, steam, coke | batch | Logistics shape for mid stages |
| Project Red (all) | partial | tech | Logic gates, fabrication | batch | Fabrication can feed a late component in small counts |
| Just Dire Things | full | tech | Ferricore, goo, celestigem | bulk | |
| Mystical Agriculture | full | magic | Seeds, infusion altar, awakening | bulk once farmed | Move to the magic branch; never the only delivery (personas finding 6) |
| Productive Trees | partial | magic | Tree breeding | bulk | Organic inputs for magic components |
| Ars Nouveau (+ Elemental, Not Enough Glyphs) | full | magic | Spell crafting, enchanting apparatus, imbuement, rituals | batch | Apparatus and imbuement recipe types are own mechanics (R4) |
| Occultism | catalyst | magic | Pentacle rituals, spirits, dimensional mining | catalyst | Ritual outputs in small counts; spirit jobs may automate a few steps |
| Theurgy | full | magic | Alchemy, distillation, mercury | batch | To check: automation route of its machines |
| EvilCraft | partial | magic | Blood infuser, environmental accumulator | batch | |
| Forbidden and Arcanus | catalyst | magic | Hephaestus Forge rituals | catalyst | Own mechanic (R4) |
| Iron's Spells 'n Spellbooks | catalyst | magic | Spells, scroll forge, combat | catalyst | `combat` and `ritual` milestones |
| MineColonies | catalyst | neutral | Colony, citizens, buildings | catalyst | `build` milestones; colony outputs in small counts; never break its own build progression |
| Twilight Forest, L_Ender's Cataclysm, Gateways to Eternity | catalyst | neutral | Bosses, progression dimensions | catalyst | `combat` and `exploration`, 1 to 4 trophies or drops per line (R1) |
| Stellaris | partial | tech | Rockets, planets | catalyst | Late `exploration`, a natural finale theme |
| Hostile Neural Networks | partial | tech | Simulated mob drops | bulk | Exploit risk: makes boss and mob drops bulk; gate it after the `combat` milestones it replaces |
| Iron Jetpacks, Mining Gadgets, Building Gadgets | end-use | tech | Tools, mobility | none | Unlocks only |
| Chipped, Rechiseled, Handcrafted, FramedBlocks, LittleTiles, Domum Ornamentum | excluded | | Decoration | none | Builder rewards, never gated |

Excluded without discussion: libraries (Architectury, Balm, GeckoLib, Titanium...), client and
performance (Sodium, Iris, ModernFix, FerriteCore...), recipe viewers and tooltips (JEI, Jade),
worldgen and structures (Terralith, Tectonic, YUNG's, Repurposed Structures...), admin (FTB
Essentials, WorldEdit, spark), storage quality of life (Sophisticated Backpacks and Storage,
Functional Storage, Pocket Storage) and travel (Waystones). They stay listed in the full register.

## Decisions (Brian, 2026-11-28)

1. Curve with dips accepted as the C1 target (about 86 h in total).
2. Accepted: no graph above `1 - threshold` of a stage (P1), so one mod per stage can always be skipped.
3. Accepted: hand work free at stage 1, then at most 50 %, 30 %, 15 % and 5 % of play (H1).
4. D2 changed: the AFK cap is 72 h at the reference factory, not 10 h. AFK time depends on team size, chunk loaders and factory size; the rule only rejects aberrant values, such as a huge factory running two weeks.
5. Accepted: rituals, bosses and colonies only as small-count catalysts (D4).

## Sources

Pacing and difficulty

- Csikszentmihalyi, M. (1990). *Flow: The Psychology of Optimal Experience*. Harper & Row.
- Chen, J. (2007). Flow in games (and everything else). *Communications of the ACM* 50(4); summary in [Flow and Difficulty Adjustment in Video Games](https://sebsamson.github.io/pdf/Flow%20and%20Difficulty%20Adjustment%20in%20Video%20Games.pdf)
- Schell, J. *The Art of Game Design*, lens of the interest curve: [lens summary](https://gamefroot-developer.gitbooks.io/jesse-schell-the-art-of-game-design-lenses-1-to-1/content/061.html), [Experiences judged by interest curves](https://www.taylorfrancis.com/chapters/mono/10.1201/b22101-16/experiences-judged-interest-curves-jesse-schell)
- Stout, M. [Trinity part 6: intensity ramps](https://www.gamedeveloper.com/design/trinity-part-6-intensity-ramps), [part 7](https://www.gamedeveloper.com/design/trinity-part-7-ramps-part-2)
- Linehan, C., Bellord, G., Kirman, B., Morford, Z., Roche, B. (2014). [Learning curves: analysing pace and challenge in four successful puzzle games](https://cora.ucc.ie/handle/10468/3461). CHI PLAY '14

Motivation

- Ryan, R., Rigby, C. S., Przybylski, A. (2006). [The motivational pull of video games: a self-determination theory approach](https://link.springer.com/content/pdf/10.1007%2Fs11031-006-9051-8.pdf). *Motivation and Emotion* 30; [PENS](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/)
- Quantic Foundry. [Gamer Motivation Model](https://quanticfoundry.com/), [How we developed the profile v2](https://quanticfoundry.com/2015/07/20/how-we-developed-the-gamer-motivation-profile-v2/)
- Bartle, R. (1996). [Hearts, Clubs, Diamonds, Spades: Players Who Suit MUDs](https://mud.co.uk/richard/hcds.htm)
- Kivetz, R., Urminsky, O., Zheng, Y. (2006). [The goal-gradient hypothesis resurrected](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf). *Journal of Marketing Research* 43
- Cook, D. (2007). [The chemistry of game design](https://www.gamedeveloper.com/pc/feature-the-chemistry-of-game-design-)

Rewards and ethics

- Hopson, J. (2001). Behavioral game design, Gamasutra; [10 years of behavioral game design](https://gamedeveloper.com/design/10-years-of-behavioral-game-design-with-bungie-s-research-boss)
- Zagal, J., Björk, S., Lewis, C. (2013). [Dark patterns in the design of games](https://gup.ub.gu.se/file/101018). FDG 2013; critique: [Against "dark game design patterns"](https://eprints.whiterose.ac.uk/156460/1/DiGRA_2020_paper_189.pdf), DiGRA 2020
- Alharthi, S. et al. (2018). [Playing to wait: a taxonomy of idle games](https://par.nsf.gov/servlets/purl/10061230). CHI 2018

Automation games

- Satisfactory wiki: [Project Assembly (Space Elevator phases)](https://satisfactory.wiki.gg/wiki/Project_Assembly), [Milestones](https://satisfactory.wiki.gg/wiki/Milestones); player feedback: [Steam thread on phase 4](https://steamcommunity.com/app/526870/discussions/0/3817410454888252838)
- Factorio: [FFF #275, 0.17 science changes](https://factorio.com/blog/post/fff-275), [FFF #245](https://www.factorio.com/blog/post/fff-245), [FFF #373, Space Age](https://cf-www.factorio.com/blog/post/fff-373), [Gleba feedback thread](https://forums.factorio.com/viewtopic.php?p=636805)
- shapez 2 wiki: [Milestones](https://shapez2.wiki.gg/wiki/Milestones), [Operator level](https://shapez2.wiki.gg/wiki/Operator_Level)
- Dyson Sphere Program: [Steam discussion on matrix tiers](https://steamcommunity.com/app/1366540/discussions/0/4033601393688967618)

Modpacks

- GregTech New Horizons: [moddex reviews](https://moddex.gg/modpack/gt-new-horizons/reviews/612), [journal entry on the grind](https://git.iczelia.net/journal/5-january-2024/), [FTB forum on tedium](https://forum.feed-the-beast.com/goto/post?id=355959)
- SevTech Ages: [GitHub issue 4800 on Betweenlands](https://www.github.com/DarkPacks/SevTech-Ages/issues/4800), [MMC review](https://mmcreviews.com/all/modpacks/sevtech-ages/), [moddex review](https://moddex.gg/modpack/sevtech-ages/reviews/1068)
- All the Mods: [ATM10 reviews](https://moddex.gg/modpack/all-the-mods-10/reviews/760), [ATM9 reviews](https://moddex.gg/modpack/all-the-mods-9/reviews/838), [ATM10 changelog](https://www.curseforge.com/minecraft/modpacks/all-the-mods-10/files/6313628)
- Enigmatica 2 Expert: [moddex reviews](https://moddex.gg/modpack/enigmatica2expert/reviews/964)
- Create: Above and Beyond: [CurseForge](https://www.curseforge.com/minecraft/modpacks/create-above-and-beyond). No published design notes were found; the pack is cited by later packs as their model
