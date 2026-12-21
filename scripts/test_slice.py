import json
import pathlib
import tempfile
import unittest

import recipe_graph as rg
import slice as sl
from test_recipe_graph import graph, milestone, model


def reachable(pack: rg.Pack, item: str) -> bool:
    return bool(pack.reach(frozenset())[pack.index[(rg.ITEM, item)]])


SLICE = frozenset({"mod"})


class SliceModeTest(unittest.TestCase):
    def test_an_item_of_a_mod_outside_the_slice_is_not_a_world_resource(self):
        # Arrange
        g = graph([("minecraft:crafting", ["other:ore"], ["mod:ingot"], "mod:ingot")])

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertFalse(reachable(pack, "mod:ingot"))

    def test_an_item_only_another_mod_crafts_does_not_become_a_world_resource(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "other:gear_from_ore")])

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertFalse(reachable(pack, "mod:gear"))

    def test_a_vanilla_item_only_another_mod_crafts_is_found_in_the_world(self):
        # Arrange
        g = graph([("minecraft:crafting", ["other:statue"], ["minecraft:sweet_berries"], "other:statue_loot")])

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertTrue(reachable(pack, "minecraft:sweet_berries"))

    def test_a_slot_keeps_its_slice_alternatives(self):
        # Arrange
        g = graph([("minecraft:crafting", [["other:plate", "mod:ingot"]], ["mod:gear"], "mod:gear")])

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertTrue(reachable(pack, "mod:gear"))

    def test_a_recipe_run_by_a_machine_of_another_mod_is_gone(self):
        # Arrange
        g = graph([("other:press", ["mod:ingot"], ["mod:gear"], "mod:pressing/gear")], machines={"other:press": "other:press"})

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertFalse(reachable(pack, "mod:gear"))

    def test_the_slice_item_of_a_unified_tag_stands_in_for_the_hidden_one(self):
        # Arrange: Almost Unified left only `other:plate_iron` in `c:plates/iron`; the slice's `mod:iron_sheet` is hidden.
        g = graph([("minecraft:crafting", ["minecraft:iron_ingot"], ["mod:iron_sheet"], "mod:iron_sheet"),
                   ("minecraft:crafting", ["other:plate_iron"], ["mod:gear"], "mod:gear")],
                  tags={"c:plates/iron": ["other:plate_iron"]})

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertTrue(reachable(pack, "mod:gear"))

    def test_a_unified_output_comes_out_as_the_slice_member_of_its_tag(self):
        # Arrange
        g = graph([("minecraft:crafting", ["minecraft:iron_ingot"], ["other:dust_steel"], "mod:steel_dust"),
                   ("minecraft:crafting", ["mod:dust_steel"], ["mod:casing"], "mod:casing")],
                  tags={"c:dusts/steel": ["other:dust_steel", "mod:dust_steel"]})

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        self.assertTrue(reachable(pack, "mod:casing"))

    def test_the_whole_pack_is_unchanged_without_a_slice(self):
        # Arrange
        g = graph([("minecraft:crafting", ["other:ore"], ["mod:ingot"], "mod:ingot")])

        # Act
        pack = rg.Pack(g, model())

        # Assert
        self.assertTrue(reachable(pack, "mod:ingot"))

    def test_check_fails_a_milestone_that_needs_a_mod_outside_the_slice(self):
        # Arrange
        g = graph([("minecraft:crafting", ["other:battery"], ["arffornia:energy_lattice"], "arffornia:energy_lattice")])
        m = model(milestone("mod/first", 2, deliver=["arffornia:energy_lattice"]))

        # Act
        report = rg.check(g, m, mods=SLICE)

        # Assert
        self.assertEqual(report["milestones"][0]["status"], "unreachable")


    def test_a_unified_output_with_two_stand_ins_makes_only_the_first(self):
        # Arrange: `c:nuggets/brass_like` also lists a vanilla nugget; Almost Unified makes one item, not both.
        g = graph([("minecraft:crafting", ["mod:ingot"], ["other:brass_nugget"], "mod:brass_nugget"),
                   ("minecraft:crafting", ["mod:brass_nugget"], ["mod:gear"], "mod:gear"),
                   ("minecraft:crafting", ["minecraft:gold_nugget"], ["mod:board"], "mod:board")],
                  tags={"c:nuggets/brass": ["other:brass_nugget", "mod:brass_nugget"],
                        "c:nuggets/brass_like": ["other:brass_nugget", "minecraft:gold_nugget"]})

        # Act
        pack = rg.Pack(g, model(), mods=SLICE)

        # Assert
        made = pack.outputs[pack.recipe_ids.index("mod:brass_nugget")]
        self.assertEqual(["mod:brass_nugget"], [pack.ids[x] for x in made])

    def test_an_item_only_mods_outside_the_slice_make_is_not_called_banned(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "other:gear_from_ore")])
        pack = rg.Pack(g, model(), mods=SLICE)

        # Act
        blocker = pack.describe(pack.index[(rg.ITEM, "mod:gear")], frozenset())

        # Assert
        self.assertEqual("made only by mods outside the slice", blocker.reason)


