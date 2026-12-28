---
type: tutorial
status: draft
audience: [admin]
owner: docs-agent
reviewed: 2026-12-29
---

# Admin path

For Brian and future staff. Steps whose page does not exist yet say "planned".

| # | Step | Where |
|---|---|---|
| 1 | Where the truth lives: the plan, owner decisions, work in flight | [Project 4 "Arffornia Planning"](https://github.com/orgs/Arffornia/projects/4), [decision log](../decisions/log.md), [chantiers](../chantiers.md), [roadmap](../roadmap.md) |
| 2 | The progression as a designer sees it | [Game design](../game-design/index.md); stage map and shared-machines coverage planned |
| 3 | Change the progression safely: editor draft, validate, publish, completability proof | [Spec 019](../specs/019-progression-editor-and-stats.md), [completability](../specs/017-progression-model/completability.md) |
| 4 | Give a reward, open a crate, manage ranks | [Spec 008](../specs/008-economy-and-rewards.md), [spec 020](../specs/020-crates-and-keys.md), [spec 009](../specs/009-ranks-roles-permissions.md) |
| 5 | Environments. Today: production off, private beta on staging. The beta holds the test slot until it ends | [Beta runbook](https://github.com/TheGostsniperfr/infra/blob/main/docs/runbooks/arffornia-staging-beta.md), [ADR-0016](../decisions/0016-playtest-slots.md) |
| 6 | Release the mod, the website, the launcher, the modpack. The beta needs no mod tag: a merge to mod `main` is enough | [Content delivery](../architecture/content-delivery.md); release flow planned |
| 7 | When something breaks | [Runbooks](../runbooks/index.md) |

Done when: you moved one milestone in a staging draft, ran the completability check on it,
and wrote down which environment the change reaches first and how to roll it back.
