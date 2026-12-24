import copy
import json
import pathlib
import tempfile
import unittest

import alternatives as alt
import progression_check as pc
import recipe_graph as rg
from test_recipe_graph import graph as recipe_graph_of

try:
    import scipy  # noqa: F401
except ImportError:
    scipy = None

FIXTURE = pathlib.Path(__file__).resolve().parent / "fixtures/029-alternatives"
SPEC_028 = pathlib.Path(__file__).resolve().parent.parent / "docs/specs/028-first-arffornia-materials/recipes.jsonl"
CONTROLLER = "arffornia:assembler_controller"
ASSEMBLER = "arffornia:assembler"


def machine(rid, ins, outs, time=200, energy=2000, fluids=(), drive=None, route=None, process=None, machine_id=ASSEMBLER,
            chance=None):
    """A dump line of an `arffornia:machine` recipe. ins: (key, count[, role]); a key starting with # is a tag."""
    j = {"type": "arffornia:machine", "machine": machine_id,
         "ingredients": [{"ingredient": {"tag": k[1:]} if k.startswith("#") else {"item": k}, "count": c,
                          **({"role": rest[0]} if rest else {})} for k, c, *rest in ins],
         "results": [{"id": k, "count": c, **({"chance": chance} if chance else {})} for k, c in outs],
         "time": time, "energy": energy}
    if fluids:
        j["fluid_ingredients"] = [{"fluid": k, "amount": a, **({"role": rest[0]} if rest else {})} for k, a, *rest in fluids]
    if process:
        j["process"] = process
    if drive:
        j["drive"] = drive
    if route:
        j["route"] = route
    return {"id": rid, "type": "arffornia:machine", "serializer": "arffornia:machine", "ingredients": [], "result": None,
            "json": j}


def craft(rid, ins, out, count=1, route=None):
    j = {"type": "minecraft:crafting_shapeless", "ingredients": [{"item": i} for i in ins], "result": {"id": out, "count": count}}
    if route:
        j["route"] = route
    return {"id": rid, "type": "minecraft:crafting", "serializer": "minecraft:crafting_shapeless",
            "ingredients": [[i] for i in ins], "result": {"item": out, "count": count}, "json": j}


def alternative(base, gain=None, why="better_material"):
    return {"kind": "alternative", "base": base, **({"gain": gain} if gain is not None else {}), **({"why": why} if why else {})}


