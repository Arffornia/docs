import json
import math
import pathlib
import re
import tarfile
import tempfile
import unittest

import progression_check
import progression_gen as pg
import recipe_graph as rg

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = ROOT / "docs/specs/017-progression-model"
PAGE = ROOT / "docs/game-design/demo/index.md"
DUMP = ROOT / "scripts/fixtures/demo-2026-12-22/demo.tar.xz"
SLICE = SPEC / "slice-2026-12.json"
EARLY_ENDGAME = {"ae2:controller": 3, "create:steam_engine": 3, "ars_nouveau:archmage_spell_book": 4}


def full_id(item: str) -> str:
    return item if ":" in item else f"arffornia:{item}"


def order_of_the_page() -> list[dict]:
    """The common order as the demo journey page states it, the reference the generator must match."""
    rows, stage = [], 0
    section = PAGE.read_text(encoding="utf-8").split("## The common order", 1)[1].split("**Modules.**", 1)[0]
    for line in section.splitlines():
        heading = re.match(r"### Stage (\d+)", line)
        if heading:
            stage = int(heading.group(1))
        row = re.match(r"\| \*\*(.+?)\*\* `(.+?)` \|(.+?)\|(.+?)\|(.+?)\|", line)
        if row:
            title, key, requires, delivery, opens = row.groups()
            rows.append({"key": key, "stage": stage, "title": title, "requires": sorted(re.findall(r"`(.+?)`", requires)),
                         "delivery": sorted((full_id(x), int(n)) for n, x in re.findall(r"(\d+) `(.+?)`", delivery)),
                         "opens": sorted(re.findall(r"`(.+?)`", opens))})
    return rows


def bars_of_the_page() -> list[tuple[int, int]]:
    """(milestones needed, milestones of the stage) for each stage that opens another."""
    return [(int(k), int(n)) for k, n in re.findall(r"^(\d+) of (\d+)(?: milestones)? and \d+ \w+ Cores open stage",
                                                     PAGE.read_text(encoding="utf-8"), re.M)]


def modules_of_the_page() -> list[list[tuple[str, int]]]:
    line = PAGE.read_text(encoding="utf-8").split("**Modules.**", 1)[1].split("\n\n", 1)[0]
    return [[(full_id(x), int(n))] for n, x in re.findall(r"Stage \d+: (\d+) `(\w+)`", line)]


def order_of_the_model(model: dict) -> list[dict]:
    return [{"key": m["key"], "stage": m["stage"], "title": m["title"]["en"], "requires": sorted(m["requires"]),
             "delivery": sorted((i["item"], i["count"]) for i in m["validation"]["items"]),
             "opens": sorted(u["item"] for u in m["unlocks"])} for m in model["milestones"]]


def walk(graph: dict, model: dict) -> tuple[list[str], int]:
    """Plays the model from an empty world with base recipes only: a milestone is done when its prerequisites are and
    its delivery is makeable, a stage opens when the one before has its share of milestones and its module is
    makeable. Returns the milestones left undone and the last stage opened."""
    pack = rg.Pack(graph, model, unwrapped_equivalents=False, mod_locks=True, base_only=True)
    stages = {s["number"]: s for s in model["stages"]}
    done, stage = set(), 1

    def makeable(rows: list[dict]) -> bool:
        avail = pack.reach(frozenset(done) | rg.stage_tokens(stage))
        return all(avail[pack._item(row["item"])] for row in rows)

    while True:
        ready = next((m["key"] for m in model["milestones"] if m["key"] not in done and m["stage"] <= stage
                      and set(m["requires"]) <= done and makeable(m["validation"]["items"])), None)
        if ready:
            done.add(ready)
            continue
        here = [m["key"] for m in model["milestones"] if m["stage"] == stage]
        share = len(done & set(here)) / len(here)
        if stage + 1 in stages and share >= stages[stage]["threshold"] and makeable(stages[stage]["module"]):
            stage += 1
            continue
        return sorted({m["key"] for m in model["milestones"]} - done), stage


class DemoOrderTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as tmp:
            with tarfile.open(DUMP) as tar:
                tar.extractall(tmp, filter="data")
            cls.graph = rg.compact(pathlib.Path(tmp), equivalents=SPEC / "staged-equivalents.json")
        cls.pin = json.loads(SLICE.read_text(encoding="utf-8"))
        cls.tutorial, _ = pg.load_tutorial(json.loads((SPEC / "stage1-tutorial.json").read_text(encoding="utf-8")))
        cls.model = cls.generate(cls.pin)

    @classmethod
    def generate(cls, pin: dict) -> dict:
        return pg.generate_pinned(cls.graph, pg.Params(tutorial=cls.tutorial), pin)

    def edited(self, **milestones: dict) -> dict:
        """The pin with some milestones changed, named by key with `__` for the slash."""
        pin = json.loads(json.dumps(self.pin))
        for name, fields in milestones.items():
            next(m for m in pin["milestones"] if m["key"] == name.replace("__", "/")).update(fields)
        return pin

    def problems(self, model: dict) -> str:
        return "; ".join(pg.verdict(progression_check.build(model, self.graph)))

    def test_the_page_lists_the_43_milestones(self):
        self.assertEqual([7, 12, 13, 11], [sum(m["stage"] == n for m in order_of_the_page()) for n in (1, 2, 3, 4)])

    def test_the_generator_gives_exactly_the_common_order_of_the_page(self):
        self.maxDiff = None
        self.assertEqual(order_of_the_page(), order_of_the_model(self.model))

    def test_two_runs_give_the_same_bytes(self):
        self.assertEqual(json.dumps(self.model), json.dumps(self.generate(self.pin)))

    def test_each_stage_opens_with_the_module_of_the_page(self):
        # Act
        modules = [[(i["item"], i["count"]) for i in s["module"]] for s in self.model["stages"]]

        # Assert
        self.assertEqual(modules_of_the_page() + [[]], modules)

    def test_each_stage_opens_with_as_many_milestones_as_the_page_says(self):
        # Act
        sizes = [sum(m["stage"] == s["number"] for m in self.model["milestones"]) for s in self.model["stages"][:3]]
        bars = [(math.ceil(s["threshold"] * n - 1e-9), n) for s, n in zip(self.model["stages"], sizes)]

        # Assert
        self.assertEqual([0.8, 0.4, 0.38], [s["threshold"] for s in self.model["stages"][:3]])
        self.assertEqual(bars_of_the_page(), bars)

    def test_the_model_follows_the_snapshot_schema(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema not installed")
        schema = json.loads((SPEC / "progression-model.schema.json").read_text(encoding="utf-8"))
        self.assertEqual([], [e.message for e in jsonschema.Draft202012Validator(schema).iter_errors(self.model)])

    def test_the_accepted_early_endgame_items_open_at_their_stage(self):
        # Act
        opens = {u["item"]: m["stage"] for m in self.model["milestones"] for u in m["unlocks"]}

        # Assert
        self.assertEqual(EARLY_ENDGAME, {x: opens.get(x) for x in EARLY_ENDGAME})

    def test_no_name_depends_on_the_elevator_tower(self):
        # Act
        texts = [t for m in self.model["milestones"] for f in ("title", "description") for t in m.get(f, {}).values()]

        # Assert
        self.assertEqual([], [t for t in texts if re.search(r"\b(tower|elevator|tour|ascenseur)\b", t, re.I)])

    def test_every_milestone_has_a_name_and_a_line_that_fit_in_both_languages(self):
        # Act
        wrong = [(m["key"], field, lang) for m in self.model["milestones"]
                 for field, cap in (("title", pg.NAME_MAX), ("description", pg.DESCRIPTION_MAX)) for lang in ("en", "fr")
                 if not (text := m.get(field, {}).get(lang, "").strip()) or "\u2014" in text
                 or (len(text) > cap and not (field == "description" and m["graph"] == pg.TUTORIAL))]

        # Assert
        self.assertEqual([], wrong)

    def test_the_checker_finds_no_error_in_the_order(self):
        self.assertEqual("", self.problems(self.model))

    def test_every_milestone_is_reached_from_an_empty_world(self):
        self.assertEqual(([], 4), walk(self.graph, self.model))

    def test_a_delivery_that_needs_a_locked_item_stops_the_walk_and_the_checker(self):
        # Arrange
        model = self.generate(self.edited(tutorial__water_power={"deliver": {"create:encased_fan": 1}}))

        # Act
        stuck, stage = walk(self.graph, model)

        # Assert
        self.assertEqual(1, stage)
        self.assertIn("tutorial/water_power", stuck)
        self.assertIn("not_completable", self.problems(model))

    def test_a_missing_requirement_is_reported(self):
        # Arrange: the network needs the infuser that Ore doubling opens.
        model = self.generate(self.edited(tutorial__first_storage={"requires": []}))

        # Act / Assert
        self.assertIn("missing_link", self.problems(model))

    def test_a_cycle_is_reported(self):
        # Arrange
        model = self.generate(self.edited(tutorial__first_power={"requires": ["tutorial/first_automation"]}))

        # Act / Assert
        self.assertIn("cycle", self.problems(model))

    def test_an_item_that_must_stay_free_cannot_be_locked(self):
        for item in ("ae2:energy_acceptor", "ae2:energy_cell", "ars_nouveau:scribes_table"):
            with self.subTest(item), self.assertRaisesRegex(ValueError, f"{item} must stay free"):
                self.generate(self.edited(ae2__interface={"unlocks": [item]}))

    def test_a_wrong_pin_is_refused(self):
        cases = {"unknown milestone": {"requires": ["ae2/typo"]}, "no recipe makes it": {"unlocks": ["ae2:typo"]},
                 "outside the slice": {"deliver": {"oritech:motor": 1}}, "count": {"deliver": {"ae2:logic_processor": 0}},
                 "already opened": {"unlocks": ["ae2:crafting_terminal"]}, "nothing to deliver": {"deliver": {}},
                 "no English title": {"title": {}}, "stage 9": {"stage": 9}, "unknown field": {"require": []}}
        for message, fields in cases.items():
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.generate(self.edited(ae2__interface=fields))

    def test_a_wrong_stage_or_top_level_field_is_refused(self):
        stage = self.pin["stages"][0]
        cases = {"stage 1: unknown field treshold": {"stages": [{**stage, "treshold": 0.4}]},
                 "stage 1: missing field module": {"stages": [{"threshold": 0.4}]},
                 "stage 1: threshold": {"stages": [{**stage, "threshold": 1.5}]},
                 "pin: unknown field fre": {"fre": []}}
        for message, fields in cases.items():
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.generate({**self.pin, **fields})
        with self.assertRaisesRegex(ValueError, "pin: missing field free"):
            self.generate({k: v for k, v in self.pin.items() if k != "free"})


if __name__ == "__main__":
    unittest.main()
