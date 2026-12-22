import json
import pathlib
import tempfile
import unittest

import recipe_graph as rg
import slice as sl
from test_recipe_graph import graph, milestone, model


class BaseOnlyTest(unittest.TestCase):
    def test_the_report_lists_the_alternatives_the_pack_keeps(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "mod:kept"),
                   ("minecraft:crafting", ["other:ore"], ["mod:gear"], "mod:lost")])
        g["routes"] = {"mod:kept": {"kind": "alternative"}, "mod:lost": {"kind": "alternative"}}

        # Act
        report = rg.check(g, model(milestone("mod/first", 1, unlocks=[("mod:gear", ["mod:ore"], ["mod:lost"])])))

        # Assert
        self.assertEqual({"known": 2, "kept": ["mod:kept"]}, report["alternatives"])

    def test_an_item_only_an_alternative_makes_is_not_a_world_resource_without_alternatives(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "mod:gear_alt")])
        g["routes"] = {"mod:gear_alt": {"kind": "alternative", "base": "mod:gear"}}
        m = model(milestone("mod/first", 1, deliver=["mod:gear"]))

        # Act
        report = rg.check(g, m, base_only=True)

        # Assert
        self.assertNotEqual("ok", report["milestones"][0]["status"])


    def test_the_blocker_names_the_left_out_alternative(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "mod:gear_alt")])
        g["routes"] = {"mod:gear_alt": {"kind": "alternative", "base": "mod:gear"}}
        pack = rg.Pack(g, model(), base_only=True)

        # Act
        blocker = pack.describe(pack.index[(rg.ITEM, "mod:gear")], frozenset())

        # Assert
        self.assertEqual("made only by an alternative recipe, left out by --base-only", blocker.reason)

    def test_a_banned_base_recipe_is_reported_as_banned_not_as_alternative_only(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "mod:gear_base"),
                   ("minecraft:crafting", ["mod:ore"], ["mod:gear"], "mod:gear_alt")])
        g["routes"] = {"mod:gear_alt": {"kind": "alternative", "base": "mod:gear"}}
        m = model(milestone("mod/a", 1, unlocks=[("mod:product", ["mod:ore"], ["mod:gear_base"])]))
        pack = rg.Pack(g, m, base_only=True)

        # Act
        blocker = pack.describe(pack.index[(rg.ITEM, "mod:gear")], frozenset())

        # Assert
        self.assertEqual("no recipe left (all banned)", blocker.reason)


class VerdictTest(unittest.TestCase):
    @staticmethod
    def report(milestone_status: str = "ok", module_status: str = "ok", **extra) -> dict:
        return {"summary": {"ok": int(milestone_status == "ok"), "milestones": 1},
                "milestones": [{"key": "mod/a", "status": milestone_status}],
                "modules": [{"stage": 2, "item": "arffornia:relay_core", "status": module_status}],
                "unusable_unlocks": [], "never_craftable": [], "leaks": [], "backward_links": [], "unwrapped_originals": [], "alternatives": {"known": 1, "kept": ["arffornia:alt"]},
                **extra}

    def test_fails_on_every_list_of_errors_of_the_report(self):
        cases = {"unusable_unlocks": [{"milestone": "mod/a", "item": "mod:gear"}], "never_craftable": [{"item": "mod:gear"}],
                 "leaks": [{"item": "mod:gear"}], "backward_links": [{"milestone": "mod/a", "requires": "mod:gear"}],
                 "unwrapped_originals": [{"milestone": "mod/a", "item": "mod:gear", "recipe": "mod:x", "reason": "wrapped_twice"}]}
        for name, rows in cases.items():
            with self.subTest(name):
                # Act
                ok, text = sl.verdict(self.report(), self.report(**{name: rows}))

                # Assert
                self.assertFalse(ok)
                self.assertIn("mod:gear", text)

    def test_says_when_no_alternative_runs_in_the_pack(self):
        # Act
        _, text = sl.verdict(self.report(alternatives={"known": 7, "kept": []}), self.report())

        # Assert
        self.assertIn("alternatives that run in this pack: 0 of 7; both runs above check the same recipes", text)

    def test_passes_when_every_milestone_and_module_is_ok_both_ways(self):
        # Act
        ok, _ = sl.verdict(self.report(), self.report())

        # Assert
        self.assertTrue(ok)

    def test_fails_on_a_report_that_checked_nothing(self):
        for name in ("milestones", "modules"):
            with self.subTest(name):
                # Act
                ok, text = sl.verdict(self.report(), self.report(**{name: []}))

                # Assert
                self.assertFalse(ok)
                self.assertIn("checked", text)

    def test_fails_when_a_milestone_passes_only_with_alternatives(self):
        # Act
        ok, text = sl.verdict(self.report(), self.report(milestone_status="unreachable"))

        # Assert
        self.assertFalse(ok)
        self.assertIn("mod/a: unreachable", text)

    def test_fails_when_a_module_is_not_completable(self):
        # Act
        ok, _ = sl.verdict(self.report(module_status="not_completable"), self.report())

        # Assert
        self.assertFalse(ok)

    def test_the_command_exits_non_zero_on_a_failing_report(self):
        # Arrange
        with tempfile.TemporaryDirectory() as tmp:
            full, base = pathlib.Path(tmp, "full.json"), pathlib.Path(tmp, "base.json")
            full.write_text(json.dumps(self.report()), encoding="utf-8")
            base.write_text(json.dumps(self.report(milestone_status="unreachable")), encoding="utf-8")

            # Act
            code = sl.main(["verdict", str(full), str(base)])

        # Assert
        self.assertEqual(1, code)


