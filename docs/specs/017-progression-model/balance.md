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
| 8. No chain of recipes gives back more than it takes | None | Recipes, all goals done |

| File | Holds |
|---|---|
| [`balance.json`](balance.json) | Thresholds, figures no recipe gives with their source, exceptions with their reason |
| [`balance-baseline.json`](balance-baseline.json) | The failures known on 29 Dec 2026, each with its size |

The check stops on a new failure, a worse one, a baseline entry that no longer fails, and an exception nothing needs.
After a fix, `make slice-proof BALANCE_ARGS=--update-baseline` drops and lowers entries. It never adds one: a new failure
is fixed, or declared as an exception with a reason.

## Loops

Rule 8 asks a linear program one question: is there a mix of recipes that ends with more of an item and less of none?
Each recipe is a column with what it takes and what it gives. A chance output counts for its expected value, a tag for the
item that suits the mix best, and a chemical used every tick for the whole operation. If the answer is no, no loop of any
length gains, across all mods and machines, within the [limits](#limits) below.

It asks twice, because "less of none" needs a list of what may be spent:

| Pass | Free to spend | Paid back | Finds |
|---|---|---|---|
| 1 | What grows back or comes from the world: wood, crops, mob drops, rock, water | Ores, metals, gems, dusts and all that needs them | Metal made by burning wood or stone |
| 2 | Rock, water and lava | Everything else | Wood, crops or dyes that multiply |

- **A farm is not a loop.** A recipe that takes only free goods is left out: gravel washed into iron took no iron. Growing a
  crop or a Mystical Agriculture seed is not in the recipe dump, so it never counts.
- **No false alarm** from a catalyst given back, a tool listed in `effort.kept`, or nuggets, ingots and blocks turned into each other.
- Each loop is cut down to the fewest recipes that still gain, then named after its **leak**: the recipe whose product the
  fewest other recipes touch. The leak is taken out and the question asked again until nothing gains. The same leak in every
  kind of wood is one finding.
- Rule 4 uses a leak only for an item nothing else makes, so a loop never lowers a price, even one that an exception covers.

| Known loop, 29 Dec 2026 | Gives back | State |
|---|---|---|
| Blackstone infused with 100 gold, crushed by Create into 18 nuggets | 1.6 gold for 1 | Removed by Arffornia_Provisioning#100. The dump of 22 Dec still has it, hence the exception |
| 1 plank cut by Create into a trapdoor, sawn back by Mekanism | 3 planks | Removed from the small pack by Arffornia_Provisioning#102. The dump of 22 Dec still has it, so it stays in the baseline |
| The same with a door | 2 planks | Same |
| The same with a fence gate | 2 planks and 4 sticks | Same |
| The same with a pressure plate | 1 plank and 0.5 sawdust | Same |

## Limits

- The minutes of rule 4 compare goals with each other. No player has confirmed them, so do not announce them.
- Rule 4 counts every machine of the stage as already standing. A team that builds one for the goal takes longer.
- Rule 1 reads the yield alone, not the speed: Create crushes a stack at once, Mekanism one item at a time. It also reads ore
  blocks, which take a silk touch.
- Rules 2 and 3 only see the needs listed in `balance.json`. Crops are not in it: no locked machine competes with them.
- Rule 5 has no comfort list yet. A reward that is its own purpose goes in the exceptions once the owner agrees.
- Rule 8 sees only what the dump holds. An item a craft gives back (an empty bucket) and a tool that only wears out read as
  spent, which can hide a loop but not invent one. A chemical upgrade in a Mekanism machine lowers its use per tick and is not counted.
- Pass 1 takes a loop for a farm when the item in its middle is free by itself. Pass 2 still sees it for a mob drop or a thing
  made of wood, if the loop burns nothing but rock, water and lava. A loop through a thing made of stone alone or a kept tool is
  never seen.
- Rule 4 counts a chemical used every tick for one tick.