CONTROLLERS = [craft(CONTROLLER, ["minecraft:iron_ingot"], CONTROLLER)]
BASE_PART = machine("arffornia:assembler/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)], process="joining")


def compact(lines, tags=None, items=(), catalogue=None):
    """Writes a dump of `lines` and compacts it, every item the lines name in items.jsonl."""
    temporary = tempfile.TemporaryDirectory()
    directory = pathlib.Path(temporary.name)
    found = set(items)

    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ("item", "id") and isinstance(v, str) and ":" in v and "/" not in v:
                    found.add(v)
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    for line in lines:
        walk(line["json"])
    for members in (tags or {}).values():
        found.update(members)
    (directory / "tags.json").write_text(json.dumps(tags or {}))
    (directory / "items.jsonl").write_text("\n".join(json.dumps({"id": i, "name_key": "item." + i}) for i in sorted(found)))
    (directory / "recipes.jsonl").write_text("\n".join(json.dumps(r) for r in lines))
    try:
        return rg.compact(directory, catalogue=catalogue)
    finally:
        temporary.cleanup()


def analyse(lines, model=None, mod_tags=None, catalogue=None, tags=None, items=()):
    return alt.analyse(compact(CONTROLLERS + lines, tags, items, catalogue), model, mod_tags, catalogue)


def codes(report, subject=None):
    return [f["code"] for f in report["findings"] if subject is None or f["subject"] == subject]


def model_of(milestones, mods, stages=3, modules=None):
    """milestones: (key, stage, delivered items, unlocked items). mods: graph key -> mod id. An unlock wraps the dump
    recipe of the same id as its item, so that recipe opens with the milestone."""
    return {
        "schema_version": 1, "version": 0, "status": "draft", "source": "fixture",
        "stages": [{"number": n, "name": {"en": f"Stage {n}"}, "threshold": 0.5, "module": (modules or {}).get(n, [])}
                   for n in range(1, stages + 1)],
        "graphs": [{"key": g, "name": {"en": g}, "mod_id": mod, "branch": "tech"} for g, mod in sorted(mods.items())],
        "milestones": [{"key": key, "graph": key.split("/")[0], "stage": stage, "title": {"en": key}, "requires": [],
                        "source": "tool",
                        "validation": {"type": "deliver", "items": [{"item": i, "count": c} for i, c in delivered]}
                        if delivered else None,
                        "unlocks": [{"item": u, "recipes_to_ban": [], "recipe": None, "gate_mode": "crafting",
                                     "recipes": [{"id": u, "body": {"type": "arffornia:staged", "gate": f"arffornia:milestone/{key}"}}]}
                                    for u in unlocks]}
                       for key, stage, delivered, unlocks in milestones],
    }


class FixtureTest(unittest.TestCase):
    """The examples E1 to E7 of spec 029 on the shipped recipes and a small dump extract."""

    @classmethod
    def setUpClass(cls):
        cls.graph = rg.compact(FIXTURE)
        cls.report = alt.analyse(cls.graph)

    def test_gains_of_the_spec_examples_match_their_computed_values(self):
        # Arrange
        expected = {"arffornia:smelter/crucible_steel_coke": 1.20, "arffornia:assembler/thermopile_constantan": 1.50,
                    "arffornia:assembler/crystal_detector_certus": 1.36, "arffornia:assembler/waxed_wire_magebloom": 1.20,
                    "arffornia:smelter/wood_tar_bark": 1.29, "arffornia:assembler/steel_gear_quenched": 1.72,
                    "arffornia:assembler/polymer_plate_canvas": 1.17, "arffornia:assembler/polymer_plate_plastic": 1.40}

        # Act
        gains = {a["recipe"]: a["gain"] for a in self.report["alternatives"]}

        # Assert
        self.assertEqual(expected.keys(), gains.keys())
        for rid, gain in expected.items():
            self.assertAlmostEqual(gain, gains[rid], delta=0.01, msg=rid)

    def test_every_retuned_example_sits_in_its_gain_band(self):
        # Act
        found = [f for f in self.report["findings"] if f["code"] in ("alt_gain_band", "alt_gain_tier", "alt_gain_mismatch")]

        # Assert
        self.assertEqual([], found)

    def test_the_fixture_has_no_error(self):
        # Assert
        self.assertEqual(0, self.report["summary"]["error"], [f for f in self.report["findings"] if f["severity"] == "error"])

    def test_the_quenched_gear_counts_rotation_and_plant_oil_as_two_currencies(self):
        # Act
        row = next(a for a in self.report["alternatives"] if a["recipe"] == "arffornia:assembler/steel_gear_quenched")

        # Assert
        self.assertEqual(["drive:rotation@64", "tag:#c:plantoil"], row["extra_currencies"])

    def test_the_shipped_e2_and_e3_fail_their_band(self):
        # Arrange
        shipped = {json.loads(line)["id"]: json.loads(line) for line in SPEC_028.read_text().splitlines() if line.strip()}
        lines = [json.loads(line) for line in (FIXTURE / "recipes.jsonl").read_text().splitlines()]
        bases = {"arffornia:assembler/thermopile_constantan": "arffornia:assembler/thermopile",
                 "arffornia:assembler/crystal_detector_certus": "arffornia:assembler/crystal_detector"}
        for i, line in enumerate(lines):
            if line["id"] in bases:
                old = copy.deepcopy(shipped[line["id"]])
                old["json"]["route"] = alternative(bases[line["id"]], why="skip_step" if "certus" in line["id"] else "better_material")
                lines[i] = old
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = pathlib.Path(directory.name)
        for name in ("items.jsonl", "tags.json", "summary.json"):
            (path / name).write_text((FIXTURE / name).read_text())
        (path / "recipes.jsonl").write_text("\n".join(json.dumps(r) for r in lines))

        # Act
        report = alt.analyse(rg.compact(path))

        # Assert
        self.assertEqual((["alt_gain_tier"], ["alt_gain_band"]),
                         ([c for c in codes(report, "arffornia:assembler/thermopile_constantan") if c.startswith("alt_gain_")
                           and c != "alt_gain_mismatch"],
                          [c for c in codes(report, "arffornia:assembler/crystal_detector_certus") if c.startswith("alt_gain_")
                           and c != "alt_gain_mismatch"]))


class PackOverlayTest(unittest.TestCase):
    def test_the_pack_overlay_is_the_alternatives_of_the_fixture_and_the_polymer_plate_base(self):
        # Arrange
        rows = [json.loads(line) for line in (FIXTURE / "recipes.jsonl").read_text(encoding="utf-8").splitlines()]
        expected = [r for r in rows if r["json"].get("route", {}).get("kind") == "alternative"
                    or r["id"] == "arffornia:assembler/polymer_plate"]

        # Act
        overlay = [json.loads(line) for line in (FIXTURE / "pack-overlay.jsonl").read_text(encoding="utf-8").splitlines()]

        # Assert
        self.assertEqual(expected, overlay)


class RawCostTest(unittest.TestCase):
    def costs(self, lines, tags=None, **kwargs):
        book = alt.Book(compact(lines, tags))
        return alt.Costs(book, **kwargs)

    def test_credits_a_byproduct_at_the_price_of_its_other_recipe(self):
        # Arrange
        lines = [machine("arffornia:smelter/tar", [("minecraft:oak_log", 4)], [("minecraft:charcoal", 1)], machine_id="arffornia:smelter"),
                 {"id": "minecraft:charcoal", "type": "minecraft:smelting", "serializer": "minecraft:smelting", "ingredients": [],
                  "result": None, "json": {"type": "minecraft:smelting", "ingredient": {"item": "minecraft:oak_log"},
                                           "result": {"id": "minecraft:charcoal", "count": 1}}}]
        lines[0]["json"]["fluid_results"] = [{"fluid": "arffornia:wood_tar", "amount": 250}]

        # Act
        value = self.costs(lines).of("arffornia:wood_tar")

        # Assert
        self.assertAlmostEqual(3 / 250, value)

    def test_prices_an_item_made_only_as_a_byproduct_at_the_floor(self):
        # Arrange
        cut = {"id": "fd:cut", "type": "fd:cutting", "serializer": "fd:cutting", "ingredients": [], "result": None,
               "json": {"type": "fd:cutting", "ingredients": [{"item": "minecraft:oak_log"}],
                        "result": [{"item": {"id": "minecraft:stripped_oak_log", "count": 1}}, {"item": {"id": "fd:bark", "count": 1}}]}}

        # Act
        value = self.costs([cut]).of("fd:bark")

        # Assert
        self.assertEqual(alt.BYPRODUCT_FLOOR, value)

    def test_leaves_multiplier_recipes_out_unless_asked(self):
        # Arrange
        tags = {"c:raw_materials/tin": ["mod:raw_tin"], "c:dusts/tin": ["mod:tin_dust"]}
        doubling = machine("mod:crush", [("mod:raw_tin", 1)], [("mod:tin_dust", 2)], machine_id="mod:crusher")
        smelt = craft("mod:dust_from_rock", ["mod:rock", "mod:rock"], "mod:tin_dust")

        # Act
        primary = self.costs([doubling, smelt], tags).of("mod:tin_dust")
        cheap = self.costs([doubling, smelt], tags, multipliers=True).of("mod:tin_dust")

        # Assert
        self.assertEqual((2.0, 0.5), (primary, cheap))

    def test_prices_a_tag_at_its_cheapest_filler(self):
        # Arrange
        tags = {"c:ingots/x": ["mod:cheap", "mod:dear"]}
        lines = [craft("mod:dear", ["mod:a", "mod:b", "mod:c"], "mod:dear"), craft("mod:cheap", ["mod:a"], "mod:cheap"),
                 machine("arffornia:assembler/p", [("#c:ingots/x", 2)], [("arffornia:p", 1)])]

        # Act
        value = self.costs(lines, tags).of("arffornia:p")

        # Assert
        self.assertEqual(2.0, value)

    def test_counts_an_item_on_a_cycle_as_raw(self):
        # Arrange
        lines = [craft("mod:block", ["mod:ingot"] * 9, "mod:block"), craft("mod:ingot", ["mod:block"], "mod:ingot", 9)]

        # Act
        value = self.costs(lines).of("mod:block")

        # Assert: the walk cuts at the block itself, which counts as raw.
        self.assertAlmostEqual(1.0, value)


class AlternativeLintTest(unittest.TestCase):
    """One failing and one passing case per lint of spec 029 part a, and the part b lints implemented."""

    def assert_lint(self, code, failing, passing, subject, **kwargs):
        self.assertIn(code, codes(analyse(failing, **kwargs), subject))
        self.assertNotIn(code, codes(analyse(passing, **kwargs), subject))

    def test_alt_handcraft_flags_an_alternative_made_by_hand(self):
        failing = [BASE_PART, craft("arffornia:part_hand", ["minecraft:iron_ingot"] * 3, "arffornia:part",
                                    route=alternative("arffornia:assembler/part", 1.33))]
        passing = [BASE_PART, machine("arffornia:assembler/part_hand", [("minecraft:iron_ingot", 3)], [("arffornia:part", 1)],
                                      route=alternative("arffornia:assembler/part", 1.33))]
        self.assertIn("alt_handcraft", codes(analyse(failing), "arffornia:part_hand"))
        self.assertNotIn("alt_handcraft", codes(analyse(passing)))

    def test_alt_only_route_flags_an_alternative_whose_base_is_missing(self):
        failing = [machine("arffornia:assembler/part_alt", [("othermod:thing", 1, "structure")], [("arffornia:part", 1)],
                           route=alternative("arffornia:assembler/part", 2.0))]
        passing = [BASE_PART] + failing
        self.assert_lint("alt_only_route", failing, passing, "arffornia:assembler/part_alt")

    def test_alt_why_missing_flags_an_alternative_without_why_or_role(self):
        failing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 3)], [("arffornia:part", 1)],
                                      route=alternative("arffornia:assembler/part", 1.33, why=None))]
        passing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 3, "structure")], [("arffornia:part", 1)],
                                      route=alternative("arffornia:assembler/part", 1.33))]
        self.assert_lint("alt_why_missing", failing, passing, "arffornia:assembler/part_alt")

    def gained(self, count, authored=None, why="better_material", extra=()):
        ins = [("othermod:thing", count, "structure")] + [(x, 1, "structure") for x in extra]
        return [BASE_PART, machine("arffornia:assembler/part_alt", ins, [("arffornia:part", 1)],
                                   route=alternative("arffornia:assembler/part", authored, why))]

    def test_alt_gain_band_flags_a_gain_above_the_cap(self):
        self.assert_lint("alt_gain_band", self.gained(1, 4.0), self.gained(3, 1.33), "arffornia:assembler/part_alt")

    def test_alt_gain_tier_flags_a_gain_outside_the_one_currency_band(self):
        self.assert_lint("alt_gain_tier", self.gained(2, 2.0), self.gained(3, 1.33), "arffornia:assembler/part_alt")

    def test_alt_gain_tier_reads_two_currencies_as_the_upper_band(self):
        report = analyse(self.gained(1, 2.0, extra=("thirdmod:bit",)))
        self.assertNotIn("alt_gain_tier", codes(report, "arffornia:assembler/part_alt"))

    def test_alt_gain_mismatch_flags_an_authored_gain_far_from_the_computed_one(self):
        self.assert_lint("alt_gain_mismatch", self.gained(3, 1.5), self.gained(3, 1.33), "arffornia:assembler/part_alt")

    def test_alt_cheap_filler_flags_a_gain_above_the_cap_with_a_duplicator(self):
        tags = {"c:ores/tin": ["othermod:tin_ore"], "c:dusts/tin": ["othermod:thing"]}
        dup = machine("othermod:crush", [("othermod:tin_ore", 1)], [("othermod:thing", 8)], machine_id="othermod:crusher")
        failing = self.gained(2, 2.0) + [dup]
        passing = self.gained(2, 2.0)
        self.assert_lint("alt_cheap_filler", failing, passing, "arffornia:assembler/part_alt", tags=tags)

    def test_alt_speed_flags_more_output_in_the_same_time(self):
        failing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 6, "structure")], [("arffornia:part", 2)],
                                      route=alternative("arffornia:assembler/part", 1.33))]
        passing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 6, "structure")], [("arffornia:part", 2)],
                                      time=400, energy=4000, route=alternative("arffornia:assembler/part", 1.33))]
        self.assert_lint("alt_speed", failing, passing, "arffornia:assembler/part_alt")

    def test_alt_random_output_flags_a_chance_output(self):
        failing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 1, "structure")], [("arffornia:part", 4)],
                                      time=800, energy=8000, chance=0.5, route=alternative("arffornia:assembler/part", 2.0))]
        passing = self.gained(3, 1.33)
        self.assert_lint("alt_random_output", failing, passing, "arffornia:assembler/part_alt")

    def test_alt_same_currency_flags_an_alternative_spending_the_base_inputs(self):
        failing = [BASE_PART, machine("arffornia:assembler/part_alt", [("minecraft:iron_ingot", 3)], [("arffornia:part", 1)],
                                      route=alternative("arffornia:assembler/part", 1.33))]
        self.assert_lint("alt_same_currency", failing, self.gained(3, 1.33), "arffornia:assembler/part_alt")

    def chain(self, levels, extra=True):
        """Each level: a base of 4 of the level below, an alternative of 2 (plus one mod item with `extra`)."""
        lines = []
        for n in range(1, levels + 1):
            prev = "minecraft:iron_ingot" if n == 1 else f"arffornia:part{n - 1}"
            lines.append(machine(f"arffornia:assembler/part{n}", [(prev, 4)], [(f"arffornia:part{n}", 1)]))
            lines.append(machine(f"arffornia:assembler/part{n}_alt", [(prev, 2)] + ([(f"mod{n}:x", 1, "structure")] if extra else []),
                                 [(f"arffornia:part{n}", 1)], route=alternative(f"arffornia:assembler/part{n}", None)))
        return lines

    def test_alt_chain_gain_warns_above_3_and_errs_above_4(self):
        warning = analyse(self.chain(2, extra=False))
        error = analyse(self.chain(3))
        passing = analyse(self.chain(1))
        def severities(report, subject):
            return [f["severity"] for f in report["findings"] if f["code"] == "alt_chain_gain" and f["subject"] == subject]

        self.assertEqual((["warning"], ["error"], []),
                         (severities(warning, "arffornia:part2"), severities(error, "arffornia:part3"),
                          severities(passing, "arffornia:part1")))

    @unittest.skipIf(scipy is None, "scipy not installed")
    def test_alt_loop_flags_an_alternative_that_duplicates_through_a_cycle(self):
        back = craft("othermod:thing", ["arffornia:part"], "othermod:thing")
        failing = [BASE_PART, back, machine("arffornia:assembler/part_alt", [("othermod:thing", 1, "structure")], [("arffornia:part", 2)],
                                            time=400, energy=4000, route=alternative("arffornia:assembler/part", 2.0))]
        passing = [BASE_PART, back, machine("arffornia:assembler/part_alt", [("othermod:thing", 1, "structure")], [("arffornia:part", 1)],
                                            route=alternative("arffornia:assembler/part", 2.0))]
        self.assert_lint("alt_loop", failing, passing, "arffornia:assembler/part_alt")

    @unittest.skipIf(scipy is None, "scipy not installed")
    def test_alt_loop_flags_a_duplication_through_any_member_of_a_tag(self):
        back = craft("othermod:thing", ["arffornia:part"], "othermod:thing")
        other = craft("othermod:aaa", ["arffornia:part"] * 9, "othermod:aaa")
        alternative_part = machine("arffornia:assembler/part_alt", [("#c:x", 1, "structure")], [("arffornia:part", 2)],
                                   time=400, energy=4000, route=alternative("arffornia:assembler/part", 2.0))
        for members in (["othermod:aaa", "othermod:thing"], ["othermod:thing", "othermod:aaa"]):
            with self.subTest(members=members):
                report = analyse([BASE_PART, back, other, alternative_part], tags={"c:x": members})
                self.assertIn("alt_loop", codes(report, "arffornia:assembler/part_alt"))

    @unittest.skipIf(scipy is None, "scipy not installed")
    def test_alt_loop_passes_the_real_logs_charcoal_and_wood_tar_recipes(self):
        report = alt.analyse(rg.compact(FIXTURE))
        self.assertNotIn("alt_loop", codes(report))

    def test_machine_process_mismatch_flags_a_station_the_machine_lacks(self):
        failing = [machine("arffornia:assembler/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)], process="engraving")]
        self.assert_lint("machine_process_mismatch", failing, [BASE_PART], "arffornia:assembler/part")

    def test_base_needs_drive_flags_a_base_that_asks_for_rotation(self):
        failing = [machine("arffornia:assembler/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)], drive={"type": "rotation"})]
        passing = [machine("arffornia:assembler/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)], drive={"type": "firebox"})]
        self.assert_lint("base_needs_drive", failing, passing, "arffornia:assembler/part")

    def test_machine_unmapped_flags_a_machine_missing_from_the_catalogue(self):
        failing = [machine("arffornia:hammer/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)], machine_id="arffornia:hammer")]
        self.assert_lint("machine_unmapped", failing, [BASE_PART], "arffornia:hammer")

    def test_machine_forces_mod_flags_a_machine_with_no_neutral_drive(self):
        catalogue = rg.load_catalogue()
        forcing = copy.deepcopy(catalogue)
        forcing["machines"]["arffornia:assembler"]["drives"] = ["rotation"]
        self.assertIn("machine_forces_mod", codes(analyse([BASE_PART], catalogue=forcing), ASSEMBLER))
        self.assertNotIn("machine_forces_mod", codes(analyse([BASE_PART], catalogue=catalogue), ASSEMBLER))

    def test_fe_is_neutral_only_at_stages_after_the_one_that_reaches_two_fe_mods(self):
        cases = [("same stage", 1, 1, False), ("next stage", 2, 1, True), ("no fe stage", 3, None, False),
                 ("no machine stage", None, 1, False)]
        for name, stage, fe_stage, expected in cases:
            with self.subTest(name):
                self.assertEqual(alt.fe_neutral_at(stage, fe_stage), expected)

    def machine_codes(self, drives, opens_at, fe_stage, controllers=CONTROLLERS):
        catalogue = {"machines": {ASSEMBLER: {"controller": CONTROLLER, "processes": ["joining"], "stage": None,
                                              "drives": drives}}}
        graph = compact(controllers + [BASE_PART], catalogue=catalogue)
        ctx = alt.Context(graph, {"milestones": []}, None, catalogue)
        opens = {} if opens_at is None else {"arffornia:assembler/part": opens_at}
        return [f["code"] for f in alt.machine_findings(ctx, alt.Book(graph), fe_stage, True, opens)]

    def test_machine_forces_mod_uses_the_stage_where_the_machine_recipes_open(self):
        cases = [("fe only, opens at the fe stage", ["fe"], 1, 1, ["machine_forces_mod"]),
                 ("fe only, opens after the fe stage", ["fe"], 2, 1, []),
                 ("fe and rotation, opens at the fe stage", ["fe", "rotation"], 1, 1, ["machine_forces_mod"]),
                 ("fe and rotation, opens after the fe stage", ["fe", "rotation"], 2, 1, []),
                 ("rotation only", ["rotation"], 3, 1, ["machine_forces_mod"]),
                 ("passive structure", [], 1, 1, []),
                 ("fe only, no recipe stage and no catalogue stage", ["fe"], None, 1, ["machine_stage_unset"])]
        for name, drives, opens_at, fe_stage, expected in cases:
            with self.subTest(name):
                self.assertEqual(self.machine_codes(drives, opens_at, fe_stage), expected)

    def test_machine_unmapped_flags_a_catalogue_controller_missing_from_the_full_pack(self):
        self.assertEqual(self.machine_codes(["firebox"], 1, 1, controllers=[]), ["machine_unmapped"])

    def test_machine_forces_mod_flags_a_controller_not_makeable_by_its_catalogue_stage(self):
        # Arrange
        catalogue = {"machines": {ASSEMBLER: {"controller": CONTROLLER, "processes": ["joining"], "stage": 1, "drives": ["firebox"]}}}
        lines = [craft("othermod:gear", ["minecraft:iron_ingot"], "othermod:gear"), craft(CONTROLLER, ["othermod:gear"], CONTROLLER), BASE_PART]
        graph = compact(lines, catalogue=catalogue)

        # Act
        found = [[f["code"] for f in alt.analyse(graph, model_of([("m/a", stage, [("minecraft:iron_ingot", 1)], ["othermod:gear"])],
                                                                  {"m": "othermod"}), None, catalogue)["findings"]
                  if f["code"] == "machine_forces_mod"] for stage in (3, 1)]

        # Assert
        self.assertEqual([["machine_forces_mod"], []], found)

    def test_decided_input_unknown_flags_an_id_the_full_pack_lacks(self):
        # Arrange
        catalogue = {"machines": {}, "decided_inputs": [
            {"item": "arffornia:part", "inputs": ["minecraft:iron_ingot", "#c:filled", "othermod:nope", "#c:nope"], "decision": "test"}]}
        graph = compact([BASE_PART], tags={"c:filled": ["minecraft:iron_ingot"]}, catalogue=catalogue)

        # Act
        found = alt.decided_input_findings(alt.Context(graph, None, None, catalogue), alt.Book(graph))

        # Assert
        self.assertEqual(["othermod:nope", "#c:nope"], [f["message"].split()[2] for f in found])

    def test_ingredient_role_mismatch_flags_a_role_the_source_mod_cannot_fill(self):
        mod_tags = {"categories": {"magic": {"tags": ["magic"]}, "storage": {"tags": ["storage"]}},
                    "mods": {"othermod": ["magic"]}}
        failing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 3, "storage")], [("arffornia:part", 1)],
                                      route=alternative("arffornia:assembler/part", 1.33))]
        passing = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 3, "binding")], [("arffornia:part", 1)],
                                      route=alternative("arffornia:assembler/part", 1.33))]
        self.assert_lint("ingredient_role_mismatch", failing, passing, "arffornia:assembler/part_alt", mod_tags=mod_tags)

    def test_alt_crowded_flags_more_than_three_alternatives(self):
        lines = [BASE_PART] + [machine(f"arffornia:assembler/part_{n}", [(f"mod{n}:thing", 3, "structure")], [("arffornia:part", 1)],
                                       route=alternative("arffornia:assembler/part", 1.33)) for n in range(4)]
        self.assert_lint("alt_crowded", lines, lines[:4], "arffornia:part")


