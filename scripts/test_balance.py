import json
import unittest

import balance
from test_recipe_graph import graph, milestone, staged

CRAFT, ENRICH, CRUSH = "minecraft:crafting", "mekanism:enriching", "create:crushing"
MACHINES = {ENRICH: "mekanism:chamber", CRUSH: "create:wheel"}
DATA = {
    "thresholds": {"same_product": 1.5, "declared_strength": 2, "free_beats_locked": 1.5, "effort_low": 0.5, "effort_high": 2,
                   "reward_used_within_stages": 2, "mandatory_mods": 1},
    "mods": {"create": {"namespaces": ["create"]}, "mekanism": {"namespaces": ["mekanism"]}},
    "strengths": {}, "ores": {"mod:gem": ["c:ores/gem"]}, "needs": [], "exceptions": [],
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
