import json
import unittest

try:
    import scipy  # noqa: F401
except ImportError:
    raise unittest.SkipTest("scipy not installed")

import balance
from test_recipe_graph import graph, milestone, staged

CRAFT, ENRICH, CRUSH = "minecraft:crafting", "mekanism:enriching", "create:crushing"
MACHINES = {ENRICH: "mekanism:chamber", CRUSH: "create:wheel"}
DATA = {
    "thresholds": {"same_product": 1.5, "declared_strength": 2, "free_beats_locked": 1.5, "effort_low": 0.5, "effort_high": 2,
                   "reward_used_within_stages": 2, "mandatory_mods": 1},
    "mods": {"create": {"namespaces": ["create"]}, "mekanism": {"namespaces": ["mekanism"]}},
    "strengths": {}, "ores": {"mod:gem": ["c:ores/gem"]}, "needs": [], "exceptions": [],
    "loops": {"mined": ["mod:gold", "mod:dust", "mod:diamond"], "endless": ["mod:rock"]},
    "effort": {"cave_per_hour": {"mod:ore": 60}, "surface_seconds": {}, "world_default_seconds": 12, "craft_seconds": 0,
               "craft_overhead_seconds": 0, "wander": 1, "flight_minutes": 0, "machine_seconds": {}, "default_machine_seconds": 0,
               "machines_owned": {}, "random_results": {}, "kept": [], "by_hand": [CRAFT], "first_input_only": [],
               "assembly_stations": []},
}


def tree(recipes, *goals, counts=None, data=None):
    """`counts`: recipe id -> how many it makes."""
    g = graph(recipes, machines=MACHINES, tags={"c:ores/gem": ["mod:gem_ore"]})
    for row in g["recipes"]:
        row[2][0][1] = (counts or {}).get(row[3], 1)
    stages = [{"number": n, "threshold": 1, "module": []} for n in sorted({m["stage"] for m in goals} or {1})]
    return balance.Tree(g, {"milestones": list(goals), "stages": stages}, {**DATA, **(data or {})})


def need(*options):
    return {"needs": [{"id": "power", "unit": "J", "options": [
        {"items": [item], "value": value, "source": "test", "points": points} for item, value, points in options]}]}


class SameProductTest(unittest.TestCase):
    RECIPES = [(ENRICH, ["mod:gem_ore"], ["mod:gem"], "enrich"), (CRUSH, ["mod:gem_ore"], ["mod:gem"], "crush")]

    def test_a_mod_that_gives_three_times_more_from_an_ore_fails(self):
        found = balance.rule_one(tree(self.RECIPES, counts={"enrich": 6, "crush": 2}))

        self.assertEqual([("1 c:ores/gem, mekanism over create", 3.0)], [(f.key, f.measure) for f in found])

    def test_a_declared_strength_may_give_twice_as_much(self):
        strong = {"strengths": {"mekanism": {"needs": ["ore yield"]}}}

        self.assertEqual([], balance.rule_one(tree(self.RECIPES, counts={"enrich": 4, "crush": 2}, data=strong)))
        self.assertEqual(1, len(balance.rule_one(tree(self.RECIPES, counts={"enrich": 4, "crush": 2}))))

    def test_the_yield_goes_through_every_step_of_a_mod(self):
        steps = [(ENRICH, ["mod:gem_ore"], ["mod:dust"], "dust"), (ENRICH, ["mod:dust"], ["mod:gem"], "gem"), self.RECIPES[1]]

        found = balance.rule_one(tree(steps, counts={"dust": 2, "gem": 2}))

        self.assertEqual([4.0], [f.measure for f in found])

    def test_a_machine_still_locked_is_not_compared(self):
        locked = [*self.RECIPES, (CRAFT, ["mod:ore"], ["mekanism:chamber"], "chamber")]
        goals = [milestone("mod/first", 1, deliver=["mod:ore"]), staged("mod/late", 2, "mekanism:chamber", ["chamber"], ["mod:ore"])]

        found = balance.rule_one(tree(locked, *goals, counts={"enrich": 6}))

        self.assertIn("at stage 2", found[0].text)

    def test_a_loop_that_makes_items_out_of_nothing_is_an_error(self):
        loop = [(CRAFT, ["mod:ore"], ["mod:gem_ore"], "ore"), (ENRICH, ["mod:gem_ore"], ["mod:gem"], "a"), (ENRICH, ["mod:dust"], ["mod:gem_ore"], "b"), (ENRICH, ["mod:gem_ore"], ["mod:dust"], "c")]

        with self.assertRaises(SystemExit):
            balance.rule_one(tree(loop, counts={"b": 2}))


    def test_the_yield_counts_the_chance_and_what_a_recipe_takes(self):
        graph_with_chance = graph(self.RECIPES, machines=MACHINES, tags={"c:ores/gem": ["mod:gem_ore"]})
        enrich, crush = graph_with_chance["recipes"]
        enrich[1][0][1], enrich[2][0][1], crush[2][0][1:] = 3, 4, [1, 0, 0.5]

        t = balance.Tree(graph_with_chance, {"milestones": [], "stages": [{"number": 1, "threshold": 1, "module": []}]}, DATA)

        self.assertEqual({"create": 0.5, "mekanism": 4 / 3}, balance.ore_yields(t, 1)[("c:ores/gem", "mod:gem_ore", "mod:gem")])

    def test_a_recipe_with_a_second_item_is_no_yield_of_the_ore(self):
        two = [(ENRICH, ["mod:gem_ore", "mod:ore"], ["mod:gem"], "enrich"), self.RECIPES[1]]

        self.assertEqual([], balance.rule_one(tree(two, counts={"enrich": 6})))