class StagedLintTest(unittest.TestCase):
    """The lints that need a progression model: opening stages, open mods and breadth."""

    def test_base_forces_mod_unless_the_input_is_decided(self):
        # Arrange
        base = machine("arffornia:assembler/part", [("othermod:thing", 4)], [("arffornia:part", 1)])
        model = model_of([("m/a", 1, [("arffornia:part", 1)], []), ("other/b", 3, [("othermod:thing", 1)], [])],
                         {"m": "mod", "other": "othermod"})
        decided = copy.deepcopy(rg.load_catalogue())
        decided["decided_inputs"].append({"item": "arffornia:part", "inputs": ["othermod:thing"], "decision": "test"})

        # Act
        failing = analyse([base], model)
        passing = analyse([base], model, catalogue=decided)

        # Assert
        self.assertEqual((True, False), ("base_forces_mod" in codes(failing), "base_forces_mod" in codes(passing)))

    def test_alt_earlier_than_base_flags_an_alternative_opening_first(self):
        # Arrange: the base needs an item the stage 2 milestone unlocks; the alternative opens at stage 1.
        base = machine("arffornia:assembler/part", [("othermod:gated", 1)], [("arffornia:part", 1)])
        early = machine("arffornia:assembler/part_alt", [("minecraft:iron_ingot", 1), ("thirdmod:x", 1, "structure")],
                        [("arffornia:part", 1)], route=alternative("arffornia:assembler/part", 1.0, "skip_step"))
        gate = craft("othermod:gated", ["minecraft:iron_ingot"], "othermod:gated")
        model = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], []), ("other/b", 2, [("minecraft:iron_ingot", 1)], ["othermod:gated"])],
                         {"m": "mod", "other": "othermod"})

        # Act
        report = analyse([base, early, gate], model)

        # Assert
        self.assertEqual(({"arffornia:assembler/part": 2, "arffornia:assembler/part_alt": 1}, True),
                         ({k: v for k, v in report["opening_stages"].items() if k.startswith("arffornia:assembler/part")},
                          "alt_earlier_than_base" in codes(report, "arffornia:assembler/part_alt")))

    def breadth(self, alt_count):
        lines = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", alt_count, "structure")], [("arffornia:part", 1)],
                                    route=alternative("arffornia:assembler/part", None))]
        model = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], []), ("m/b", 2, [("arffornia:part", 10)], [])], {"m": "mod"})
        return analyse(lines, model)

    def test_breadth_reward_band_flags_a_saving_above_40_percent(self):
        # Act
        wide = self.breadth(2)
        fair = self.breadth(3)

        # Assert
        self.assertEqual((True, False), ("breadth_reward_band" in codes(wide, "stage 2"), "breadth_reward_band" in codes(fair, "stage 2")))

    def test_breadth_stage_share_flags_a_stage_saving_below_5_percent(self):
        # Arrange: stage 2 also asks for a lot of iron that no alternative makes cheaper.
        lines = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 3, "structure")], [("arffornia:part", 1)],
                                    route=alternative("arffornia:assembler/part", 1.33))]
        diluted = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], []),
                            ("m/b", 2, [("arffornia:part", 1), ("minecraft:iron_ingot", 100)], [])], {"m": "mod"})
        focused = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], []), ("m/b", 2, [("arffornia:part", 10)], [])], {"m": "mod"})

        # Act
        failing, passing = analyse(lines, diluted), analyse(lines, focused)

        # Assert
        self.assertEqual((True, False), ("breadth_stage_share" in codes(failing, "stage 2"), "breadth_stage_share" in codes(passing, "stage 2")))

    def test_reports_the_first_milestone_that_opens_an_alternative(self):
        # Arrange
        lines = [BASE_PART, craft("othermod:thing", ["minecraft:iron_ingot"], "othermod:thing"),
                 machine("arffornia:assembler/part_alt", [("othermod:thing", 3, "structure")], [("arffornia:part", 1)],
                         route=alternative("arffornia:assembler/part", 1.33))]
        model = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], []), ("other/b", 2, [("minecraft:iron_ingot", 1)], ["othermod:thing"])],
                         {"m": "mod", "other": "othermod"})

        # Act
        report = analyse(lines, model)

        # Assert
        row = next(a for a in report["alternatives"] if a["recipe"] == "arffornia:assembler/part_alt")
        self.assertEqual((2, "other/b"), (row["opens"], row["first_milestone"]))

    def test_the_first_milestone_is_the_earliest_that_works_not_the_first_by_name(self):
        for part, expected in (("othermod:thing", "z/opens"), ("minecraft:iron_ingot", None)):
            with self.subTest(part):
                # Arrange: `a/after` sorts first but requires `z/opens`.
                lines = [BASE_PART, craft("othermod:thing", ["minecraft:iron_ingot"], "othermod:thing"),
                         machine("arffornia:assembler/part_alt", [(part, 3, "structure")], [("arffornia:part", 1)],
                                 route=alternative("arffornia:assembler/part", 1.33))]
                model = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], []), ("z/opens", 2, [("minecraft:iron_ingot", 1)], ["othermod:thing"]),
                                  ("a/after", 2, [("minecraft:iron_ingot", 1)], [])], {"m": "mod", "z": "othermod", "a": "mod"})
                next(m for m in model["milestones"] if m["key"] == "a/after")["requires"] = ["z/opens"]

                # Act
                report = analyse(lines, model)

                # Assert
                row = next(a for a in report["alternatives"] if a["recipe"] == "arffornia:assembler/part_alt")
                self.assertEqual(expected, row["first_milestone"])

    def test_alt_never_runs_flags_an_alternative_no_stage_makes_possible(self):
        # Arrange
        lines = [BASE_PART, craft("othermod:a", ["othermod:b"], "othermod:a"), craft("othermod:b", ["othermod:a"], "othermod:b"),
                 machine("arffornia:assembler/part_alt", [("othermod:a", 3, "structure")], [("arffornia:part", 1)],
                         route=alternative("arffornia:assembler/part", 1.33))]
        model = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], [])], {"m": "mod"})

        # Act
        report = analyse(lines, model)

        # Assert
        self.assertIn("alt_never_runs", codes(report, "arffornia:assembler/part_alt"))