class BaseOnlyTest(unittest.TestCase):
    def test_the_report_lists_the_alternatives_the_slice_keeps(self):
        # Arrange
        g = graph([("minecraft:crafting", ["mod:ore"], ["mod:gear"], "mod:kept"),
                   ("minecraft:crafting", ["other:ore"], ["mod:gear"], "mod:lost")])
        g["routes"] = {"mod:kept": {"kind": "alternative"}, "mod:lost": {"kind": "alternative"}}

        # Act
        report = rg.check(g, model(), mods=SLICE)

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
                "unusable_unlocks": [], "never_craftable": [], "leaks": [], "alternatives": {"known": 1, "kept": ["arffornia:alt"]},
                **extra}

    def test_fails_on_an_unusable_unlock_a_never_craftable_item_or_a_leak(self):
        cases = {"unusable_unlocks": [{"milestone": "mod/a", "item": "mod:gear"}], "never_craftable": [{"item": "mod:gear"}],
                 "leaks": [{"item": "mod:gear"}]}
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

    def test_a_slice_milestone_delivering_another_mods_item_stops_the_cut(self):
        # Arrange
        full = self.full_model()
        full["milestones"][1]["validation"]["items"].append({"item": "other:thing", "count": 1})

        # Act / Assert
        with self.assertRaises(SystemExit):
            sl.cut(full, self.SPEC)


class OverlayTest(unittest.TestCase):
    def write(self, root: pathlib.Path, path: str, recipe: dict):
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(recipe), encoding="utf-8")

    def dump(self, root: pathlib.Path) -> pathlib.Path:
        dump = root / "dump"
        dump.mkdir()
        (dump / "items.jsonl").write_text('{"id":"minecraft:paper"}\n{"id":"create:shaft"}\n', encoding="utf-8")
        (dump / "tags.json").write_text('{"c:ingots/zinc": []}', encoding="utf-8")
        (dump / "summary.json").write_text("{}", encoding="utf-8")
        (dump / "recipes.jsonl").write_text(
            '{"id":"arffornia:component/polymer_plate","type":"minecraft:crafting","serializer":"x","ingredients":[]}\n'
            '{"id":"minecraft:book","type":"minecraft:crafting","serializer":"x","ingredients":[]}\n', encoding="utf-8")
        return dump

    def test_only_recipes_whose_conditions_hold_in_the_pack_are_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            # Arrange
            root = pathlib.Path(tmp)
            dump = self.dump(root)
            recipes = root / "recipe"
            machine = {"type": "arffornia:machine", "machine": "arffornia:assembler",
                       "ingredients": [{"ingredient": {"item": "minecraft:paper"}, "count": 3}],
                       "results": [{"id": "arffornia:polymer_plate", "count": 1}]}
            self.write(recipes, "assembler/polymer_plate.json", machine)
            self.write(recipes, "assembler/with_create.json",
                       {**machine, "neoforge:conditions": [{"type": "neoforge:mod_loaded", "modid": "create"}]})
            self.write(recipes, "assembler/with_oritech.json",
                       {**machine, "neoforge:conditions": [{"type": "neoforge:mod_loaded", "modid": "oritech"}]})
            self.write(recipes, "assembler/with_zinc.json", {**machine, "neoforge:conditions": [
                {"type": "neoforge:not", "value": {"type": "neoforge:tag_empty", "tag": "c:ingots/zinc"}}]})

            # Act
            rows = sl.overlay(recipes, dump)

            # Assert
            self.assertEqual([r["id"] for r in rows], ["arffornia:assembler/polymer_plate", "arffornia:assembler/with_create"])

    def test_recipes_outside_data_arffornia_are_listed_as_kept_from_the_dump(self):
        # Arrange
        with tempfile.TemporaryDirectory() as tmp:
            data = pathlib.Path(tmp, "data")
            for ns, path in (("create", "crafting/kinetics/hand_crank"), ("arffornia", "assembler/iron_sheet")):
                f = data / ns / "recipe" / f"{path}.json"
                f.parent.mkdir(parents=True)
                f.write_text("{}", encoding="utf-8")

            # Act
            kept = sl.other_namespaces([data])

        # Assert
        self.assertEqual(["create:crafting/kinetics/hand_crank"], kept)

    def test_the_new_dump_has_exactly_the_overlay_as_arffornia_recipes(self):
        with tempfile.TemporaryDirectory() as tmp:
            # Arrange
            root = pathlib.Path(tmp)
            dump = self.dump(root)
            row = {"id": "arffornia:assembler/polymer_plate", "type": "arffornia:machine", "serializer": "arffornia:machine",
                   "ingredients": [], "json": {}}

            # Act
            sl.write_dump(dump, [row], root / "out")

            # Assert
            ids = [json.loads(line)["id"] for line in (root / "out" / "recipes.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(ids, ["minecraft:book", "arffornia:assembler/polymer_plate"])


if __name__ == "__main__":
    unittest.main()