class MachineTest(unittest.TestCase):
    RECIPES = [(CRAFT, ["mod:ore"], ["mod:mill"], "mill"), (CRAFT, ["mod:ore"], ["mod:heater"], "heater")]
    GOAL = staged("mod/heat", 1, "mod:heater", ["heater"], ["mod:ore"])

    def test_a_free_machine_far_better_than_a_reward_fails(self):
        t = tree(self.RECIPES, self.GOAL, data=need(("mod:mill", 30, {}), ("mod:heater", 20, {})))

        self.assertEqual([("3 mod:mill (power)", 1.5)], [(f.key, f.measure) for f in balance.rule_three(t)])

    def test_the_same_machine_behind_a_goal_passes(self):
        late = staged("mod/mill", 1, "mod:mill", ["mill"], ["mod:ore"])
        t = tree(self.RECIPES, self.GOAL, late, data=need(("mod:mill", 30, {}), ("mod:heater", 20, {})))

        self.assertEqual([], balance.rule_three(t))

    def test_a_reward_worse_on_every_point_than_an_open_machine_fails(self):
        t = tree(self.RECIPES, self.GOAL, data=need(("mod:mill", 20, {}), ("mod:heater", 20, {})))

        self.assertEqual(["2 mod:heater vs mod:mill"], [f.key for f in balance.rule_two(t)])

    def test_two_machines_of_one_tier_are_not_rivals(self):
        t = tree(self.RECIPES, self.GOAL, data=need(("mod:*", 20, {})))

        self.assertEqual([], balance.rule_two(t))

    def test_a_reward_better_on_one_point_passes(self):
        t = tree(self.RECIPES, self.GOAL, data=need(("mod:mill", 90, {}), ("mod:heater", 20, {"without_fuel": 1})))

        self.assertEqual([], balance.rule_two(t))

    def test_a_reward_that_only_costs_less_passes(self):
        data = need(("mod:mill", 90, {}), ("mod:heater", 20, {}))
        for option, price in zip(data["needs"][0]["options"], (5, 1)):
            option["costs"] = {"mod:ore": price}

        self.assertEqual([], balance.rule_two(tree(self.RECIPES, self.GOAL, data=data)))