class BaseOnlyPassTest(unittest.TestCase):
    def build(self, lines, deliver):
        graph = compact(CONTROLLERS + lines)
        model = model_of([("m/a", 1, [(deliver, 1)], [])], {"m": "mod"}, stages=1)
        return pc.build(model, graph)

    def test_a_milestone_reachable_only_through_an_alternative_is_alt_only_route(self):
        # Arrange: the base needs an item nothing makes; the alternative does not.
        lines = [machine("arffornia:assembler/part", [("mod:never", 1)], [("arffornia:part", 1)]),
                 craft("mod:never", ["mod:never_source"], "mod:never"),
                 craft("mod:never_source", ["mod:never"], "mod:never_source"),
                 machine("arffornia:assembler/part_alt", [("minecraft:iron_ingot", 2), ("othermod:thing", 1, "structure")],
                         [("arffornia:part", 1)], route=alternative("arffornia:assembler/part", 2.0))]

        # Act
        doc = self.build(lines, "arffornia:part")

        # Assert
        self.assertIn("alt_only_route", [f["code"] for f in doc["milestones"]["m/a"]["findings"]])

    PART_ONLY_BY_ALTERNATIVE = [
        machine("arffornia:assembler/part", [("mod:late", 1)], [("arffornia:part", 1)]),
        craft("mod:late", ["minecraft:iron_ingot"], "mod:late"),
        machine("arffornia:assembler/part_alt", [("minecraft:iron_ingot", 2), ("othermod:thing", 1, "structure")],
                [("arffornia:part", 1)], route=alternative("arffornia:assembler/part", 2.0))]

    def alt_only_findings(self, milestones):
        doc = pc.build(model_of(milestones, {"m": "mod"}), compact(CONTROLLERS + self.PART_ONLY_BY_ALTERNATIVE + [
            craft("mod:gadget", ["arffornia:part"], "mod:gadget")]))
        return {key: [f["code"] for f in m["findings"] if f["code"] == "alt_only_route"] for key, m in doc["milestones"].items()}

    def test_a_milestone_that_needs_a_missing_link_without_alternatives_is_alt_only_route(self):
        # Arrange: the base needs mod:late, which m/a unlocks and m/b does not require.
        milestones = [("m/a", 1, [("minecraft:iron_ingot", 1)], ["mod:late"]), ("m/b", 1, [("arffornia:part", 1)], [])]

        # Act
        found = self.alt_only_findings(milestones)

        # Assert
        self.assertEqual({"m/a": [], "m/b": ["alt_only_route"]}, found)

    def test_an_unlock_usable_only_through_an_alternative_is_alt_only_route(self):
        # Arrange: mod:gadget needs the part; without the alternative it waits for m/late at stage 2.
        milestones = [("m/a", 1, [("minecraft:iron_ingot", 1)], ["mod:gadget"]), ("m/late", 2, [("minecraft:iron_ingot", 1)], ["mod:late"])]

        # Act
        found = self.alt_only_findings(milestones)

        # Assert
        self.assertEqual({"m/a": ["alt_only_route"], "m/late": []}, found)

    def test_an_unlock_late_with_alternatives_and_never_made_without_is_alt_only_route(self):
        # Arrange: othermod:thing comes with m/late, so mod:gadget is late with the alternative and never made without it.
        lines = CONTROLLERS + [
            machine("arffornia:assembler/part", [("mod:never", 1)], [("arffornia:part", 1)]),
            craft("mod:never", ["mod:never_source"], "mod:never"), craft("mod:never_source", ["mod:never"], "mod:never_source"),
            craft("othermod:thing", ["minecraft:iron_ingot"], "othermod:thing"),
            machine("arffornia:assembler/part_alt", [("othermod:thing", 1, "structure")], [("arffornia:part", 1)],
                    route=alternative("arffornia:assembler/part", 2.0)),
            craft("mod:gadget", ["arffornia:part"], "mod:gadget")]
        model = model_of([("m/a", 1, [("minecraft:iron_ingot", 1)], ["mod:gadget"]),
                          ("m/late", 2, [("minecraft:iron_ingot", 1)], ["othermod:thing"])], {"m": "mod"})

        # Act
        found = [f["code"] for f in pc.build(model, compact(lines))["milestones"]["m/a"]["findings"]]

        # Assert
        self.assertIn("alt_only_route", found)

    def test_a_milestone_the_base_reaches_passes_the_base_only_pass(self):
        # Arrange
        lines = [BASE_PART, machine("arffornia:assembler/part_alt", [("othermod:thing", 3, "structure")], [("arffornia:part", 1)],
                                    route=alternative("arffornia:assembler/part", 1.33))]

        # Act
        doc = self.build(lines, "arffornia:part")

        # Assert
        self.assertNotIn("alt_only_route", [f["code"] for f in doc["milestones"]["m/a"]["findings"]])


