import collections
import json
import pathlib
import tempfile
import unittest

import progression_check
import progression_gen as pg
import recipe_graph as rg

SCHEMA = pathlib.Path(__file__).resolve().parent.parent / "docs/specs/017-progression-model/progression-model.schema.json"
HAND = rg.INVENTORY


def graph(recipes, machines=None, blocks=()):
    """recipes: (type, [input ids], [output ids], recipe id). machines: type -> machine item id."""
    machines = machines or {}
    entries, index, alts, types, rows = [], {}, [], [], []

    def entry(id_):
        if id_ not in index:
            index[id_] = len(entries)
            entries.append([id_, rg.ITEM])
        return index[id_]

    def alt(ids):
        alts.append([entry(i) for i in ids])
        return len(alts) - 1

    type_idx = {}
    for rtype, inputs, outputs, rid in recipes:
        if rtype not in type_idx:
            type_idx[rtype] = len(types)
            types.append([rtype, [entry(machines[rtype])] if rtype in machines else [], "table"])
        rows.append([type_idx[rtype], [[alt([i]), 1, rg.ITEM] for i in inputs], [[alt([o]), 1, rg.ITEM] for o in outputs],
                     rid])
    return {"entries": entries, "alts": alts, "types": types, "recipes": rows, "tags": {}, "blocks": sorted(blocks)}


# Two mods. alpha's press makes plates; plates make casings; beta's mixer needs an alpha casing; beta's
# tanks climb a tier ladder, the elite one through alpha's advanced press.
TWO_MODS = graph(
    [(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
     (HAND, ["mod:iron", "mod:redstone"], ["alpha:press"], "alpha:press"),
     ("alpha:pressing", ["mod:iron"], ["alpha:plate"], "alpha:plate"),
     (HAND, ["alpha:plate", "alpha:plate"], ["alpha:casing"], "alpha:casing"),
     (HAND, ["alpha:press", "alpha:casing"], ["alpha:advanced_press"], "alpha:advanced_press"),
     ("alpha:heavy_pressing", ["alpha:plate"], ["alpha:dense_plate"], "alpha:dense_plate"),
     (HAND, ["alpha:casing", "mod:iron"], ["beta:mixer"], "beta:mixer"),
     ("beta:mixing", ["mod:iron", "mod:redstone"], ["beta:alloy"], "beta:alloy"),
     (HAND, ["mod:iron"], ["beta:basic_tank"], "beta:basic_tank"),
     (HAND, ["beta:basic_tank", "beta:alloy"], ["beta:advanced_tank"], "beta:advanced_tank"),
     (HAND, ["beta:advanced_tank", "alpha:dense_plate"], ["beta:elite_tank"], "beta:elite_tank")],
    machines={"alpha:pressing": "alpha:press", "alpha:heavy_pressing": "alpha:advanced_press",
              "beta:mixing": "beta:mixer"},
    blocks={"alpha:press", "alpha:advanced_press", "beta:mixer", "beta:basic_tank", "beta:advanced_tank",
            "beta:elite_tank"})
PARAMS = pg.Params(stage_weights=(1, 1, 1, 1))


def unlocked(model):
    return {u["item"]: m for m in model["milestones"] for u in m["unlocks"]}


class KeystoneTest(unittest.TestCase):
    def test_gates_machines_cross_mod_parts_and_tier_steps(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertEqual({"alpha:press", "alpha:casing", "alpha:advanced_press", "beta:mixer", "beta:advanced_tank",
                          "beta:elite_tank"}, set(unlocked(model)))

    def test_never_gates_what_a_machine_produces(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertFalse({"alpha:plate", "alpha:dense_plate", "beta:alloy"} & set(unlocked(model)))

    def test_bans_every_original_recipe_of_a_keystone(self):
        # Arrange
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:iron"], ["alpha:press"], "alpha:press"),
                   (HAND, ["mod:gold"], ["alpha:press"], "alpha:press_from_gold"),
                   ("alpha:pressing", ["mod:iron"], ["alpha:plate"], "alpha:plate")],
                  machines={"alpha:pressing": "alpha:press"})

        # Act
        model, _, _ = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual(["alpha:press", "alpha:press_from_gold"], unlocked(model)["alpha:press"]["unlocks"][0]["recipes_to_ban"])

    def test_a_decorative_mod_gets_no_graph(self):
        # Arrange
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:stone"], ["chipped:chisel_table"], "chipped:table"),
                   ("chipped:chiseling", ["mod:stone"], ["chipped:fancy_stone"], "chipped:fancy")],
                  machines={"chipped:chiseling": "chipped:chisel_table"})

        # Act
        model, stats, _ = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual(0, stats["mods"])

    def test_reads_tier_words_and_sizes_in_item_names(self):
        # Act
        parsed = [pg.tier_and_family(x) for x in ("ae2:cell_component_16k", "mekanism:ultimate_energy_cube",
                                                   "mod:machine_tier_2", "mod:plate")]

        # Assert
        self.assertEqual([(2, "cell_component"), (3, "energy_cube"), (2, "machine"), (0, "plate")], parsed)


