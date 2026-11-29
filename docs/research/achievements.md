# Research · What makes achievements fun, not grindy

| | |
|---|---|
| **Date** | 29 Nov 2026 |
| **Feeds** | [024 Achievements and badges](../specs/024-achievements-and-badges.md) |
| **Related** | [023](../specs/023-tutorials.md) (tutorials, typed triggers) · [020](../specs/020-crates-and-keys.md) (crate keys) · [Game onboarding](onboarding.md) |
| **Status** | Research, done |

## Question

How do Steam, Xbox, Hypixel, FTB Quests and Minecraft advancements build achievement systems, and
which rules keep achievements fun instead of a checklist of chores? The answer shapes the
Arffornia achievements and the badge wall on the website.

Method: web search and page fetches on 29 Nov 2026. Every link below was fetched or seen in
search results. Claims that could not be checked are listed under **Gaps**.

## Findings in one paragraph

Good achievements mark things players already enjoy doing, or point them at fun they would miss.
Grind is only fine where it matches normal play. Players take the shortest path to any
achievement, so an achievement that can be farmed will be farmed. Secrets are welcome only for
surprises and spoilers; for everything else players look up the answer anyway, so a clear
description or a hint is better. Measured rarity (the share of players who have it) is what makes
a badge worth showing off. Tiers and series give a gentle ladder. Retired achievements stay with
the players who earned them. Material rewards for achievements that are fun in themselves risk
turning fun into a chore, so they belong on milestones, not on jokes.

## 1. Platforms