class MachineMappingTest(unittest.TestCase):
    """Spec 029 a1 and a2 in the recipe graph: catalogue machines, drive pseudo-items, machine stages."""

    def test_catalogue_keeps_the_seven_machine_types_copied_by_hand_from_mods_main(self):
        # Arrange
        types = {"smelter", "alloy_furnace", "assembler", "settling_tank", "tunnel_kiln", "particle_accelerator",
                 "accelerator_detector"}

        # Act
        machines = rg.load_catalogue()["machines"]

        # Assert
        self.assertEqual({f"arffornia:{t}" for t in types}, set(machines))

    def test_an_assembler_recipe_needs_the_assembler_controller(self):
        # Arrange
        g = compact(CONTROLLERS + [BASE_PART])

        # Act
        pack = rg.Pack(g, model_of([], {}))
        r = pack.recipe_ids.index("arffornia:assembler/part")

        # Assert
        self.assertIn((pack.index[(rg.ITEM, CONTROLLER)],), pack.slots[r])

    def test_each_stage_1_machine_recipe_needs_its_own_controller(self):
        controllers = {"assembler": "assembler_controller", "smelter": "smelter_controller", "alloy_furnace": "alloy_crucible"}
        for name, controller in controllers.items():
            with self.subTest(machine=name):
                # Arrange
                controller = f"arffornia:{controller}"
                g = compact([craft(controller, ["minecraft:iron_ingot"], controller),
                             machine(f"arffornia:{name}/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)],
                                     machine_id=f"arffornia:{name}")])

                # Act
                pack = rg.Pack(g, model_of([], {}))

                # Assert
                self.assertIn((pack.index[(rg.ITEM, controller)],), pack.slots[pack.recipe_ids.index(f"arffornia:{name}/part")])

    def test_a_smelter_recipe_yields_its_fluid_result_once_its_controller_is_made(self):
        # Arrange
        controller = "arffornia:smelter_controller"
        tar = machine("arffornia:smelter/wood_tar", [("minecraft:oak_log", 4)], [("minecraft:charcoal", 1)],
                      machine_id="arffornia:smelter")
        tar["json"]["fluid_results"] = [{"fluid": "arffornia:wood_tar", "amount": 250}]
        locked = craft(controller, ["arffornia:part"], controller)
        needs_itself = craft("arffornia:part", [controller], "arffornia:part")
        packs = [rg.Pack(compact(lines), model_of([], {})) for lines in (
            [tar, craft(controller, ["minecraft:iron_ingot"], controller)], [tar, locked, needs_itself])]

        # Act
        reachable = [bool(p.reach(frozenset())[p.index[(rg.FLUID, "arffornia:wood_tar")]]) for p in packs]

        # Assert
        self.assertEqual([True, False], reachable)

    def test_a_machine_missing_from_the_catalogue_is_unmapped(self):
        # Act
        g = compact([machine("arffornia:hammer/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)],
                             machine_id="arffornia:hammer")])

        # Assert
        self.assertEqual(["arffornia:hammer"], g["unmapped_machines"])

    def rotation_pack(self, with_large_cogwheel):
        lines = CONTROLLERS + [
            craft("create:shaft", ["minecraft:iron_ingot"], "create:shaft"),
            craft("create:cogwheel", ["create:shaft"], "create:cogwheel"),
            craft("create:water_wheel", ["create:shaft"], "create:water_wheel"),
            craft("arffornia:kinetic_input_port", ["create:shaft"], "arffornia:kinetic_input_port"),
            machine("arffornia:assembler/fast", [("minecraft:iron_ingot", 1)], [("arffornia:part", 1)],
                    drive={"type": "rotation", "min_rpm": 64})]
        if with_large_cogwheel:
            lines.append(craft("create:large_cogwheel", ["create:cogwheel"], "create:large_cogwheel"))
        return rg.Pack(compact(lines), model_of([], {}))

    def test_rotation_at_64_rpm_needs_the_cogwheel_and_the_large_cogwheel(self):
        # Act
        reachable = [self.rotation_pack(large) for large in (False, True)]

        # Assert
        part = [p.reach(frozenset())[p.index[(rg.ITEM, "arffornia:part")]] for p in reachable]
        self.assertEqual([0, 1], part)

    def test_a_machine_recipe_stage_holds_until_that_stage_is_open(self):
        # Arrange
        lines = CONTROLLERS + [machine("arffornia:assembler/part", [("minecraft:iron_ingot", 4)], [("arffornia:part", 1)])]
        lines[-1]["json"]["stage"] = "arffornia:stage/2"
        model = model_of([("m/a", 1, [("arffornia:part", 1)], []), ("m/b", 2, [("arffornia:part", 1)], [])], {"m": "mod"})

        # Act
        report = rg.check(compact(lines), model)

        # Assert
        self.assertEqual({"m/a": "unreachable", "m/b": "ok"}, {m["key"]: m["status"] for m in report["milestones"]})