class PlacementTest(unittest.TestCase):
    def test_a_milestone_never_sits_before_what_it_requires(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        stage = {m["key"]: m["stage"] for m in model["milestones"]}
        self.assertEqual([], [(m["key"], p) for m in model["milestones"] for p in m["requires"] if stage[p] > m["stage"]])

    def test_a_higher_tier_never_lands_earlier_than_a_lower_one(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1, 1), weight_tier=-10))

        # Assert
        items = unlocked(model)
        self.assertLessEqual(items["beta:advanced_tank"]["stage"], items["beta:elite_tank"]["stage"])

    def test_a_milestone_requires_the_one_that_unlocks_its_cross_mod_part(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        items = unlocked(model)
        self.assertIn(items["alpha:casing"]["key"], items["beta:mixer"]["requires"])

    def test_a_mod_is_split_into_several_milestones(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertGreater(sum(m["graph"] == "alpha" for m in model["milestones"]), 1)

    def test_a_milestone_unlocks_at_most_the_configured_number_of_items(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1,), max_unlocks=1, spine=False))

        # Assert
        self.assertEqual({1}, {len(m["unlocks"]) for m in model["milestones"]})


class ProposalTest(unittest.TestCase):
    def test_the_proposal_passes_every_check(self):
        # Arrange
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Act
        checks = progression_check.build(model, TWO_MODS)

        # Assert
        self.assertEqual([], pg.verdict(checks))

    def test_every_milestone_asks_for_items_to_deliver(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertEqual([], [m["key"] for m in model["milestones"] if not m["validation"]])

    def test_the_same_pack_gives_the_same_bytes(self):
        # Act
        first, second = (json.dumps(pg.generate(TWO_MODS, pg.Params())[0]) for _ in range(2))

        # Assert
        self.assertEqual(first, second)

    def test_the_proposal_follows_the_snapshot_schema(self):
        # Arrange
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Act
        errors = list(jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text())).iter_errors(model))

        # Assert
        self.assertEqual([], errors)

    def test_the_verdict_flags_a_leak(self):
        # Arrange
        checks = {"summary": {"by_code": {"leak": 2}}, "stages": {}}

        # Act
        problems = pg.verdict(checks)

        # Assert
        self.assertEqual(["leak: 2"], problems)