class EffortTest(unittest.TestCase):
    def test_a_goal_far_from_the_median_of_its_stage_fails(self):
        goals = [milestone(f"mod/{name}", 1, deliver=["mod:ore"]) for name in ("small", "middle", "large")]
        for goal, count in zip(goals, (9, 10, 25)):
            goal["validation"]["items"][0]["count"] = count

        found = balance.rule_four(tree([], *goals))

        self.assertEqual([("4 mod/large (long)", 2.5)], [(f.key, f.measure) for f in found])

    def test_a_goal_that_turns_from_too_short_to_too_long_is_a_new_failure(self):
        goals = [milestone(f"mod/{name}", 1, deliver=["mod:ore"]) for name in ("short", "middle", "large")]
        for goal, count in zip(goals, (2, 10, 11)):
            goal["validation"]["items"][0]["count"] = count

        self.assertEqual([("4 mod/short (short)", 5.0)], [(f.key, f.measure) for f in balance.rule_four(tree([], *goals))])

    def test_a_craft_that_gives_more_than_asked_is_paid_whole(self):
        goal = milestone("mod/gear", 1, deliver=["mod:gear"])

        self.assertEqual(1.0, balance.efforts(tree([(CRAFT, ["mod:ore"], ["mod:gear"], "gear")], goal, counts={"gear": 4}))["mod/gear"])

    def test_a_loop_that_gives_back_more_than_it_takes_makes_nothing_free(self):
        recipes = [(CRAFT, ["mod:ore"], ["mod:ingot"], "smelt"), (CRAFT, ["mod:ingot"], ["mod:dust"], "crush"),
                   (CRAFT, ["mod:dust"], ["mod:ingot"], "back")]
        goal = milestone("mod/ingot", 1, deliver=["mod:ingot"])

        self.assertEqual(1.0, balance.efforts(tree(recipes, goal, counts={"crush": 4}))["mod/ingot"])

    def test_a_kept_tool_is_not_paid_at_every_craft(self):
        recipes = [(CRAFT, ["mod:ore", "mod:tool"], ["mod:gear"], "gear")]
        goal = milestone("mod/gear", 1, deliver=["mod:gear"])
        kept = {"effort": {**DATA["effort"], "kept": ["mod:tool"]}}

        self.assertAlmostEqual(1.2, balance.efforts(tree(recipes, goal))["mod/gear"])
        self.assertAlmostEqual(1.0, balance.efforts(tree(recipes, goal, data=kept))["mod/gear"])


