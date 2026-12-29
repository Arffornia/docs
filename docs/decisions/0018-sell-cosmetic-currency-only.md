---
status: accepted
date: 2026-12-08
supersedes: ~
---

# 0018 · Sell the cosmetic currency, never gameplay or chance

!!! note "Confirmed by the owner on 2026-12-29"
    The currency is earned by playing and can also be bought, and it buys cosmetics only. The site must say that the
    money is reinvested in Arffornia. Two things changed: players read **coins** instead of Arffs until a name is chosen,
    and nothing is sold before the game shows it. Payments stay switched off. The owner sees comfort in ranks rather than
    in the shop. This ADR still refuses to sell ranks, so the
    [proposal](../research/supporter-ranks-proposal.md) needs a superseding ADR if the owner accepts it.

## Context
Spec [008](../specs/008-economy-and-rewards.md) D7 ruled out real money, and its non-goals said a
change would need an ADR and the review of spec [012](../specs/012-legal-compliance.md). On
2026-12-08 Brian decided that cosmetics stay earnable by play, that the shop sells the same points
players farm, that supporters get a few exclusives, and that a working shop is fine in the beta.
The [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines) allow selling
cosmetics (not capes) and a virtual currency with no real-world value.

## Decision
Arffornia sells its one currency, the Arff, and a one-time supporter pack. Arffs buy cosmetics only.
Details are in spec [027](../specs/027-player-paths-kits-cosmetic-economy.md).

- Every cosmetic family and every pet ability can be earned by playing.
- Nothing random is sold: crate keys come from play only, never from Arffs or money.
- No items, kits, ranks or gameplay perks are sold. The supporter kit is decoration.
- Arffs cannot be cashed out, transferred or converted.
- Prices and content are public before sign-in; payers get a purchase history.

## Consequences
- Spec 008's convenience sinks and spec 020's shop keys go away.
- The website needs payments, terms of sale, refunds and a purchase history (spec 027). Payments go
  through Stripe Checkout on the website, not a Minecraft webstore (Brian, 2026-12-08).
- Stripe acts as merchant of record through Managed Payments (spec 027 D2, Brian, 2026-12-08).
  Stripe's review of the account must pass before the first sale, and an accountant confirms whether
  Brian still needs a legal status for the income.

## Alternatives considered
- Earn-only (008 D7): no money to run the server, and supporters cannot help. Brian chose to sell.
- Sell ranks or kits: gameplay advantage, against Brian's "never OP" and the guidelines' spirit.
- Sell crate keys: paid chance, close to gambling; refused.
