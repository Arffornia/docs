# Balance between the mods

`scripts/balance.py` compares the mods of the small pack with each other. It runs at the end of `make slice-proof`, on the
same recipe dump and the same [pinned order](generator.md#a-pinned-order) as the completability check.

| Rule | Threshold | Computed from |
|---|---|---|
| 1. For one product at one stage, the best mod stays close to the second | 1.5 times, 2 for a declared strength | Recipes, machines in reach at that stage |
| 2. A machine earned later is not worse on every point than one open before | None | Declared figures, craft cost |
| 3. A free machine far better than a locked one is locked too | 1.5 times | Declared figures, locks |
| 4. The goals of a stage ask a similar effort | Half to double the median | Recipes, assumed gathering rates |
| 5. A reward is needed by a delivery or a module within two stages | All | Recipes |
| 6. Each mod serves a goal of another mod | One goal | Recipes |
| 7. Few mods are mandatory | 4 | Recipes |

| File | Holds |
|---|---|
| [`balance.json`](balance.json) | Thresholds, figures no recipe gives with their source, exceptions with their reason |
| [`balance-baseline.json`](balance-baseline.json) | The failures known on 29 Dec 2026, each with its size |

The check stops on a new failure, a worse one, a baseline entry that no longer fails, and an exception nothing needs.
After a fix, `make slice-proof BALANCE_ARGS=--update-baseline` drops and lowers entries. It never adds one: a new failure
is fixed, or declared as an exception with a reason.

## Limits

- The minutes of rule 4 compare goals with each other. No player has confirmed them, so do not announce them.
- Rule 4 counts every machine of the stage as already standing. A team that builds one for the goal takes longer.
- Rule 1 reads the yield alone, not the speed: Create crushes a stack at once, Mekanism one item at a time. It also reads ore
  blocks, which take a silk touch.
- Rules 2 and 3 only see the needs listed in `balance.json`. Crops are not in it: no locked machine competes with them.
- Rule 5 has no comfort list yet. A reward that is its own purpose goes in the exceptions once the owner agrees.