MAGIC = graph(
    [(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
     (HAND, ["mod:stone", "mod:gold"], ["mage:altar"], "mage:altar"),
     ("mage:ritual", ["mod:gold"], ["mage:essence"], "mage:essence"),
     (HAND, ["mod:stone"], ["mage:basic_wand"], "mage:basic_wand"),
     (HAND, ["mage:basic_wand", "mage:essence"], ["mage:advanced_wand"], "mage:advanced_wand")],
    machines={"mage:ritual": "mage:altar"}, blocks={"mage:altar"})


class RulesOf28NovTest(unittest.TestCase):
    def test_stage_one_holds_only_the_tutorial_picks_and_what_they_need(self):
        # Arrange
        tutorial = ({"key": "first", "title": {"en": "First"}, "unlocks": ["beta:mixer"]},)

        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(3, 1, 1), tutorial=tutorial))

        # Assert
        first = {u["item"] for m in model["milestones"] if m["stage"] == 1 for u in m["unlocks"]}
        self.assertEqual({"beta:mixer", "alpha:casing", "alpha:press"}, first)

    def test_a_tutorial_milestone_is_titled_from_the_file(self):
        # Arrange
        tutorial = ({"key": "first", "title": {"en": "First", "fr": "Premier"}, "unlocks": ["beta:basic_tank"]},)

        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), tutorial=tutorial))

        # Assert
        self.assertEqual({"en": "First", "fr": "Premier"}, unlocked(model)["beta:basic_tank"]["title"])

    def test_a_tutorial_pick_that_needs_a_later_pick_is_refused(self):
        # Arrange
        tutorial = ({"key": "one", "title": {"en": "One"}, "unlocks": ["beta:mixer"]},
                    {"key": "two", "title": {"en": "Two"}, "unlocks": ["alpha:casing"]})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "reorder"):
            pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), tutorial=tutorial))

    def test_a_tutorial_pick_that_cannot_be_gated_is_refused(self):
        # Arrange
        tutorial = ({"key": "one", "title": {"en": "One"}, "unlocks": ["alpha:plate"]},)

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "made by a machine"):
            pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), tutorial=tutorial))

    def test_a_mod_tagged_magic_starts_at_the_magic_stage(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1), tags={"beta": ("magic", "storage")}))

        # Assert
        self.assertEqual(2, min(m["stage"] for m in model["milestones"] if m["graph"] == "beta"))

    def test_each_graph_carries_the_tags_of_its_mod(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), tags={"beta": ("storage", "tech")}))

        # Assert
        self.assertEqual(["storage", "tech"], {g["key"]: g["tags"] for g in model["graphs"]}["beta"])

    def test_a_big_mod_keeps_more_keystones(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), max_per_mod=1, max_per_big_mod=2, big_mod=1)

        # Act
        _, _, gen = pg.generate(TWO_MODS, params)

        # Assert
        self.assertEqual(2, sum(k.mod == "alpha" for k in gen.keystones.values()))

    def test_the_checklist_says_why_a_hand_unlock_is_dropped(self):
        # Arrange
        model, _, gen = pg.generate(TWO_MODS, PARAMS)
        hand = {"graphs": [{"key": "a", "name": {"en": "A"}}],
                "milestones": [{"key": "a/one", "graph": "a", "stage": 1, "unlocks": [{"item": "alpha:plate"}]}]}

        # Act
        rows = pg.checklist(gen, model, hand)["graphs"][0]["unlocks"]

        # Assert
        self.assertEqual(("dropped", ["made by a machine: alpha:pressing"]), (rows[0]["status"], rows[0]["why"]))

    def test_each_graph_has_one_spine_per_stage(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1,)))

        # Assert
        roots = collections.Counter(m["graph"] for m in model["milestones"]
                                    if not any(p.split("/")[0] == m["graph"] for p in m["requires"]))
        self.assertEqual({1}, set(roots.values()))

    def test_a_magic_mod_gets_a_magic_graph_from_stage_two(self):
        # Act
        model, _, _ = pg.generate(MAGIC, pg.Params(stage_weights=(1, 1, 1)))

        # Assert
        branch = {g["key"]: g["branch"] for g in model["graphs"]}["mage"]
        self.assertEqual(("magic", 2), (branch, min(m["stage"] for m in model["milestones"])))

    def test_never_gates_what_a_ritual_makes(self):
        # Act
        model, _, _ = pg.generate(MAGIC, pg.Params(stage_weights=(1, 1, 1)))

        # Assert
        self.assertNotIn("mage:essence", unlocked(model))

    def test_the_load_grows_from_3000_to_about_12_million(self):
        # Act
        loads = (pg.Params().load(1), pg.Params().load(11))

        # Assert
        self.assertEqual((3000, 12.4), (loads[0], round(loads[1] / 1e6, 1)))

    def test_a_stage_delivers_its_load(self):
        # Act
        _, stats, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), load_base=1000))

        # Assert
        self.assertAlmostEqual(1000, stats["load"]["1"], delta=10)

    def test_a_ritual_item_is_delivered_in_smaller_counts_than_a_machine_product(self):
        # Arrange
        gen = pg.Generator(MAGIC, pg.Params())

        # Act
        weights = gen._weight("mage:essence"), gen._weight("mod:gold")

        # Assert
        self.assertLess(weights[0], weights[1])

    def test_deliveries_take_basics_of_the_stage_and_one_item_of_the_mod(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1, 1, 1),
                           basics={s: ["mod:iron", "mod:redstone"] for s in (1, 2, 3, 4)})

        # Act
        model, _, _ = pg.generate(TWO_MODS, params)

        # Assert
        mixer = unlocked(model)["beta:mixer"]
        items = [i["item"] for i in mixer["validation"]["items"]]
        self.assertEqual(({"mod:iron", "mod:redstone"}, "beta"), (set(items[:2]), pg.mod_of(items[2])))

    def test_module_counts_are_fixed_by_stage(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), basics={2: ["mod:iron"]}, load_base=100, load_growth=2, module_share=0.5)

        # Act
        model, _, _ = pg.generate(TWO_MODS, params)

        # Assert
        self.assertEqual([{"item": "mod:iron", "count": 100}], model["stages"][1]["module"])

    def test_the_register_gives_the_reason_a_mod_has_no_graph(self):
        # Arrange
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"), (HAND, ["mod:stone"], ["chipped:fancy"], "fancy")])
        model, _, gen = pg.generate(g, PARAMS)

        # Act
        rows = {r["mod"]: r for r in pg.register(gen, model)}

        # Assert
        self.assertEqual(["decoration or world generation"], rows["chipped"]["reasons"])

    def test_extra_design_rules_run_after_the_checks(self):
        # Arrange
        model, _, _ = pg.generate(TWO_MODS, PARAMS)
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        rules = pathlib.Path(directory.name) / "rules.py"
        rules.write_text("def rules(model):\n    return [{'severity': 'warning', 'code': 'dip', 'message': 'x'}]\n")

        # Act
        codes = [f["code"] for f in pg.design_lint(model, rules)]

        # Assert
        self.assertIn("dip", codes)


