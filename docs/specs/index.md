# Specs

Design specs prepare features before implementation. A spec says what to build, how, how to
test it, and which choices the maintainer must make first. Once its **Decisions needed**
are answered, its tasks become `agent-ready` issues.

| # | Spec | Milestone | Status | Blocks on |
|---|---|---|---|---|
| [001](001-recipes-datapack.md) | Machine recipes as a datapack, with stage gating | M3 | Implemented | D3a, D3b, D7 keep their default |
| [002](002-machine-framework.md) | Machine framework and multiblocks | M3 | Implemented | D2–D9, art direction research ([#17](https://github.com/Arffornia/Arffornia_Mods/issues/17)) |
| [003](003-machine-tier-plan.md) | Machine tier plan (Satisfactory-inspired) | M3 | Proposal, tiers and mod placement superseded by 017 | machines and parts still a reference |
| [007](007-loading-and-title-screen.md) | Loading screen and title screen (animated factory, previews) | M3 | Implemented | — |
| [008](008-economy-and-rewards.md) | Economy, shop and rewards | M3 | Draft: needs decisions | D1–D7 (starting money default 500) |
| [009](009-ranks-roles-permissions.md) | Ranks, roles, cosmetics and permissions | M3 | Draft: needs decisions | D1–D6 |
| [010](010-vote-sites.md) | Vote sites | M3 | Draft: needs decisions | D1–D5 |
| [011](011-mod-intake.md) | Mod intake for the 18 candidates | M3 | Superseded by 017 and initiative [#28](https://github.com/Arffornia/docs/issues/28) | — |
| [012](012-legal-compliance.md) | Legal and compliance | M1/M3 | Audit done, disclaimers shipped | D1–D6 |
| [013](013-arffornia-id.md) | Arffornia ID: identity, passkeys and the login experience | Platform | Draft: needs decisions | D1–D7 |
| [014](014-modpack-lockfile-and-compatibility.md) | Modpack lockfile and mod-compatibility pipeline | Platform | Partly implemented | D1–D5 |
| [015](015-launcher-play-speed.md) | Launcher speed, from Play to the game window | Platform | Partly implemented | D1–D4 |
| [016](016-testable-build/spec.md) | Testable build: beta launcher, staging, `playtest up <pr>` | Platform | Partly implemented | D1–D15 |
| [017](017-progression-model/spec.md) | Progression model: stages, milestones per mod graph, Noyau modules | M3 | Accepted | — |
| [018](018-ui-framework.md) | UI framework and one visual identity for game, website and launcher | M3 | Accepted | — |
| [019](019-progression-editor-and-stats.md) | Progression editor, player view and statistics | M3 | Implemented | — |
| [020](020-crates-and-keys.md) | Crates and keys: streak calendar, shop crates at spawn | M3 | Implemented | — |
| [021](021-unified-guide.md) | Unified guide: one source for the in-game book and the website wiki | M3 | Implemented | — |
| [022](022-spectacular-multiblocks.md) | Spectacular multiblocks: Particle Accelerator, Alloy Furnace and variable-size test machines | M3 | Partly implemented | recipes for the kiln, the injector and its detectors |
| [023](023-tutorials.md) | Tutorials: optional welcome tour, field guide, generic tutorial engine | M3 | Implemented | — (follow-up: [025](025-space-elevator-and-builder.md)) |
| [024](024-achievements-and-badges.md) | Achievements and badges: data-driven catalogue, in-game toast, website badge wall | M3 | Implemented | — |
| [025](025-space-elevator-and-builder.md) | Space Elevator and Builder redesign: cheap pad, capsule and Noyau port, growing mast, the Fabricator | M3 | Implemented as a rocket | — |
| [026](026-noyau-stage-1.md) | Noyau modules and Arffornia assembly chains, stage 1: Seed Core module, ramp, machine routes | M3 | Implemented | — |
| [027](027-player-paths-kits-cosmetic-economy.md) | Player paths, kits and cosmetic economy: per-player paths, level kits, stage keys, Arffs shop | M3 | Partly implemented | cosmetics and pets in game |
| [028](028-first-arffornia-materials.md) | First Arffornia materials and the Assembler: wood tar to crystal detector, Water Wheel and stage 1 keystone recipes replaced | M3 | Implemented | — |
| [029](029-cross-mod-alternatives.md) | Cross-mod alternative recipes and multi-mod Arffornia machines: base routes, gain bands, proof, lints and display | M3 | Partly implemented | recipe fields and display |
| [030](030-daily-orders-and-live-events.md) | Daily orders and live events: saved daily orders, team contracts, event catalogue and event pipeline | M3, Later | Accepted | — |
| [032](032-performance-budgets.md) | Performance budgets and architecture: rules from large mods, budgets per machine and model, benchmark pipeline, chunk rule | M3, M4 | Accepted | — |
| [033](033-server-life.md) | Server life: live launch, weekly contract, paths in game, return recap, two events | M3 | Proposed | Q1–Q5 |
| [034](034-voltage-tiers.md) | Voltage tiers and transformers: Low, Medium, High ports; too high breaks the cable or connector, never the machine | M3 | Accepted direction, after the private beta | — |
| [035](035-gas-port.md) | Gas port on Mekanism's chemical interface | M3 | Ports implemented, recipes to do | — |
| [036](036-modular-launch-site.md) | Modular launch site: a pad that never gets wider, and quay, return, fuel and power modules the player places. Flights with boosters burn hydrogen; without enough of it the rocket waits | M3 | Proposed | Q3 |
| [037](037-light-energy.md) | Light energy: beams, mirrors, colours, solar boiler on a tower the player builds, lithography, detector in layers | Later | Proposed | Looks of the mirror's foot, the boiler and the detector |
| [038](038-bell-and-great-wheel.md) | Bell Vat and Great Wheel Press: glue, tannin and salt, soft iron ring and Gramme dynamo, structures, numbers and tests | M3 | Accepted | — |
| [039](039-particle-accelerator.md) | Particle Accelerator: atoms inside silicon for transistors and chips, one detector that grows, a target station, modules, art brief | Later | Proposed | Q1, Q2, Q3 |
| [040](040-casting-line.md) | Casting line: molten steel poured into moulds on a Create belt, cooled in water, oil or air, three blocks and three first recipes | M3 | Proposed | Q1, Q2, Q3 |

[004](004-in-game-e2e-testing.md) and [005](005-3d-model-pipeline.md) are research pages.

Order: 001 and 002 can start in parallel once decided. 003 feeds content (machines, parts,
gates) into both and can be refined while they are built. 007 is client-only and independent;
its machine art follows 003 and the model pipeline of spec 005.

## Status values

| Status | Meaning |
|---|---|
| Draft: needs decisions | Design is complete; the maintainer must answer the decisions. |
| Proposal | A content plan with options; expected to change with playtests. |
| Proposed | A full design for the owner's review; its open questions each carry a recommendation. |
| Accepted | Decisions answered; tasks are open as issues. |
| Accepted with open points / Accepted direction | The direction is decided; a few listed decisions keep their default until Brian answers. |
| Partly implemented | Some of it is on `main`; the page's status says what is missing. |
| Implemented | On `main`; the spec is kept as a record. It may not be in a release yet. |

## Writing a spec

Sections: Summary, Goals / non-goals, Player experience, Design, Testing, Migration,
Decisions needed (each with a recommendation), Work breakdown (issue-sized tasks with
acceptance criteria and effort). Keep it short, link code and sources, no long quotes.
A decision that changes the architecture also gets an [ADR](../decisions/index.md).

**No paid solutions.** Specs choose only free options: free tiers, open source, self-hosted.
The only exceptions are a DNS name, or a few euros over a long period (Brian, 31 Oct 2026).