| Example | Mechanic | Lesson for Arffornia | Source |
|---|---|---|---|
| Steam | Each achievement has a name and a localized description. Developers can mark it as a **spoiler**: name and description stay hidden until it is unlocked or the player chooses to reveal it. Valve recommends colourful unlocked icons and grayscale locked ones. A stat can be bound to show a progress bar, and the game can show a progress pop-up at significant points, for example 10 of 20 wins. The community page shows the percentage of players who have each achievement | Greyscale locked badges, progress bars on counter achievements, a progress toast at the halfway point only, a reveal-on-click for hidden ones, and the measured percentage on every badge | [Steamworks: achievements](https://partner.steamgames.com/doc/features/achievements), [Steamworks: achievement guide](https://partner.steamgames.com/doc/features/achievements/ach_guide?language=english) |
| Xbox, ID@Xbox community | The community consulted for HyperDot wanted achievements that unlock gradually, including progression and playstyle ones. Secrets only for "spoiler-related or unmissable content"; otherwise players "will go online and look up the answer anyway". Split on giving most points to easy achievements, because it "would cheapen hard, late-game achievements". Giving nothing for an extra-hard achievement is "just mean" | Hidden or secret only for surprises; a visible ladder from easy to hard; hard achievements get the best frame | [Xbox Wire, HyperDot](https://news.xbox.com/en-us/2020/01/31/how-community-influenced-hyperdot-achievement-design/) |
| ID@Xbox, Chris Charla | Brutal achievements (finish without a hit, be first on the leaderboard) are fun for a very small part of the players | Keep the hardest tier rare and few; never make a leaderboard rank the only way to a badge, except event winners | [Game Developer](https://gamedeveloper.com/design/id-xbox-chief-shares-tips-on-what-makes-a-good-achievement) |
| PlayStation trophy rarity | Trophies are labelled common, rare, very rare, ultra rare by the share of owners. Community sites map the labels to bands, about 50 %+, 15 to 30 %, 5 to 15 % and under 5 %. Sony does not publish the cutoffs | Measured rarity bands, with our own published cutoffs | [PS4 manual: viewing trophies](https://rd.playstation.com/document/ps4/game/trophy.html), [PlatPrices: rarity explained](https://platprices.com/blog/42-trophy-rarity-explained) |

## 2. Minecraft and servers

| Example | Mechanic | Lesson for Arffornia | Source |
|---|---|---|---|
| Minecraft advancements | Data-driven, per world. Three frames: plain ("Advancement Made!"), goal ("Goal Reached!") and challenge ("Challenge Complete!", pink header). Some are **hidden**: shown only after unlocking. A toast slides in at the top right; a chat line only with the `show_advancement_messages` game rule. Many grant experience | Frames by tier players already know. The toast as the in-game moment. Data files, not code. Vanilla and mod advancements can be reused as triggers rather than reimplemented | [Minecraft Wiki: Advancement](https://minecraft.wiki/w/Advancement) |
| Hypixel SkyBlock | **Tiered** achievements repeat one activity through tiers I to V (fishing level, slayer XP). **Challenge** achievements are one-time actions. Secret challenges hide the task until done. Achievement points unlock cosmetics in the lobbies. Seasonal achievements (Easter, Summer, Halloween) are available only for a limited time | Series with tiers for things players do anyway; one-time challenges for moments; seasonal badges with a date | [Hypixel SkyBlock Wiki: Achievement](https://hypixelskyblock.minecraft.wiki/w/Achievement) |
| Hypixel network | Retired achievements become **legacy**: their points leave the total and become legacy points, but the record stays | A retired badge stays on the wall, marked retired; it never disappears | [Hypixel wiki mirror: Achievements](https://breezewiki.discard.no/hypixel/wiki/Achievements) |
| FTB Quests | Quest visibility: always visible, hidden until dependencies are met, or secret (visible only once completed). Rewards can go to a player or the whole team | Three visibility levels; a team rule decided per achievement | [9Minecraft FTB Quests summary](https://www.9minecraft.net/ftb-quests-mod/wiki/) |

## 3. Design advice

| Principle | Evidence | Source |
|---|---|---|
| Players take the most efficient path, not the most fun one | "Show the player the end point, and that player will take the quickest and easiest route." | [Game Developer, Achievement design 101](https://gamedeveloper.com/design/achievement-design-101) |
| Grind only where it is normal play | "Grindy achievements are fine only if they overlap with something that the player would naturally do anyway." | same |
| No achievements for trivial actions | Watching cutscenes or dying repeatedly dilutes the system | same |
| Avoid luck and missable achievements | Difficulty should come from skill, not luck or logistics. "Let the player go back and earn missed achievements, if possible." | same |
| Multiplayer achievements can hurt other players | Beware of requirements that depend on other players' behaviour | same |
| A framework: an achievement belongs to two games | Hamari and Eranti split an achievement into its visible information, its trigger and its rewards, inside and outside the game | [DiGRA 2011, Hamari and Eranti](https://dl.digra.org/index.php/dl/article/view/545) |
| Rewards can crowd out fun | Lab studies since Deci (1971) show tangible rewards can lower interest in tasks people already enjoy, less so when the reward reflects competence. Evidence in games is thin | [Psychology of Games](https://www.psychologyofgames.com/2016/10/the-overjustification-effect-and-game-achievements/), [Wikipedia: overjustification effect](https://en.wikipedia.org/wiki/Overjustification_effect) |

## Lessons for Arffornia

1. Reward what players already do: milestones, machines, teams, streaks. Never count a loopable
   action (place and break the same block).
2. Most achievements are visible with a clear description. Hidden ones show a hint. Secret ones
   are rare jokes and surprises.
3. Show measured rarity, but only once enough players exist for the percentage to mean something.
4. Tiers are a ladder in a series; the wall shows the highest tier reached.
5. Keys and other material rewards go on milestone achievements, never on jokes or secrets.
6. Nothing is missable for good, except dated event badges, which say so up front.
7. Retired badges stay with their owners.
8. A badge is something to show: the website wall, a showcase of three, the podium.

## Gaps

- No official Microsoft or Sony document with numeric rarity cutoffs was found; the bands above
  come from community sites.
- The full text of Hamari and Eranti was not read; only the abstract and the slides.
- The FTB Quests visibility options come from a third-party summary, not the official docs.
- No controlled study of achievements and intrinsic motivation in games was found.