class DesignInputsTest(unittest.TestCase):
    def test_every_milestone_gets_a_shape_a_reason_and_what_it_gives(self):
        # Arrange
        model, _, gen = pg.generate(TWO_MODS, PARAMS)

        # Act
        design = pg.design_fields(gen, model)

        # Assert
        rows = design["milestones"].values()
        self.assertEqual([], [r for r in rows if not (r["shape"] and r["reason"]["en"] and r["gives"])])

    def test_a_machine_milestone_teaches_the_recipe_types_of_its_machine(self):
        # Arrange
        model, _, gen = pg.generate(TWO_MODS, PARAMS)

        # Act
        design = pg.design_fields(gen, model)

        # Assert
        key = unlocked(model)["beta:mixer"]["key"]
        self.assertEqual(["beta:mixing"], design["milestones"][key]["teaches"])

    def test_the_throughput_register_uses_the_recipe_time_when_the_dump_has_one(self):
        # Arrange
        g = json.loads(json.dumps(TWO_MODS))
        g["durations"] = {"alpha:plate": 100}
        _, _, gen = pg.generate(g, PARAMS)

        # Act
        rows = pg.throughput(gen)["items"]

        # Assert
        self.assertEqual(({"rate": 12.0, "source": "dump"}, None),
                         ({k: rows["alpha:plate"][k] for k in ("rate", "source")}, rows["alpha:casing"]["rate"]))


class ThresholdsOf28NovTest(unittest.TestCase):
    def test_a_ritual_item_is_asked_16_at_most_per_line(self):
        # Arrange
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:stone"], ["mage:altar"], "mage:altar"),
                   ("mage:ritual", ["mod:gold"], ["mage:essence"], "mage:essence"),
                   (HAND, ["mage:essence"], ["mage:advanced_wand"], "mage:advanced_wand")],
                  machines={"mage:ritual": "mage:altar"}, blocks={"mage:altar"})

        # Act
        model, _, _ = pg.generate(g, pg.Params(stage_weights=(1, 1, 1), load_base=1e6))

        # Assert
        counts = [i["count"] for m in model["milestones"] for i in m["validation"]["items"] if i["item"] == "mage:essence"]
        self.assertEqual([16], counts)

    def test_flags_a_graph_holding_more_than_its_share_of_a_stage(self):
        # Arrange
        model = {"stages": [{"number": 1, "threshold": 0.8}],
                 "milestones": [{"stage": 1, "graph": "a"}, {"stage": 1, "graph": "a"}, {"stage": 1, "graph": "b"}]}

        # Act
        codes = [f["code"] for f in pg.graph_share(model)]

        # Assert
        self.assertEqual(["graph_share", "graph_share"], codes)


if __name__ == "__main__":
    unittest.main()