class LoopTest(unittest.TestCase):
    """`mod:gold` and `mod:dust` are mined, `mod:rock` is endless, `mod:wood` grows back."""
    INFUSE = "mekanism:metallurgic_infusing"

    def loops(self, recipes, amounts=None, change=None, data=None):
        """recipes: (type, {input: count}, {output: count}, id)."""
        g = graph([(type_, list(taken), list(given), id_) for type_, taken, given, id_ in recipes], tags=self.TAGS)
        for row, (_, taken, given, _) in zip(g["recipes"], recipes):
            for slot, count in zip(row[1], taken.values()):
                slot[1] = count
            for output, count in zip(row[2], given.values()):
                output[1:] = [1, 0, count] if count < 1 else [count, 0]
        g["sources"] = {"mod:gold", "mod:diamond", "mod:rock", "mod:wood", "mod:cobble", "mod:moss", *self.TAGS["minecraft:planks"]}
        if change:
            change(g)
        t = balance.Tree(g, {"milestones": [], "stages": [{"number": 1, "threshold": 1, "module": []}]}, {**DATA, **(data or {})})
        return balance.rule_eight(t)

    TAGS = {"minecraft:planks": ["minecraft:oak_planks", "minecraft:dark_oak_planks"]}
    GOLD = [(CRAFT, {"mod:gold": 1}, {"mod:dust": 1}, "crush"), (ENRICH, {"mod:dust": 1}, {"mod:enriched": 1}, "enrich"),
            (CRAFT, {"mod:enriched": 1}, {"mod:gold_gas": 80}, "convert"),
            (INFUSE, {"mod:rock": 1, "mod:gold_gas": 100}, {"mod:gilded": 1}, "infuse"),
            (CRUSH, {"mod:gilded": 1}, {"mod:nugget": 18, "mod:rock": 0.125}, "crush_gilded"),
            (CRAFT, {"mod:nugget": 9}, {"mod:gold": 1}, "ingot")]

    def test_infused_gold_that_a_crusher_gives_back_with_interest_fails(self):
        found = self.loops(self.GOLD)

        self.assertEqual([1.6], [round(f.measure, 3) for f in found])
        self.assertIn("infuse", found[0].text)

    def test_the_gold_loop_passes_once_the_infusion_costs_what_it_gives(self):
        fair = [(t, {**taken, "mod:gold_gas": 160} if i == "infuse" else taken, given, i) for t, taken, given, i in self.GOLD]

        self.assertEqual([], self.loops(fair))

    def test_moss_put_on_a_stone_and_taken_off_passes(self):
        self.assertEqual([], self.loops([(self.INFUSE, {"mod:cobble": 1, "mod:moss": 10}, {"mod:mossy": 1}, "moss"),
                                         (CRUSH, {"mod:mossy": 1}, {"mod:cobble": 1}, "clean")]))

    def test_a_chance_output_counts_for_its_expected_value(self):
        def melt(chance):
            return [(CRAFT, {"mod:gold": 1}, {"mod:gear": 2}, "gear"), (CRUSH, {"mod:gear": 1}, {"mod:gold": chance}, "melt")]

        self.assertEqual([], self.loops(melt(0.5)))
        self.assertEqual([1.2], [round(f.measure, 3) for f in self.loops(melt(0.6))])

    def test_two_products_that_make_the_loop_pay_together_are_added(self):
        halves = [(CRUSH, {"mod:gold": 1}, {"mod:head": 1, "mod:tail": 1}, "split"),
                  (CRAFT, {"mod:head": 1, "mod:tail": 1}, {"mod:gold": 2}, "join")]

        self.assertEqual([2.0], [f.measure for f in self.loops(halves)])

    def test_ingots_nuggets_and_blocks_turned_into_each_other_pass(self):
        self.assertEqual([], self.loops([(CRAFT, {"mod:gold": 1}, {"mod:nugget": 9}, "a"), (CRAFT, {"mod:nugget": 9}, {"mod:gold": 1}, "b"),
                                         (CRAFT, {"mod:gold": 9}, {"mod:block": 1}, "c"), (CRAFT, {"mod:block": 1}, {"mod:gold": 9}, "d")]))

    def test_a_catalyst_given_back_and_a_kept_tool_are_no_gain(self):
        recipes = [(CRAFT, {"mod:rock": 1, "mod:diamond": 1}, {"mod:lens": 1, "mod:diamond": 1}, "lens"),
                   (CRAFT, {"mod:rock": 1, "mod:hammer": 1}, {"mod:dust": 1}, "hammer")]

        self.assertEqual([], self.loops(recipes, data={"effort": {**DATA["effort"], "kept": ["mod:hammer"]}}))

    def test_one_of_two_ingots_given_back_is_one_ingot_spent(self):
        def pair(g):
            g["recipes"][0][1].append(list(g["recipes"][0][1][0]))
        recipes = [(CRAFT, {"mod:gold": 1}, {"mod:gold": 1, "mod:gear": 1}, "gear"), (CRUSH, {"mod:gear": 1}, {"mod:gold": 1}, "melt")]

        self.assertEqual([], self.loops(recipes, change=pair))

    def test_a_single_recipe_that_doubles_its_input_fails(self):
        self.assertEqual([2.0], [f.measure for f in self.loops([(CRAFT, {"mod:gold": 1, "mod:rock": 1}, {"mod:gold": 2}, "double")])])

    def test_a_copy_paid_in_diamonds_passes(self):
        self.assertEqual([], self.loops([(CRAFT, {"mod:gold": 1, "mod:diamond": 7}, {"mod:gold": 2}, "copy")]))

    def test_a_metal_washed_out_of_endless_rock_is_a_farm(self):
        self.assertEqual([], self.loops([(CRUSH, {"mod:rock": 1}, {"mod:dust": 0.1}, "wash"), (CRAFT, {"mod:dust": 1}, {"mod:gold": 1}, "melt")]))

    def test_a_metal_loop_that_burns_wood_fails(self):
        burning = [(CRAFT, {"mod:gold": 1, "mod:wood": 1}, {"mod:gear": 1}, "gear"), (CRUSH, {"mod:gear": 1}, {"mod:gold": 2}, "melt")]

        self.assertEqual([2.0], [f.measure for f in self.loops(burning)])

    def test_the_same_loop_in_two_woods_is_one_finding(self):
        woods = [r for w in ("oak", "dark_oak") for r in (
            (CRAFT, {f"minecraft:{w}_planks": 1}, {f"minecraft:{w}_door": 1}, f"cut/{w}_door"),
            (CRUSH, {f"minecraft:{w}_door": 1}, {f"minecraft:{w}_planks": 2}, f"saw/{w}"))]

        self.assertEqual([("8 cut/*_door", 2.0)], [(f.key, f.measure) for f in self.loops(woods)])

    def test_a_chemical_used_every_tick_is_paid_for_every_tick(self):
        recipes = [(CRAFT, {"mod:gold": 1}, {"mod:gas": 200}, "gas"), (self.INFUSE, {"mod:rock": 1, "mod:gas": 1}, {"mod:gold": 1}, "press")]

        def per_tick(g):
            g["chemical_ticks"] = {"press": 200}
            next(e for e in g["entries"] if e[0] == "mod:gas")[1] = 2

        self.assertEqual([200.0], [round(f.measure, 3) for f in self.loops(recipes)])
        self.assertEqual([], self.loops(recipes, change=per_tick))

    def test_a_loop_that_only_leaves_a_by_product_says_so(self):
        found = self.loops([(CRAFT, {"mod:gold": 1}, {"mod:plate": 1}, "press"), (CRUSH, {"mod:plate": 1}, {"mod:gold": 1, "mod:dust": 0.5}, "saw")])

        self.assertEqual([1.5], [f.measure for f in found])
        self.assertIn("0.5 mod:dust on top", found[0].text)

    def test_a_very_small_gain_is_still_named(self):
        found = self.loops([(CRAFT, {"mod:gold": 100000}, {"mod:gear": 1}, "gear"), (CRUSH, {"mod:gear": 1}, {"mod:gold": 100001}, "melt")])

        self.assertEqual([1.00001], [round(f.measure, 6) for f in found])

    def test_an_item_only_the_loop_makes_still_has_a_price(self):
        recipes = [(CRAFT, ["mod:ore"], ["mod:gold"], "melt"), (CRAFT, ["mod:gold"], ["mod:gilded"], "infuse"),
                   (CRAFT, ["mod:gilded"], ["mod:gold"], "crush")]

        self.assertEqual(1.0, balance.efforts(tree(recipes, milestone("mod/gilded", 1, deliver=["mod:gilded"]), counts={"crush": 2}))["mod/gilded"])

    def test_a_loop_behind_another_loop_does_not_lower_a_price_either(self):
        recipes = [(CRAFT, ["mod:ore"], ["mod:gold"], "melt"), (CRAFT, ["mod:gold"], ["mod:gilded"], "infuse"), (CRAFT, ["mod:gilded"], ["mod:gold"], "crush"),
                   (CRAFT, ["mod:gilded"], ["mod:ring"], "ring"), (CRAFT, ["mod:ring"], ["mod:gear"], "cut"), (CRAFT, ["mod:gear"], ["mod:gilded"], "back"),
                   (CRAFT, ["mod:gilded"], ["mod:gear"], "plain")]
        t = tree(recipes, milestone("mod/gear", 1, deliver=["mod:gear"]), counts={"crush": 2, "ring": 4})
        t.goals["mod/gear"]["validation"]["items"][0]["count"] = 4
        t._loops = [balance.Loop((), leak, 2, "") for leak in ("infuse", "ring")]

        self.assertEqual(4.0, balance.efforts(t)["mod/gear"])

    def test_a_loop_does_not_lower_the_price_of_an_ingot(self):
        recipes = [(CRAFT, ["mod:ore"], ["mod:dust"], "dust"), (CRAFT, ["mod:dust"], ["mod:gold"], "melt"), (CRAFT, ["mod:gold"], ["mod:dust"], "crush"),
                   (CRAFT, ["mod:dust"], ["mod:gilded"], "infuse"), (CRAFT, ["mod:gilded"], ["mod:gold"], "crush_gilded")]
        t = tree(recipes, milestone("mod/gold", 1, deliver=["mod:gold"]), counts={"infuse": 2, "crush_gilded": 2})
        t.goals["mod/gold"]["validation"]["items"][0]["count"] = 4

        self.assertEqual(4.0, balance.efforts(t)["mod/gold"])