class EmissionTest(unittest.TestCase):
    """The spec 029 snapshot fields of the generator (`--emit-029`)."""

    @classmethod
    def setUpClass(cls):
        import progression_gen as pg

        cls.graph = rg.compact(FIXTURE)
        cls.model = model_of([("create/a", 1, [("arffornia:thermopile", 2), ("arffornia:steel_gear", 1)], ["create:water_wheel"]),
                              ("ae2/b", 2, [("arffornia:crystal_detector", 1)], [])],
                             {"create": "create", "ae2": "ae2"})
        cls.model["graphs"] = [{**g, "tags": ["tech"] if g["key"] == "create" else ["storage"]} for g in cls.model["graphs"]]
        mod_tags = json.loads((pathlib.Path(__file__).resolve().parent.parent
                               / "docs/specs/017-progression-model/mod-tags.json").read_text())
        params = pg.Params(categories=mod_tags, catalogue=rg.load_catalogue(), emit_029=True)
        pg.cross_mod_fields(cls.model, cls.graph, params)

    def test_the_snapshot_with_the_new_fields_follows_the_schema(self):
        # Arrange
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        schema = json.loads((pathlib.Path(__file__).resolve().parent.parent
                             / "docs/specs/017-progression-model/progression-model.schema.json").read_text())

        # Act
        errors = [e.message for e in jsonschema.Draft202012Validator(schema).iter_errors(self.model)]

        # Assert
        self.assertEqual([], errors)

    def test_a_milestone_lists_the_machines_of_its_base_routes(self):
        # Act
        machines = next(m for m in self.model["milestones"] if m["key"] == "create/a").get("machines")

        # Assert: the thermopile needs the Assembler, its gunmetal the Alloy Furnace, the steel gear's steel the Smelter.
        self.assertEqual(["arffornia:alloy_furnace", "arffornia:assembler", "arffornia:smelter"], machines)

    def test_a_component_lists_its_base_first_then_its_alternatives(self):
        # Act
        routes = self.model["components"]["arffornia:thermopile"]["routes"]

        # Assert
        self.assertEqual([("arffornia:assembler/thermopile", "base"), ("arffornia:assembler/thermopile_constantan", "alternative")],
                         [(r["recipe"], r["kind"]) for r in routes])

    def test_an_alternative_carries_its_name_key_gain_and_why(self):
        # Act
        row = self.model["components"]["arffornia:thermopile"]["routes"][1]

        # Assert
        self.assertEqual(("arffornia.route.arffornia.assembler.thermopile_constantan", 1.5, "better_material"),
                         (row["name_key"], row["gain"], row["why"]))

    def test_a_drive_condition_reads_as_type_and_rpm(self):
        # Act
        quenched = next(r for r in self.model["components"]["arffornia:steel_gear"]["routes"] if r["kind"] == "alternative")

        # Assert
        self.assertEqual({"type": "rotation", "min_rpm": 64}, quenched["drive"])

    def test_machines_come_from_the_catalogue_with_what_they_make(self):
        # Act
        assembler = self.model["machines"]["arffornia:assembler"]

        # Assert
        self.assertEqual(("arffornia:assembler_controller", True),
                         (assembler["icon_item"], "arffornia:thermopile" in assembler["makes"]))

    def test_a_graph_gets_its_display_categories(self):
        # Act
        categories = {g["key"]: g.get("categories") for g in self.model["graphs"]}

        # Assert
        self.assertEqual({"ae2": ["storage"], "create": ["tech"]}, categories)


