import copy
import json
import pathlib
import unittest

SPEC = pathlib.Path(__file__).resolve().parent.parent / "docs" / "specs" / "023-tutorials"

try:
    import jsonschema
except ImportError:  # CI installs it from requirements.txt; without it these tests are skipped.
    jsonschema = None


def load(name):
    return json.loads((SPEC / name).read_text(encoding="utf-8"))


@unittest.skipIf(jsonschema is None, "jsonschema is not installed")
class TutorialSchemaTest(unittest.TestCase):
    def setUp(self):
        self.schema = load("tutorial.schema.json")
        self.example = load("example.tutorial.json")

    def errors(self, tutorial):
        validator = jsonschema.Draft202012Validator(self.schema)
        return list(validator.iter_errors(tutorial))

    def test_the_schema_is_valid_json_schema(self):
        jsonschema.Draft202012Validator.check_schema(self.schema)

    def test_the_example_of_the_spec_passes(self):
        self.assertEqual([], self.errors(self.example))

    def test_an_unknown_trigger_is_refused(self):
        tutorial = copy.deepcopy(self.example)
        tutorial["steps"][1]["complete_when"]["trigger"] = "milestone_wished"
        self.assertTrue(self.errors(tutorial))

    def test_a_trigger_argument_it_does_not_have_is_refused(self):
        tutorial = copy.deepcopy(self.example)
        tutorial["steps"][1]["complete_when"]["milestones"] = "first_power"
        self.assertTrue(self.errors(tutorial))

    def test_a_step_without_solution_is_refused(self):
        tutorial = copy.deepcopy(self.example)
        del tutorial["steps"][1]["solution"]
        self.assertTrue(self.errors(tutorial))

    def test_an_unknown_action_is_refused(self):
        tutorial = copy.deepcopy(self.example)
        tutorial["steps"][1]["on_enter"][0]["type"] = "explode"
        self.assertTrue(self.errors(tutorial))

    def with_target(self, target):
        tutorial = copy.deepcopy(self.example)
        tutorial["steps"][1]["on_enter"] = [{"type": "highlight", "target": target}]
        return self.errors(tutorial)

    def test_a_highlighted_block_or_area_can_name_where_to_stand(self):
        self.assertEqual([], self.with_target({"block": [15, 6, 12], "stand": [15, 5, 14]}))
        self.assertEqual([], self.with_target({"area": [[15, 6, 12], [16, 6, 12]], "stand": [15, 5, 14]}))

    def test_a_place_to_stand_is_refused_without_a_block_or_with_a_bad_position(self):
        self.assertTrue(self.with_target({"viewer_card": "first_power", "stand": [15, 5, 14]}))
        self.assertTrue(self.with_target({"block": [15, 6, 12], "stand": [15, 5]}))

    def test_an_unknown_condition_is_refused(self):
        tutorial = copy.deepcopy(self.example)
        tutorial["requires"] = [{"type": "moon_phase"}]
        self.assertTrue(self.errors(tutorial))

    def test_a_free_text_needs_english(self):
        tutorial = copy.deepcopy(self.example)
        tutorial["steps"][1]["hint"] = {"fr": "Appuie sur G"}
        self.assertTrue(self.errors(tutorial))

    def test_a_world_tutorial_has_no_template(self):
        tutorial = copy.deepcopy(self.example)
        tutorial["space"] = {"type": "world", "template": "arffornia:tutorial/factory_v1"}
        self.assertTrue(self.errors(tutorial))


if __name__ == "__main__":
    unittest.main()