class ModTest(unittest.TestCase):
    def test_a_mod_no_other_mod_needs_is_an_island(self):
        recipes = [(CRAFT, ["create:cog"], ["mod:gear"], "gear")]
        goals = [milestone("other/gear", 1, deliver=["mod:gear"]), milestone("mekanism/own", 1, deliver=["mekanism:own"])]

        self.assertEqual(["6 mekanism"], [f.key for f in balance.rule_six(tree(recipes, *goals))])

    def test_the_mods_that_close_a_stage_are_mandatory(self):
        goals = [milestone("other/gear", 1, deliver=["create:cog"]), milestone("other/end", 2, deliver=["mekanism:own"])]

        used = [(CRAFT, ["create:cog", "mekanism:own"], ["mod:gear"], "gear")]
        goals[1]["requires"] = ["other/gear"]

        self.assertEqual(["create"], balance.mandatory_mods(tree(used, *goals)))

    def test_one_mandatory_mod_too_many_fails(self):
        goals = [milestone("other/gear", 1, deliver=["create:cog", "mekanism:own"]), milestone("other/end", 2, deliver=["mod:ore"])]
        used = [(CRAFT, ["create:cog", "mekanism:own", "mod:ore"], ["mod:gear"], "gear")]

        self.assertEqual([2], [f.measure for f in balance.rule_seven(tree(used, *goals))])

    def test_a_reward_no_later_goal_needs_is_reported(self):
        recipes = [(CRAFT, ["mod:ore"], [f"mod:{x}"], x) for x in ("used", "idle")]
        goals = [staged("mod/used", 1, "mod:used", ["used"], ["mod:ore"]), staged("mod/idle", 1, "mod:idle", ["idle"], ["mod:ore"]),
                 milestone("mod/end", 2, deliver=["mod:used"])]

        self.assertEqual({"5 mod/idle", "5 mod/end"}, {f.key for f in balance.rule_five(tree(recipes, *goals))})