class CutTest(unittest.TestCase):
    SPEC = {"format": sl.SLICE_FORMAT, "name": "t", "mods": ["mod"], "graphs": ["tutorial", "mod"], "full_stages": 2,
            "preview": ["mod/late"]}

    def full_model(self):
        return {"stages": [{"number": n, "module": [{"item": f"arffornia:core{n}", "count": 1}]} for n in (1, 2, 3)],
                "graphs": [{"key": "mod"}, {"key": "other"}, {"key": "tutorial"}],
                "milestones": [milestone("tutorial/a", 1, deliver=["mod:ingot"]),
                               milestone("mod/b", 2, requires=["tutorial/a", "other/x"], deliver=["mod:gear"]),
                               milestone("other/x", 2, deliver=["other:thing"]),
                               milestone("mod/late", 3, requires=["mod/b"], deliver=["mod:gear"]),
                               milestone("mod/later", 3, deliver=["mod:gear"])]}

    def test_keeps_the_slice_graphs_and_the_preview_and_drops_requirements_outside(self):
        # Act
        cut = sl.cut(self.full_model(), self.SPEC)

        # Assert
        self.assertEqual({m["key"]: m["requires"] for m in cut["milestones"]},
                         {"tutorial/a": [], "mod/b": ["tutorial/a"], "mod/late": ["mod/b"]})

    def test_a_preview_stage_keeps_no_noyau_module(self):
        # Act
        cut = sl.cut(self.full_model(), self.SPEC)

        # Assert
        self.assertEqual([s["module"] for s in cut["stages"]],
                         [[{"item": "arffornia:core1", "count": 1}], [{"item": "arffornia:core2", "count": 1}], []])

    def test_a_link_of_the_slice_spec_becomes_a_requirement(self):
        # Arrange
        spec = {**self.SPEC, "links": {"mod/late": ["tutorial/a"]}}

        # Act
        cut = sl.cut(self.full_model(), spec)

        # Assert
        self.assertEqual(next(m["requires"] for m in cut["milestones"] if m["key"] == "mod/late"), ["mod/b", "tutorial/a"])

    def test_a_link_to_a_milestone_the_cut_drops_stops_the_cut(self):
        # Act / Assert
        with self.assertRaisesRegex(SystemExit, "other/x"):
            sl.cut(self.full_model(), {**self.SPEC, "links": {"mod/late": ["other/x"]}})

    def test_a_slice_graph_the_model_does_not_have_stops_the_cut(self):
        # Act / Assert
        with self.assertRaisesRegex(SystemExit, "typo"):
            sl.cut(self.full_model(), {**self.SPEC, "graphs": ["tutorial", "mod", "typo"]})

    def test_a_slice_milestone_delivering_another_mods_item_stops_the_cut(self):
        # Arrange
        full = self.full_model()
        full["milestones"][1]["validation"]["items"].append({"item": "other:thing", "count": 1})

        # Act / Assert
        with self.assertRaises(SystemExit):
            sl.cut(full, self.SPEC)


if __name__ == "__main__":
    unittest.main()