class DepthTest(unittest.TestCase):
    def test_a_component_costs_the_same_inside_another_component_as_on_its_own(self):
        # Arrange: the plate takes `mod:s0`, seven doubling steps above the ore.
        steps = [("minecraft:crafting", [f"mod:s{n + 1}", f"mod:s{n + 1}"], [f"mod:s{n}"], f"mod:s{n}") for n in range(6)]
        g = recipe_graph_of([("minecraft:crafting", ["mod:ore", "mod:ore"], ["mod:s6"], "mod:s6"), *steps,
                             ("minecraft:crafting", ["mod:s0"], ["arffornia:plate"], "arffornia:plate"),
                             ("minecraft:crafting", ["arffornia:plate"], ["mod:frame"], "mod:frame"),
                             ("minecraft:crafting", ["mod:frame"], ["arffornia:core"], "arffornia:core")])

        # Act: a new walk each time, so no price is remembered.
        alone, inside = (alt.Costs(alt.Book(g)).of(x) for x in ("arffornia:plate", "arffornia:core"))

        # Assert
        self.assertEqual((128.0, 128.0), (alone, inside))

    def test_a_price_does_not_depend_on_what_was_priced_before(self):
        # Arrange: ten doubling steps, so the walk from the top is cut and the one from the middle is not.
        steps = [("minecraft:crafting", [f"mod:s{n + 1}", f"mod:s{n + 1}"], [f"mod:s{n}"], f"mod:s{n}") for n in range(10)]
        book = alt.Book(recipe_graph_of(steps))
        fresh, warm = alt.Costs(book), alt.Costs(book)

        # Act
        for n in range(9, 0, -1):
            warm.of(f"mod:s{n}")

        # Assert
        self.assertEqual(fresh.of("mod:s0"), warm.of("mod:s0"))

    def test_two_components_that_need_each_other_cost_the_same_in_any_order(self):
        # Arrange
        g = recipe_graph_of([("test:x", ["arffornia:z", "mod:ore"], ["arffornia:x"], "x"), ("test:z", ["arffornia:x", "mod:gem"], ["arffornia:z"], "z")])
        book = alt.Book(g)
        x = book.item("arffornia:x")
        expected = {"arffornia:x": alt.Costs(book).of("arffornia:x"), "arffornia:z": alt.Costs(book).of("arffornia:z")}

        for order in (["arffornia:x", "arffornia:z"], ["arffornia:z", "arffornia:x"]):
            with self.subTest(order):
                # Act
                costs = alt.Costs(book)
                prices = {i: costs.of(i) for i in order}

                # Assert
                self.assertEqual(expected, prices)
                self.assertEqual(alt.Costs(book).recipe("x", x), costs.recipe("x", x))

    def test_a_component_made_with_essence_is_priced_by_its_recipe(self):
        # Arrange
        g = recipe_graph_of([("arffornia:assembler", ["mysticalagriculture:inferium_essence", "mod:ore", "mod:ore"], ["arffornia:mob_matrix"], "matrix")])
        g["routes"] = {"matrix": {"kind": "base", "results": [{"item": "arffornia:mob_matrix", "count": 1}], "inputs": []}}

        # Act
        price = alt.Costs(alt.Book(g)).of("arffornia:mob_matrix")

        # Assert
        self.assertEqual(3.0, price)


if __name__ == "__main__":
    unittest.main()