class JudgeTest(unittest.TestCase):
    FOUND = [balance.Finding(1, "iron", 3.0, "iron is 3")]

    def test_a_known_failure_passes(self):
        self.assertEqual([], balance.judge(self.FOUND, [], {"1 iron": 3.0}))

    def test_a_new_failure_stops_the_check(self):
        self.assertIn("new", balance.judge(self.FOUND, [], {})[0])

    def test_a_known_failure_that_grows_stops_the_check(self):
        self.assertIn("worse", balance.judge(self.FOUND, [], {"1 iron": 2.0})[0])

    def test_a_fixed_failure_has_to_leave_the_baseline(self):
        self.assertIn("fixed", balance.judge([], [], {"1 iron": 3.0})[0])

    def test_an_exception_excuses_a_failure_only_with_a_reason(self):
        excuse = {"rule": 1, "subject": "iron", "reason": "on purpose"}

        self.assertEqual([], balance.judge(self.FOUND, [excuse], {}))
        self.assertIn("without a reason", balance.judge(self.FOUND, [{**excuse, "reason": " "}], {})[0])

    def test_an_exception_nothing_needs_stops_the_check(self):
        self.assertIn("no longer needed", balance.judge([], [{"rule": 1, "subject": "iron", "reason": "on purpose"}], {})[0])

    def test_the_update_lowers_and_drops_entries_and_never_adds_one(self):
        found = [*self.FOUND, balance.Finding(2, "new", 9.0, "")]

        self.assertEqual({"1 iron": 3.0}, balance.shrunk(found, {"1 iron": 4.0, "1 gone": 2.0}))


class DataTest(unittest.TestCase):
    def test_every_declared_figure_has_a_source_and_every_exception_a_reason(self):
        data = json.loads((balance.SPEC / "balance.json").read_text(encoding="utf-8"))

        unsourced = [o["items"] for n in data["needs"] for o in n["options"] if not o["source"].strip()]
        self.assertEqual([], unsourced + [e for e in data["exceptions"] if not e["reason"].strip()])


if __name__ == "__main__":
    unittest.main()
