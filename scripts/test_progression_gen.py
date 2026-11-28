import json
import pathlib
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
PARAMS = pg.Params(stages=4)


def unlocked(model):
    return {u["item"]: m for m in model["milestones"] for u in m["unlocks"]}


class KeystoneTest(unittest.TestCase):
    def test_gates_machines_cross_mod_parts_and_tier_steps(self):
        # Act
        model, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertEqual({"alpha:press", "alpha:casing", "alpha:advanced_press", "beta:mixer", "beta:advanced_tank",
                          "beta:elite_tank"}, set(unlocked(model)))

    def test_never_gates_what_a_machine_produces(self):
        # Act
        model, _ = pg.generate(TWO_MODS, PARAMS)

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
        model, _ = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual(["alpha:press", "alpha:press_from_gold"], unlocked(model)["alpha:press"]["unlocks"][0]["recipes_to_ban"])

    def test_a_decorative_mod_gets_no_graph(self):
        # Arrange
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:stone"], ["chipped:chisel_table"], "chipped:table"),
                   ("chipped:chiseling", ["mod:stone"], ["chipped:fancy_stone"], "chipped:fancy")],
                  machines={"chipped:chiseling": "chipped:chisel_table"})

        # Act
        model, stats = pg.generate(g, PARAMS)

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
        model, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        stage = {m["key"]: m["stage"] for m in model["milestones"]}
        self.assertEqual([], [(m["key"], p) for m in model["milestones"] for p in m["requires"] if stage[p] > m["stage"]])

    def test_a_higher_tier_never_lands_earlier_than_a_lower_one(self):
        # Act
        model, _ = pg.generate(TWO_MODS, pg.Params(stages=4, weight_tier=-10))

        # Assert
        items = unlocked(model)
        self.assertLessEqual(items["beta:advanced_tank"]["stage"], items["beta:elite_tank"]["stage"])

    def test_a_milestone_requires_the_one_that_unlocks_its_cross_mod_part(self):
        # Act
        model, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        items = unlocked(model)
        self.assertIn(items["alpha:casing"]["key"], items["beta:mixer"]["requires"])

    def test_a_mod_is_split_into_several_milestones(self):
        # Act
        model, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertGreater(sum(m["graph"] == "alpha" for m in model["milestones"]), 1)

    def test_a_milestone_unlocks_at_most_the_configured_number_of_items(self):
        # Act
        model, _ = pg.generate(TWO_MODS, pg.Params(stages=1, max_unlocks=1))

        # Assert
        self.assertEqual({1}, {len(m["unlocks"]) for m in model["milestones"]})


class ProposalTest(unittest.TestCase):
    def test_the_proposal_passes_every_check(self):
        # Arrange
        model, _ = pg.generate(TWO_MODS, PARAMS)

        # Act
        checks = progression_check.build(model, TWO_MODS)

        # Assert
        self.assertEqual([], pg.verdict(checks))

    def test_every_milestone_asks_for_items_to_deliver(self):
        # Act
        model, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertEqual([], [m["key"] for m in model["milestones"] if not m["validation"]])

    def test_the_same_pack_gives_the_same_bytes(self):
        # Act
        first, second = (json.dumps(pg.generate(TWO_MODS, PARAMS)[0]) for _ in range(2))

        # Assert
        self.assertEqual(first, second)

    def test_the_proposal_follows_the_snapshot_schema(self):
        # Arrange
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        model, _ = pg.generate(TWO_MODS, PARAMS)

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


if __name__ == "__main__":
    unittest.main()
