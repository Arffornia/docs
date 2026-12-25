import collections
import itertools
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
    # Every crafting recipe of a dump carries its codec JSON; a stand-in body is enough for the generator.
    crafting_json = {rid: {"type": "minecraft:crafting_shapeless", "ingredients": [{"item": i} for i in inputs],
                           "result": {"id": outputs[0], "count": 1}}
                     for rtype, inputs, outputs, rid in recipes if rtype in (HAND, "minecraft:crafting")}
    return {"entries": entries, "alts": alts, "types": types, "recipes": rows, "tags": {}, "blocks": sorted(blocks),
            "crafting_json": crafting_json}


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
    def test_gates_machines_cross_mod_parts_tier_steps_and_the_base_of_a_three_tier_ladder(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertEqual({"alpha:press", "alpha:casing", "alpha:advanced_press", "beta:mixer", "beta:basic_tank",
                          "beta:advanced_tank", "beta:elite_tank"}, set(unlocked(model)))

    def test_never_gates_what_a_machine_produces(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertFalse({"alpha:plate", "alpha:dense_plate", "beta:alloy"} & set(unlocked(model)))

    PRESS = [(HAND, ["mod:iron"], ["alpha:press"], "alpha:press"),
             (HAND, ["mod:gold"], ["alpha:press"], "alpha:press_from_gold"),
             ("alpha:pressing", ["mod:iron"], ["alpha:plate"], "alpha:plate")]

    def test_wraps_every_original_recipe_of_a_keystone_with_the_milestone_lock(self):
        # Arrange
        g = graph(self.PRESS, machines={"alpha:pressing": "alpha:press"})

        # Act
        model, _, _ = pg.generate(g, PARAMS)

        # Assert
        m = unlocked(model)["alpha:press"]
        u = m["unlocks"][0]
        self.assertEqual(
            ("crafting", [], None, [{"id": rid, "body": {"type": "arffornia:staged", "gate": f"arffornia:milestone/{m['key']}",
                                                         "title": m["title"], "recipe": g["crafting_json"][rid]}}
                                    for rid in ("alpha:press", "alpha:press_from_gold")]),
            (u["gate_mode"], u["recipes_to_ban"], u["recipe"], u["recipes"]))

    def test_no_unlock_uses_the_crafter(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, PARAMS)

        # Assert
        self.assertEqual([], [u["item"] for m in model["milestones"] for u in m["unlocks"]
                              if u["gate_mode"] == "machine" or u.get("recipe")])

    def test_the_wrapper_title_is_the_curated_milestone_name(self):
        # Arrange
        g = graph(self.PRESS, machines={"alpha:pressing": "alpha:press"})
        key = unlocked(pg.generate(g, PARAMS)[0])["alpha:press"]["key"]
        names = {key: {"name": "Pressing", "name_fr": "Presse", "description": "d", "description_fr": "d"}}

        # Act
        model, _, _ = pg.generate(g, pg.Params(stage_weights=(1, 1, 1, 1), names=names))

        # Assert
        self.assertEqual({"en": "Pressing", "fr": "Presse"},
                         unlocked(model)["alpha:press"]["unlocks"][0]["recipes"][0]["body"]["title"])

    def test_an_item_with_an_original_the_lock_cannot_wrap_is_not_a_keystone(self):
        # Arrange: a second original runs in Create's mechanical crafter, which has no player to lock.
        g = graph(self.PRESS + [("create:mechanical_crafting", ["mod:iron"], ["alpha:press"], "alpha:press_mechanical")],
                  machines={"alpha:pressing": "alpha:press"})

        # Act
        model, _, gen = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual((False, True), ("alpha:press" in unlocked(model),
                                         "create:mechanical_crafting" in gen.why_not["alpha:press"]))

    def test_an_item_with_an_original_without_codec_json_is_not_a_keystone(self):
        # Arrange: Iron Jetpacks builds its recipes in code, so the dump has no JSON to wrap.
        g = graph(self.PRESS, machines={"alpha:pressing": "alpha:press"})
        del g["crafting_json"]["alpha:press_from_gold"]

        # Act
        model, _, gen = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual((False, True), ("alpha:press" in unlocked(model),
                                         "no codec JSON" in gen.why_not["alpha:press"]))

    def test_an_item_with_an_original_a_kubejs_script_adds_is_not_a_keystone(self):
        # Arrange: KubeJS adds its recipes after the datapack ones, so a wrapper at the same id never holds.
        g = graph(self.PRESS, machines={"alpha:pressing": "alpha:press"})
        g["crafting_json"]["alpha:press_from_gold"]["type"] = "kubejs:shapeless"

        # Act
        model, _, gen = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual((False, True), ("alpha:press" in unlocked(model), "KubeJS" in gen.why_not["alpha:press"]))

    def test_an_item_with_an_original_under_a_namespace_no_mod_owns_is_not_a_keystone(self):
        # Arrange: a KubeJS script or a datapack adds it (ftb:, dw20:); a second file at its id would race the lock.
        g = graph(self.PRESS + [(HAND, ["mod:copper"], ["alpha:press"], "ftb:shaped/alpha_press")],
                  machines={"alpha:pressing": "alpha:press"})

        # Act
        model, _, gen = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual((False, True), ("alpha:press" in unlocked(model), "no mod owns" in gen.why_not["alpha:press"]))

    def test_a_graph_compacted_without_crafting_json_is_refused(self):
        # Arrange
        g = graph(self.PRESS, machines={"alpha:pressing": "alpha:press"})
        del g["crafting_json"]

        # Act / Assert
        with self.assertRaises(ValueError):
            pg.generate(g, PARAMS)

    def test_the_report_lists_the_items_the_lock_cannot_wrap(self):
        # Arrange
        g = graph(self.PRESS, machines={"alpha:pressing": "alpha:press"})
        del g["crafting_json"]["alpha:press_from_gold"]

        # Act
        _, stats, _ = pg.generate(g, PARAMS)

        # Assert
        self.assertEqual(["alpha:press"], [row["item"] for row in stats["unwrappable"]])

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


PART_OF = {"beta:mixer": ["alloy"], "alpha:mill": ["flour"], "alpha:a": ["a"], "beta:b": ["b"], "beta:c": ["c"], "gamma:d": ["d"]}


def parts_asked_before_their_maker(model):
    """Milestones that wait for themselves, or ask an Arffornia part none of their prerequisites opens, with what is wrong."""
    rows = {m["key"]: m for m in model["milestones"]}
    maker = {f"arffornia:{name}_pack": key for key, m in rows.items() for u in m["unlocks"]
             for name in PART_OF.get(u["item"], ())}
    if not any(i["item"] in maker for m in rows.values() for i in m["validation"]["items"]):
        return {"no milestone": ["asks a part"]}
    wrong = {}
    for key, m in rows.items():
        before, todo = set(), list(m["requires"])
        while todo:
            k = todo.pop()
            if k not in before:
                before.add(k)
                todo += rows[k]["requires"]
        asked = {maker[i["item"]] for i in m["validation"]["items"] if i["item"] in maker}
        if key in before or asked - before:
            wrong[key] = sorted(asked - before) or ["itself"]
    return wrong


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

    def test_a_milestone_description_is_the_teaching_text_alone_in_each_language(self):
        # Arrange
        tutorial = ({"key": "first", "title": {"en": "First", "fr": "Premier"}, "unlocks": ["beta:basic_tank"],
                     "teaches": {"en": "Store fluids.", "fr": "Stocke les fluides."}},)

        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), tutorial=tutorial))

        # Assert
        self.assertEqual({"en": "Store fluids.", "fr": "Stocke les fluides."},
                         unlocked(model)["beta:basic_tank"]["description"])

    def test_a_milestone_without_teaching_text_has_no_description(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1)))

        # Assert
        self.assertEqual([], [m["key"] for m in model["milestones"] if "description" in m])

    def test_no_generated_description_names_an_item_id(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1)))

        # Assert
        items = {u["item"] for m in model["milestones"] for u in m["unlocks"]}
        leaks = [(m["key"], text) for m in model["milestones"] for text in m.get("description", {}).values()
                 if "Unlocks" in text or any(item in text for item in items)]
        self.assertEqual([], leaks)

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

    def test_a_graph_reads_as_players_know_the_mod_and_falls_back_to_its_id(self):
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), mod_names={"beta": "Beta's Delight 2"}))
        names = {g["mod_id"]: g["name"]["en"] for g in model["graphs"] if g.get("mod_id")}
        self.assertEqual({"alpha": "Alpha", "beta": "Beta's Delight 2"}, names)

    def test_every_tagged_mod_has_a_name(self):
        path = pathlib.Path(__file__).resolve().parent.parent / "docs/specs/017-progression-model/mod-tags.json"
        tags = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(list(tags["mods"]), list(tags["names"]))
        self.assertEqual("Applied Energistics 2", tags["names"]["ae2"])

    def test_each_graph_carries_the_tags_of_its_mod(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1), tags={"beta": ("storage", "tech")}))

        # Assert
        self.assertEqual(["storage", "tech"], {g["key"]: g["tags"] for g in model["graphs"]}["beta"])

    def test_a_big_mod_keeps_more_keystone_units(self):
        # Arrange: alpha has two units, the press ladder (press, advanced press) and the casing.
        small = pg.Params(stage_weights=(1, 1), max_per_mod=1, max_per_big_mod=0)
        big = pg.Params(stage_weights=(1, 1), max_per_mod=1, max_per_big_mod=2, big_mod=1)

        # Act
        counts = [sum(k.mod == "alpha" for k in pg.generate(TWO_MODS, p)[2].keystones.values()) for p in (small, big)]

        # Assert
        self.assertEqual([2, 3], counts)

    def test_the_default_cap_is_60_for_a_mod_above_80_keystones_and_40_below(self):
        # Act
        params = pg.Params()

        # Assert
        self.assertEqual((40, 60, 80), (params.max_per_mod, params.max_per_big_mod, params.big_mod))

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

    # The part needs alpha's press; beta's mixer needs nothing of alpha.
    PART_BEHIND_A_PRESS = graph(
        [(HAND, ["mod:iron"], ["alpha:press"], "alpha:press"),
         ("alpha:pressing", ["mod:iron"], ["arffornia:plate_pack"], "arffornia:plate_pack"),
         (HAND, ["mod:gold"], ["beta:mixer"], "beta:mixer"),
         ("beta:mixing", ["mod:gold"], ["beta:alloy"], "beta:alloy")],
        machines={"alpha:pressing": "alpha:press", "beta:mixing": "beta:mixer"}, blocks={"alpha:press", "beta:mixer"})

    def test_a_milestone_requires_the_one_that_opens_the_part_it_asks(self):
        # Arrange
        params = pg.Params(stage_weights=(1,), basics={1: ["arffornia:plate_pack"]}, spine=False)

        # Act
        model, _, _ = pg.generate(self.PART_BEHIND_A_PRESS, params)

        # Assert
        rows = unlocked(model)
        self.assertEqual([rows["alpha:press"]["key"]], rows["beta:mixer"]["requires"])

    def test_a_milestone_with_only_locked_ingredients_asks_what_the_one_before_it_unlocks(self):
        # Arrange: the panel is cut from the display, and nothing else of the mod is craftable.
        g = graph([(HAND, ["mod:iron"], ["alpha:display"], "alpha:display"),
                   (HAND, ["alpha:display"], ["alpha:advanced_display"], "alpha:advanced_display")],
                  blocks={"alpha:display", "alpha:advanced_display"})

        # Act
        model, _, _ = pg.generate(g, pg.Params(stage_weights=(1, 1), shared_min=1))

        # Assert
        asked = (unlocked(model)["alpha:advanced_display"]["validation"] or {"items": []})["items"]
        self.assertEqual(["alpha:display"], [i["item"] for i in asked])

    # Alpha's press and gamma's crusher both make the dust and the chip of the drive; each has the shorter way to one of
    # them, and gamma's crusher is the simpler machine. Beta's mill needs the dust later on.
    TWO_WAYS = graph(
        [(HAND, ["mod:iron"], ["gamma:crusher"], "gamma:crusher"),
         (HAND, ["mod:iron"], ["alpha:frame"], "alpha:frame"), (HAND, ["alpha:frame"], ["alpha:press"], "alpha:press"),
         ("gamma:crushing", ["mod:iron"], ["alpha:dust"], "gamma:dust"),
         ("alpha:pressing", ["mod:iron"], ["alpha:dust"], "alpha:dust"),
         ("alpha:pressing", ["mod:gold"], ["alpha:chip"], "alpha:chip"),
         *((HAND, [f"mod:paste{n}" if n else "mod:gold"], [f"mod:paste{n + 1}"], f"paste{n + 1}") for n in range(5)),
         ("gamma:crushing", ["mod:paste5"], ["alpha:chip"], "gamma:chip"),
         (HAND, ["alpha:dust", "alpha:chip"], ["alpha:drive"], "alpha:drive"),
         (HAND, ["alpha:dust"], ["beta:mill"], "beta:mill"), ("beta:milling", ["mod:iron"], ["beta:flour"], "beta:flour")],
        machines={"gamma:crushing": "gamma:crusher", "alpha:pressing": "alpha:press", "beta:milling": "beta:mill"},
        blocks={"alpha:drive", "alpha:press", "gamma:crusher", "beta:mill"})

    def test_a_tutorial_pick_brings_its_own_mods_machine_when_two_would_do(self):
        # Arrange
        pick = tutorial_pick(unlocks=["alpha:drive"], deliver=["mod:iron"])

        # Act
        model, _, _ = pg.generate(self.TWO_WAYS, pg.Params(stage_weights=(1, 1), tutorial=(pick,)))

        # Assert
        first = next(m for m in model["milestones"] if m["graph"] == "tutorial")
        self.assertEqual(["alpha:press", "alpha:drive"], [u["item"] for u in first["unlocks"]])

    def test_a_later_milestone_goes_through_the_machine_the_tutorial_opened(self):
        # Arrange
        pick = tutorial_pick(unlocks=["alpha:drive"], deliver=["mod:iron"])

        # Act
        model, _, _ = pg.generate(self.TWO_WAYS, pg.Params(stage_weights=(1, 1), tutorial=(pick,)))

        # Assert
        self.assertEqual(["tutorial/first"], unlocked(model)["beta:mill"]["requires"])

    def test_two_milestones_never_ask_each_other_for_a_part(self):
        # Arrange: each machine makes the part the other milestone would ask.
        g = graph([(HAND, ["mod:iron"], ["alpha:press"], "alpha:press"), (HAND, ["mod:iron"], ["beta:mixer"], "beta:mixer"),
                   ("alpha:pressing", ["mod:iron"], ["arffornia:plate_pack"], "plate_pack"),
                   ("beta:mixing", ["mod:iron"], ["arffornia:alloy_pack"], "alloy_pack")],
                  machines={"alpha:pressing": "alpha:press", "beta:mixing": "beta:mixer"}, blocks={"alpha:press", "beta:mixer"})
        params = pg.Params(stage_weights=(1,), basics={1: ["arffornia:alloy_pack", "arffornia:plate_pack"]}, spine=False)

        # Act
        rows = unlocked(pg.generate(g, params)[0])

        # Assert
        self.assertEqual([[], ["beta/mixer"]], sorted([rows["alpha:press"]["requires"], rows["beta:mixer"]["requires"]]))

    def test_a_part_link_never_closes_a_loop_through_a_third_milestone(self):
        # Arrange: the press asks beta's part, the mill waits for the press, and the mixer could ask the mill's part.
        g = graph([(HAND, ["mod:iron"], ["alpha:press"], "alpha:press"), ("alpha:pressing", ["mod:iron"], ["alpha:plate"], "plate"),
                   (HAND, ["mod:iron"], ["beta:mixer"], "beta:mixer"), ("beta:mixing", ["mod:iron"], ["arffornia:alloy_pack"], "alloy"),
                   (HAND, ["mod:iron"], ["gamma:gate"], "gamma:gate"), ("gamma:gating", ["mod:iron"], ["gamma:cog"], "cog"),
                   (HAND, ["gamma:cog"], ["alpha:mill"], "alpha:mill"), ("alpha:milling", ["mod:iron"], ["arffornia:flour_pack"], "flour")],
                  machines={"alpha:pressing": "alpha:press", "beta:mixing": "beta:mixer", "gamma:gating": "gamma:gate",
                            "alpha:milling": "alpha:mill"},
                  blocks={"alpha:press", "beta:mixer", "gamma:gate", "alpha:mill"})
        for basics in (["arffornia:alloy_pack", "arffornia:flour_pack"], ["arffornia:flour_pack", "arffornia:alloy_pack"]):
            with self.subTest(basics=basics):
                # Act
                model, _, _ = pg.generate(g, pg.Params(stage_weights=(1,), basics={1: basics}, basics_per_milestone=1))

                # Assert
                self.assertEqual({}, parts_asked_before_their_maker(model))

    def test_a_part_link_never_closes_a_loop_through_a_chain_of_milestones(self):
        # Arrange: four independent machines, each making one part, asked in an order that could tie them in a ring.
        makers = {"alpha:a": "arffornia:a_pack", "beta:b": "arffornia:b_pack", "beta:c": "arffornia:c_pack", "gamma:d": "arffornia:d_pack"}
        g = graph([(HAND, ["mod:iron"], [block], block) for block in makers]
                  + [(f"{block}_work", ["mod:iron"], [part], part) for block, part in makers.items()],
                  machines={f"{block}_work": block for block in makers}, blocks=set(makers))
        for order in itertools.permutations(makers.values()):
            with self.subTest(order=order):
                # Act
                model, _, _ = pg.generate(g, pg.Params(stage_weights=(1,), basics={1: list(order)}, basics_per_milestone=1, max_unlocks=1))

                # Assert
                self.assertEqual({}, parts_asked_before_their_maker(model))

    def test_a_milestone_never_asks_a_part_a_later_stage_opens(self):
        # Arrange: the part comes from the deep press, on stage 2.
        g = graph([(HAND, ["mod:gold"], ["beta:mixer"], "beta:mixer"), ("beta:mixing", ["mod:gold"], ["beta:alloy"], "beta:alloy"),
                   (HAND, ["mod:iron"], ["alpha:f1"], "f1"), (HAND, ["alpha:f1"], ["alpha:f2"], "f2"),
                   (HAND, ["alpha:f2"], ["alpha:press"], "alpha:press"),
                   ("alpha:pressing", ["mod:iron"], ["arffornia:plate_pack"], "plate_pack")],
                  machines={"alpha:pressing": "alpha:press", "beta:mixing": "beta:mixer"}, blocks={"alpha:press", "beta:mixer"})
        params = pg.Params(stage_weights=(1, 1), basics={1: ["arffornia:plate_pack"]}, spine=False)

        # Act
        rows = unlocked(pg.generate(g, params)[0])

        # Assert
        self.assertEqual((1, 2, []), (rows["beta:mixer"]["stage"], rows["alpha:press"]["stage"], rows["beta:mixer"]["requires"]))

    def test_a_tutorial_pick_brings_only_the_machines_it_cannot_do_without(self):
        # Arrange: the drive needs dust and a chip. The press makes both; gamma's crusher is a shallower way to dust.
        g = graph([(HAND, ["mod:iron"], ["gamma:crusher"], "gamma:crusher"),
                   (HAND, ["mod:iron"], ["alpha:frame"], "alpha:frame"), (HAND, ["alpha:frame"], ["alpha:body"], "alpha:body"),
                   (HAND, ["alpha:body"], ["alpha:press"], "alpha:press"),
                   ("gamma:crushing", ["mod:iron"], ["alpha:dust"], "gamma:dust"),
                   ("alpha:pressing", ["mod:iron"], ["alpha:dust"], "alpha:dust"),
                   ("alpha:pressing", ["mod:gold"], ["alpha:chip"], "alpha:chip"),
                   (HAND, ["alpha:dust", "alpha:chip"], ["alpha:drive"], "alpha:drive")],
                  machines={"gamma:crushing": "gamma:crusher", "alpha:pressing": "alpha:press"},
                  blocks={"alpha:drive", "alpha:press", "gamma:crusher"})
        pick = tutorial_pick(unlocks=["alpha:drive"], deliver=["mod:iron"])

        # Act
        model, _, _ = pg.generate(g, pg.Params(stage_weights=(1, 1), tutorial=(pick,)))

        # Assert
        first = next(m for m in model["milestones"] if m["graph"] == "tutorial")
        self.assertEqual((["alpha:press", "alpha:drive"], 2),
                         ([u["item"] for u in first["unlocks"]], unlocked(model)["gamma:crusher"]["stage"]))

    def test_a_milestone_never_asks_a_part_that_needs_its_own_unlock(self):
        # Arrange
        params = pg.Params(stage_weights=(1,), basics={1: ["arffornia:plate_pack", "mod:iron"]}, basics_per_milestone=1)

        # Act
        model, _, _ = pg.generate(self.PART_BEHIND_A_PRESS, params)

        # Assert
        asked = [i["item"] for i in unlocked(model)["alpha:press"]["validation"]["items"]]
        self.assertNotIn("arffornia:plate_pack", asked)

    def test_deliveries_take_basics_of_the_stage_and_one_item_of_the_mod(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1, 1, 1),
                           basics={s: ["mod:iron", "mod:redstone"] for s in (1, 2, 3, 4)})

        # Act
        model, _, _ = pg.generate(TWO_MODS, params)

        # Assert
        tank = unlocked(model)["beta:advanced_tank"]
        items = [i["item"] for i in tank["validation"]["items"]]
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

    def test_a_curated_entry_names_and_describes_the_milestone_in_both_languages(self):
        # Arrange
        names = {"alpha/press": {"name": "Pressure On", "name_fr": "Sous pression",
                                 "description": "Your first press.", "description_fr": "Ta première presse."}}

        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1, 1), names=names))

        # Assert
        press = unlocked(model)["alpha:press"]
        self.assertEqual(({"en": "Pressure On", "fr": "Sous pression"}, {"en": "Your first press.", "fr": "Ta première presse."}),
                         (press["title"], press["description"]))

    def test_the_names_lint_lists_every_milestone_without_a_curated_name(self):
        # Arrange
        names = {"alpha/press": {"name": "P", "name_fr": "P", "description": "", "description_fr": ""}}
        model, stats, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1, 1), names=names))

        # Act
        unnamed = [f["message"].split()[0] for f in pg.names_lint(model, stats["names"]) if f["code"] == "unnamed"]

        # Assert
        self.assertEqual(sorted(m["key"] for m in model["milestones"] if m["key"] != "alpha/press"), sorted(unnamed))

    def test_an_entry_keyed_by_another_unlock_of_the_milestone_still_applies_and_is_reported(self):
        # Arrange
        milestones = [{"key": "beta/mixer", "graph": "beta", "title": {"en": "Mixer and 1 more"}, "description": {},
                       "unlocks": [{"item": "beta:mixer"}, {"item": "beta:basin"}]}]
        names = {"beta/basin": {"name": "Stir It Up", "name_fr": "Ça mélange", "description": "", "description_fr": ""}}

        # Act
        result = pg.apply_names(milestones, names)

        # Assert
        self.assertEqual(({"beta/basin": "beta/mixer"}, "Stir It Up"), (result["rekeyed"], milestones[0]["title"]["en"]))

    def test_an_entry_matching_no_milestone_is_stale(self):
        # Arrange
        names = {"beta/gone": {"name": "Gone", "name_fr": "Parti", "description": "", "description_fr": ""}}

        # Act
        model, stats, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1, 1), names=names))

        # Assert
        self.assertEqual(["beta/gone"], stats["names"]["stale"])

    def test_a_curated_name_longer_than_the_viewer_allows_is_flagged(self):
        # Arrange
        names = {"alpha/press": {"name": "A press with a name far too long to fit", "name_fr": "Presse",
                                 "description": "", "description_fr": ""}}
        model, stats, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1, 1), names=names))

        # Act
        codes = [f["code"] for f in pg.names_lint(model, stats["names"]) if f["code"] == "name_long"]

        # Assert
        self.assertEqual(["name_long"], codes)

    def test_the_names_file_covers_every_key_of_its_own_format(self):
        # Arrange
        path = SCHEMA.parent / "milestone-names.json"

        # Act
        data = json.loads(path.read_text(encoding="utf-8"))

        # Assert
        fields = {"name", "name_fr", "description", "description_fr"}
        self.assertEqual([], [k for k, v in data["milestones"].items() if set(v) != fields or not all(v.values())])



# Gamma: a press opens the mod, a factory ladder of two machines climbs basic, advanced, elite, a reactor casing is
# the endgame structure, and a heavy press waits on a deep chain.
def factory_mod():
    recipes = [(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
               (HAND, ["mod:iron"], ["gamma:press"], "gamma:press"),
               ("gamma:pressing", ["mod:iron"], ["gamma:plate"], "gamma:plate"),
               (HAND, ["mod:iron", "mod:copper"], ["gamma:crusher"], "gamma:crusher"),
               ("gamma:crushing", ["mod:iron"], ["gamma:dust"], "gamma:dust"),
               (HAND, ["gamma:dust", "gamma:plate"], ["gamma:circuit"], "gamma:circuit")]
    blocks = {"gamma:press", "gamma:crusher", "gamma:reactor_casing"}
    for kind in ("smelting", "crushing"):
        previous = "gamma:plate"
        for tier in ("basic", "advanced", "elite"):
            item = f"gamma:{tier}_{kind}_factory"
            recipes.append((HAND, [previous, "gamma:circuit"], [item], item))
            blocks.add(item)
            previous = item
    recipes.append((HAND, ["gamma:elite_smelting_factory", "gamma:circuit"], ["gamma:reactor_casing"],
                    "gamma:reactor_casing"))
    return graph(recipes, machines={"gamma:pressing": "gamma:press", "gamma:crushing": "gamma:crusher"},
                 blocks=blocks)


FACTORY_MOD = factory_mod()
FACTORIES = {f"gamma:{t}_{k}_factory" for t in ("basic", "advanced", "elite") for k in ("smelting", "crushing")}


class FamilyTest(unittest.TestCase):
    def test_finds_a_tier_ladder_per_machine_with_its_base(self):
        # Arrange
        items = {x: pg.tier_and_family(x) for x in FACTORIES | {"gamma:press"}}

        # Act
        found = pg.ladders(items)

        # Assert
        self.assertEqual({("gamma", "smelting_factory"): {"gamma:basic_smelting_factory": 0,
                                                          "gamma:advanced_smelting_factory": 1,
                                                          "gamma:elite_smelting_factory": 2},
                          ("gamma", "crushing_factory"): {"gamma:basic_crushing_factory": 0,
                                                          "gamma:advanced_crushing_factory": 1,
                                                          "gamma:elite_crushing_factory": 2}}, found)

    def test_ladders_ending_with_the_same_word_are_one_kin(self):
        # Act
        kins = {pg.kin_of("smelting_factory"), pg.kin_of("crushing_factory")}

        # Assert
        self.assertEqual({"factory"}, kins)

    def test_gates_every_step_of_a_three_tier_ladder_base_included(self):
        # Act
        model, _, _ = pg.generate(FACTORY_MOD, pg.Params(stage_weights=(1, 1, 1, 1)))

        # Assert
        self.assertLessEqual(FACTORIES, set(unlocked(model)))

    def test_the_cap_keeps_or_cuts_a_kin_whole(self):
        # Arrange: five units, the two machines, the reactor casing (a goal), the circuit and the factory kin of six.
        params = pg.Params(stage_weights=(1, 1, 1, 1), max_per_mod=5)

        # Act
        _, _, gen = pg.generate(FACTORY_MOD, params)

        # Assert
        self.assertLessEqual(FACTORIES, set(gen.keystones))

    def test_the_same_tier_of_a_kin_is_one_milestone(self):
        # Act
        model, _, _ = pg.generate(FACTORY_MOD, pg.Params(stage_weights=(1, 1, 1, 1)))

        # Assert
        items = unlocked(model)
        self.assertEqual(items["gamma:elite_smelting_factory"]["key"], items["gamma:elite_crushing_factory"]["key"])


class GoalTest(unittest.TestCase):
    def test_an_endgame_structure_is_gated_on_the_last_stage_of_its_mod(self):
        # Act
        model, _, _ = pg.generate(FACTORY_MOD, pg.Params(stage_weights=(1, 1, 1, 1)))

        # Assert
        stages = [m["stage"] for m in model["milestones"] if m["graph"] == "gamma"]
        self.assertEqual(max(stages), unlocked(model)["gamma:reactor_casing"]["stage"])

    def test_names_structures_and_equipment_as_goals(self):
        # Act
        goals = [pg.goal_of(x) for x in ("mekanismgenerators:fission_reactor_casing", "mekanism:sps_casing",
                                         "mekanism:mekasuit_helmet", "mekanism:module_jetpack_unit", "mekanism:crusher")]

        # Assert
        self.assertEqual(["structure:fission", "structure:sps", "equipment:mekasuit", "", ""], goals)


class PacingTest(unittest.TestCase):
    def test_an_entry_machine_sits_on_the_first_stage_of_its_mod(self):
        # Arrange: the crusher needs only the infuser, but its circuit takes four infusions, so its depth ranks it
        # last, as the Mekanism crusher landed on stage 4.
        recipes = [(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:iron"], ["eps:infuser"], "eps:infuser"),
                   ("eps:infusing", ["mod:iron"], ["eps:alloy"], "eps:alloy"),
                   ("eps:infusing", ["eps:alloy"], ["eps:dense_alloy"], "eps:dense_alloy"),
                   ("eps:infusing", ["eps:dense_alloy"], ["eps:wafer"], "eps:wafer"),
                   ("eps:infusing", ["eps:wafer"], ["eps:circuit"], "eps:circuit"),
                   (HAND, ["eps:circuit", "mod:iron"], ["eps:crusher"], "eps:crusher"),
                   ("eps:crushing", ["mod:ore"], ["eps:dust"], "eps:dust")]
        previous = "eps:alloy"
        for tier in ("basic", "advanced", "elite"):
            recipes.append((HAND, [previous, "mod:glass"], [f"eps:{tier}_tank"], f"eps:{tier}_tank"))
            previous = f"eps:{tier}_tank"
        g = graph(recipes, machines={"eps:infusing": "eps:infuser", "eps:crushing": "eps:crusher"},
                  blocks={"eps:infuser", "eps:crusher", "eps:basic_tank", "eps:advanced_tank", "eps:elite_tank"})

        # Act
        model, _, gen = pg.generate(g, pg.Params(stage_weights=(1, 1, 1, 1, 1)))

        # Assert
        self.assertEqual(unlocked(model)["eps:infuser"]["stage"], unlocked(model)["eps:crusher"]["stage"])

    def test_a_mod_has_no_empty_stage_inside_its_span(self):
        # Act
        model, _, _ = pg.generate(FACTORY_MOD, pg.Params(stage_weights=(1, 1, 1, 1, 1, 1, 1, 1)))

        # Assert
        self.assertEqual([], pg.stage_gap(model))

    def test_flags_an_empty_stage_inside_a_graph(self):
        # Arrange
        model = {"milestones": [{"key": "a/1", "graph": "a", "stage": 2}, {"key": "a/2", "graph": "a", "stage": 4}]}

        # Act
        findings = pg.stage_gap(model)

        # Assert
        self.assertEqual([("stage_gap", "a has no milestone on stage 3, inside its span 2 to 4")],
                         [(f["code"], f["message"]) for f in findings])

    def test_flags_an_entry_machine_two_stages_after_its_graph_opens(self):
        # Arrange
        def milestone(key, stage, item, reasons, requires=()):
            return {"key": key, "graph": "a", "stage": stage, "requires": list(requires),
                    "unlocks": [{"item": item, "recipe": {"ingredients": [{"item": "mod:iron", "count": 1}, None]}}],
                    "power": {"keystones": {item: reasons}, "needs": []}}
        model = {"milestones": [milestone("a/tank", 2, "a:tank", ["shared:3"]),
                                milestone("a/crusher", 4, "a:crusher", ["machine"], ["a/tank"]),
                                milestone("a/advanced", 5, "a:advanced_crusher", ["machine", "tier"])]}

        # Act
        findings = pg.late_entry(model)

        # Assert
        self.assertEqual(["a: entry machine a:crusher on stage 4, the graph opens on stage 2"],
                         [f["message"] for f in findings])

    def test_a_machine_waiting_on_a_later_keystone_is_not_an_entry(self):
        # Arrange
        model = {"milestones": [
            {"key": "a/tank", "graph": "a", "stage": 2, "requires": [], "unlocks": [{"item": "a:tank"}],
             "power": {"keystones": {"a:tank": ["shared:3"]}, "needs": []}},
            {"key": "a/core", "graph": "a", "stage": 4, "requires": ["a/tank"], "unlocks": [{"item": "a:core"}],
             "power": {"keystones": {"a:core": ["shared:3"]}, "needs": []}},
            {"key": "a/crusher", "graph": "a", "stage": 5, "requires": ["a/core"], "unlocks": [{"item": "a:crusher"}],
             "power": {"keystones": {"a:crusher": ["machine"]}, "needs": ["a:core"]}}]}

        # Act
        findings = pg.late_entry(model)

        # Assert
        self.assertEqual([], findings)


class QuantityTest(unittest.TestCase):
    def test_a_placed_block_is_asked_in_small_counts_whatever_the_load(self):
        # Arrange: beta's mixer milestone used to deliver thousands of basic tanks.
        params = pg.Params(stage_weights=(1, 1, 1, 1), load_base=1e6)

        # Act
        model, _, _ = pg.generate(TWO_MODS, params)

        # Assert
        blocks = set(TWO_MODS["blocks"])
        counts = [i["count"] for m in model["milestones"] for i in m["validation"]["items"] if i["item"] in blocks]
        self.assertTrue(all(c <= pg.PLACED_MAX for c in counts), counts)

    def test_materials_still_follow_the_stage_load(self):
        # Act
        model, _, _ = pg.generate(TWO_MODS, pg.Params(stage_weights=(1, 1, 1, 1), load_base=1e6))

        # Assert
        alloy = [i["count"] for m in model["milestones"] for i in m["validation"]["items"] if i["item"] == "beta:alloy"]
        self.assertGreater(min(alloy), 100_000)

    def test_a_machine_is_asked_at_most_four_times(self):
        # Arrange
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:iron"], ["delta:furnace"], "delta:furnace"),
                   ("delta:smelting", ["mod:ore"], ["delta:ingot"], "delta:ingot"),
                   (HAND, ["delta:furnace", "delta:ingot"], ["delta:advanced_furnace"], "delta:advanced_furnace")],
                  machines={"delta:smelting": "delta:furnace"}, blocks={"delta:furnace", "delta:advanced_furnace"})
        gen = pg.Generator(g, pg.Params(stage_weights=(1,), load_base=1e6))
        milestones = [{"stage": 1, "validation": {"items": [{"item": "delta:furnace", "count": 1},
                                                            {"item": "delta:ingot", "count": 1}]}}]

        # Act
        gen._counts(milestones)

        # Assert
        self.assertEqual([pg.MACHINE_MAX, 1_000_000], [i["count"] for i in milestones[0]["validation"]["items"]])

    def test_an_item_made_below_one_per_minute_is_a_catalyst(self):
        # Arrange: 2,400 ticks per ingot is half an ingot a minute.
        g = graph([(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
                   (HAND, ["mod:iron"], ["delta:furnace"], "delta:furnace"),
                   ("delta:smelting", ["mod:ore"], ["delta:ingot"], "delta:ingot")],
                  machines={"delta:smelting": "delta:furnace"}, blocks={"delta:furnace"})
        g["durations"] = {"delta:ingot": 2400}
        gen = pg.Generator(g, pg.Params(stage_weights=(1,), load_base=1e6))
        milestones = [{"stage": 1, "validation": {"items": [{"item": "delta:ingot", "count": 1}]}}]

        # Act
        gen._counts(milestones)

        # Assert
        self.assertEqual(pg.CATALYST_MAX, milestones[0]["validation"]["items"][0]["count"])

    def test_flags_a_placed_block_asked_in_bulk(self):
        # Arrange
        model = {"milestones": [{"key": "a/x", "validation": {"items": [{"item": "a:turret", "count": 17000},
                                                                         {"item": "a:ingot", "count": 17000}]}}]}

        # Act
        findings = pg.placed_bulk(model, machines=set(), blocks={"a:turret"})

        # Assert
        self.assertEqual(["placed_bulk"], [f["code"] for f in findings])



SPEC_017 = SCHEMA.parent
STAGE1_UNLOCKS = [u for m in json.loads((SPEC_017 / "stage1-tutorial.json").read_text(encoding="utf-8"))["milestones"]
                  for u in m["unlocks"]]
# The stage 1 parts of Arffornia_Mods#107 and #179: hand recipes, the cheaper Create mixer route for the Drive Core,
# the Seed Core flagship, and two made-up flagships whose pack items match the stage 2 and 3 sketch of spec 026.
NOYAU = graph(
    [(HAND, ["mod:plank"], [rg.CRAFTER], "crafter"),
     (HAND, ["mod:iron", "mod:redstone"], ["alpha:press"], "alpha:press"),
     ("alpha:pressing", ["mod:iron"], ["alpha:plate"], "alpha:plate"),
     (HAND, ["alpha:plate", "alpha:plate"], ["alpha:casing"], "alpha:casing"),
     (HAND, ["alpha:casing", "mod:iron"], ["beta:mixer"], "beta:mixer"),
     ("beta:mixing", ["mod:iron", "mod:redstone"], ["beta:alloy"], "beta:alloy"),
     (HAND, ["mod:iron"], ["beta:basic_tank"], "beta:basic_tank"),
     (HAND, ["beta:basic_tank", "beta:alloy"], ["beta:advanced_tank"], "beta:advanced_tank"),
     (HAND, ["create:andesite_alloy", "create:andesite_alloy", "create:iron_sheet"], ["arffornia:drive_core"],
      "arffornia:component/drive_core"),
     ("create:mixing", ["create:andesite_alloy"] * 3 + ["create:iron_sheet"] * 2,
      ["arffornia:drive_core", "arffornia:drive_core"], "arffornia:component/drive_core_from_mixing"),
     (HAND, ["mekanism:ingot_osmium", "mekanism:ingot_osmium", "minecraft:redstone", "create:iron_sheet"],
      ["arffornia:osmium_lattice"], "arffornia:component/osmium_lattice"),
     (HAND, ["ae2:certus_quartz_crystal", "minecraft:redstone", "minecraft:glass", "minecraft:glass"],
      ["arffornia:charged_lens"], "arffornia:component/charged_lens"),
     (HAND, ["mysticalagriculture:prosperity_shard", "minecraft:redstone", "minecraft:glass", "minecraft:glass"],
      ["arffornia:charged_lens"], "arffornia:component/charged_lens_from_prosperity_shard"),
     ("minecraft:crafting", ["arffornia:drive_core"] * 2 + ["arffornia:osmium_lattice"] * 2 + ["arffornia:charged_lens"],
      ["arffornia:seed_core"], "arffornia:component/seed_core"),
     ("minecraft:crafting", ["arffornia:seed_core"] * 3, ["arffornia:relay_core"], "relay_core"),
     (HAND, ["arffornia:plate_block"], ["arffornia:plate"] * 9, "plate_from_block"),
     (HAND, ["mod:iron"] * 4, ["arffornia:plate"], "plate"),
     ("minecraft:crafting", ["arffornia:plate"] * 9, ["arffornia:plate_block"], "plate_block"),
     ("minecraft:crafting", ["arffornia:seed_core"] * 2 + ["minecraft:redstone"] * 8, ["arffornia:matrix_core"],
      "matrix_core")]
    + [(HAND, ["mod:plank", "mod:iron"], [x], x) for x in STAGE1_UNLOCKS],
    machines={"alpha:pressing": "alpha:press", "beta:mixing": "beta:mixer", "create:mixing": "beta:mixer"},
    blocks={"alpha:press", "beta:mixer", "beta:basic_tank", "beta:advanced_tank"})
PARTS = ["arffornia:drive_core", "arffornia:osmium_lattice", "arffornia:charged_lens"]


def tutorial_pick(**extra):
    return {"key": "first", "title": {"en": "First"}, "unlocks": ["beta:basic_tank"], **extra}


class PackItemsTest(unittest.TestCase):
    """Spec 026 rule N5: the load counts the pack items an Arffornia part consumes, all the way down."""

    def test_a_part_counts_the_pack_items_of_its_hand_recipe(self):
        # Act
        counts = [pg.Generator(NOYAU, pg.Params()).pack_items(x) for x in PARTS]

        # Assert
        self.assertEqual([3, 4, 4], counts)

    def test_a_flagship_counts_the_pack_items_of_its_parts(self):
        # Act
        count = pg.Generator(NOYAU, pg.Params()).pack_items("arffornia:seed_core")

        # Assert
        self.assertEqual(18, count)

    def test_an_item_of_another_mod_is_one_pack_item(self):
        # Act
        count = pg.Generator(NOYAU, pg.Params()).pack_items("create:andesite_alloy")

        # Assert
        self.assertEqual(1, count)

    def test_a_recipe_loop_through_a_storage_block_does_not_lower_the_count(self):
        # Act
        counts = [pg.Generator(NOYAU, pg.Params()).pack_items(x) for x in ("arffornia:plate", "arffornia:plate_block")]

        # Assert
        self.assertEqual([4, 36], counts)

    def test_a_machine_route_prices_an_item_whose_only_hand_route_unpacks_its_own_block(self):
        # Arrange: the ingot is smelted from ore; its only crafting recipe unpacks a block made of 9 ingots.
        g = graph([("minecraft:smelting", ["mod:ore"], ["arffornia:ingot"], "ingot_smelt"),
                   (HAND, ["arffornia:ingot_block"], ["arffornia:ingot"] * 9, "ingot_from_block"),
                   ("minecraft:crafting", ["arffornia:ingot"] * 9, ["arffornia:ingot_block"], "ingot_block"),
                   (HAND, ["arffornia:ingot"] * 2 + ["mod:gold"] * 4, ["arffornia:part"], "part"),
                   ("minecraft:crafting", ["arffornia:part"] * 3 + ["mod:gem"] * 5, ["arffornia:flag"], "flag")])

        # Act
        counts = [pg.Generator(g, pg.Params()).pack_items(x) for x in ("arffornia:ingot", "arffornia:part", "arffornia:flag")]

        # Assert
        self.assertEqual([1, 6, 23], counts)

    def test_items_made_only_from_each_other_and_an_item_without_recipe_count_one_pack_item(self):
        # Arrange: a plate made only from its block, the block only from 9 plates; b takes an orphan and an iron.
        g = graph([(HAND, ["arffornia:a_block"], ["arffornia:a"] * 9, "a"),
                   ("minecraft:crafting", ["arffornia:a"] * 9, ["arffornia:a_block"], "a_block"),
                   (HAND, ["arffornia:orphan", "mod:iron"], ["arffornia:b"], "b")])

        # Act
        counts = [pg.Generator(g, pg.Params()).pack_items(x) for x in ("arffornia:a", "arffornia:a_block", "arffornia:b")]

        # Assert
        self.assertEqual([1, 1, 2], counts)

    def test_an_item_built_from_a_closed_cycle_prices_the_cycle_as_one_pack_item(self):
        # Arrange: p and q are only made from each other, no outside input; the flag takes p and 5 gems.
        g = graph([(HAND, ["arffornia:q"], ["arffornia:p"], "p"),
                   (HAND, ["arffornia:p"], ["arffornia:q"], "q"),
                   (HAND, ["arffornia:p"] + ["mod:gem"] * 5, ["arffornia:flag"], "flag")])

        # Act
        counts = [pg.Generator(g, pg.Params()).pack_items(x) for x in ("arffornia:p", "arffornia:q", "arffornia:flag")]

        # Assert
        self.assertEqual([1, 1, 6], counts)

    def test_an_outside_recipe_prices_an_item_before_a_closed_cycle_does(self):
        # Arrange: the flag has a cycle route (p + 5 gems) and an outside route of 20 gems.
        g = graph([(HAND, ["arffornia:q"], ["arffornia:p"], "p"),
                   (HAND, ["arffornia:p"], ["arffornia:q"], "q"),
                   (HAND, ["arffornia:p"] + ["mod:gem"] * 5, ["arffornia:flag"], "flag"),
                   (HAND, ["mod:gem"] * 20, ["arffornia:flag"], "flag_from_gems")])

        # Act
        count = pg.Generator(g, pg.Params()).pack_items("arffornia:flag")

        # Assert
        self.assertEqual(20, count)

    def test_a_part_under_a_closed_cycle_keeps_its_own_price(self):
        # Arrange: the ingot is smelted from ore and coal and unpacks from its block; p and q loop, p also takes an ingot.
        g = graph([("minecraft:smelting", ["mod:ore", "mod:coal"], ["arffornia:ingot"], "ingot_smelt"),
                   (HAND, ["arffornia:ingot_block"], ["arffornia:ingot"] * 9, "ingot_from_block"),
                   ("minecraft:crafting", ["arffornia:ingot"] * 9, ["arffornia:ingot_block"], "ingot_block"),
                   (HAND, ["arffornia:q", "arffornia:ingot"], ["arffornia:p"], "p"),
                   (HAND, ["arffornia:p"], ["arffornia:q"], "q")])

        # Act
        count = pg.Generator(g, pg.Params()).pack_items("arffornia:p")

        # Assert
        self.assertEqual(3, count)

    def test_a_delivered_part_weighs_its_pack_items_in_the_load_split(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), basics={1: ["arffornia:drive_core"]}, load_base=1000)

        # Act
        model, _, gen = pg.generate(NOYAU, params)

        # Assert
        rows = [i for m in model["milestones"] if m["stage"] == 1 for i in m["validation"]["items"]
                if i["item"] not in gen.blocks]
        delivered = sum(i["count"] * gen.pack_items(i["item"]) for i in rows)
        self.assertAlmostEqual(1000 * (1 - params.module_share), delivered, delta=25)

    def test_the_stage_load_is_reported_in_pack_items(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), basics={1: ["arffornia:drive_core"]}, load_base=1000)

        # Act
        _, stats, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertAlmostEqual(1000, stats["load"]["1"], delta=50)


class FlagshipModuleTest(unittest.TestCase):
    """Spec 026 rule N1 and work item 2: the Noyau module asks for the stage's flagship only."""

    def test_the_basics_file_names_a_flagship_per_stage(self):
        # Act
        basics, flagships = pg.load_basics({"1": {"basics": PARTS, "flagship": "arffornia:seed_core"}})

        # Assert
        self.assertEqual(({1: PARTS}, {1: "arffornia:seed_core"}), (basics, flagships))

    def test_the_old_list_form_of_the_basics_file_still_reads(self):
        # Act
        basics, flagships = pg.load_basics({"2": PARTS})

        # Assert
        self.assertEqual(({2: PARTS}, {}), (basics, flagships))

    def test_a_basics_entry_without_its_basics_is_refused(self):
        # Act, Assert
        with self.assertRaisesRegex(ValueError, "basics"):
            pg.load_basics({"1": {"flagship": "arffornia:seed_core"}})

    def test_the_module_asks_for_the_flagship_only(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), basics={2: PARTS}, flagships={2: "arffornia:seed_core"})

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual(["arffornia:seed_core"], [i["item"] for i in model["stages"][1]["module"]])

    def test_a_machine_the_module_needs_comes_no_later_than_the_module(self):
        # Arrange: the flagship needs the crusher, by far the most powerful of the three machines.
        frames = [(HAND, ["mod:iron"], ["alpha:f1"], "f1"), (HAND, ["alpha:f1"], ["alpha:f2"], "f2")]
        g = graph([*frames, (HAND, ["alpha:f2"], ["alpha:crusher"], "alpha:crusher"),
                   ("alpha:crushing", ["mod:iron"], ["mod:dust"], "dust"), (HAND, ["mod:dust"], ["arffornia:core"], "core"),
                   *((HAND, ["mod:iron"], [f"{m}:press"], f"{m}:press") for m in ("beta", "gamma")),
                   *((f"{m}:pressing", ["mod:iron"], [f"{m}:plate"], f"{m}:plate") for m in ("beta", "gamma"))],
                  machines={"alpha:crushing": "alpha:crusher", "beta:pressing": "beta:press", "gamma:pressing": "gamma:press"},
                  blocks={"alpha:crusher", "beta:press", "gamma:press"})
        params = pg.Params(stage_weights=(1, 1, 1), basics={1: ["mod:iron"]}, flagships={1: "arffornia:core"})

        # Act
        model, _, _ = pg.generate(g, params)

        # Assert
        self.assertEqual(1, unlocked(model)["alpha:crusher"]["stage"])

    def test_a_milestone_requires_the_base_route_of_a_part_not_its_alternative(self):
        # Arrange: the base route of the part goes through alpha's press, the shorter alternative needs no machine.
        g = graph([(HAND, ["mod:iron"], ["alpha:press"], "alpha:press"),
                   ("alpha:pressing", ["mod:iron"], ["arffornia:plate_pack"], "base"),
                   (HAND, ["mod:gold"], ["arffornia:plate_pack"], "shortcut"),
                   (HAND, ["mod:gold"], ["beta:mixer"], "beta:mixer"), ("beta:mixing", ["mod:gold"], ["beta:alloy"], "beta:alloy")],
                  machines={"alpha:pressing": "alpha:press", "beta:mixing": "beta:mixer"}, blocks={"alpha:press", "beta:mixer"})
        g["routes"] = {"shortcut": {"kind": "alternative"}}
        gen = pg.Generator(g, pg.Params(stage_weights=(1,), basics={1: ["arffornia:plate_pack"]}, spine=False))

        # Act
        keystones = gen.candidates()
        pack = gen.score(keystones)

        # Assert
        x = pack.index[(rg.ITEM, "arffornia:plate_pack")]
        self.assertEqual(["alpha:press"], [pack.ids[j] for j in gen.keys[x]])

    def test_the_module_divides_its_share_of_the_load_by_the_flagship_pack_items(self):
        # Arrange: stage 2 load 6,900 and stage 3 15,870; Relay Core 54 and Matrix Core 44 pack items (spec 026 sketch).
        params = pg.Params(stage_weights=(1, 1, 1), basics={2: PARTS, 3: PARTS},
                           flagships={2: "arffornia:relay_core", 3: "arffornia:matrix_core"})

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual([[{"item": "arffornia:relay_core", "count": 64}], [{"item": "arffornia:matrix_core", "count": 180}]],
                         [s["module"] for s in model["stages"][1:]])

    def test_the_module_count_is_rounded_to_two_significant_digits(self):
        # Arrange: stage 3 load 15,870, half of it over 18 pack items is 440.8.
        params = pg.Params(stage_weights=(1, 1, 1), basics={3: PARTS}, flagships={3: "arffornia:seed_core"})

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual([{"item": "arffornia:seed_core", "count": 440}], model["stages"][2]["module"])

    def test_the_stage_one_module_comes_from_the_tutorial_file(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), tutorial=(tutorial_pick(),), basics={1: PARTS},
                           flagships={1: "arffornia:seed_core"},
                           tutorial_module=({"item": "arffornia:seed_core", "count": 32},))

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual([{"item": "arffornia:seed_core", "count": 32}], model["stages"][0]["module"])


class TutorialCountsTest(unittest.TestCase):
    """Spec 026 work item 3: the tutorial file sets the parts and counts of each milestone (the ramp)."""

    def test_a_tutorial_milestone_delivers_the_parts_and_counts_of_the_file(self):
        # Arrange
        pick = tutorial_pick(parts=["arffornia:drive_core"], deliver=["mod:iron"],
                             counts={"arffornia:drive_core": 4, "mod:iron": 32})
        params = pg.Params(stage_weights=(1, 1), tutorial=(pick,), basics={1: PARTS})

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual([{"item": "arffornia:drive_core", "count": 4}, {"item": "mod:iron", "count": 32}],
                         unlocked(model)["beta:basic_tank"]["validation"]["items"])

    def test_a_count_for_an_item_the_milestone_does_not_deliver_is_refused(self):
        # Arrange
        pick = tutorial_pick(parts=["arffornia:drive_core"], deliver=[], counts={"arffornia:drive_core": 4, "mod:gold": 32})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "mod:gold"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_a_delivered_item_without_a_count_is_refused_once_the_milestone_sets_counts(self):
        # Arrange
        pick = tutorial_pick(parts=["arffornia:drive_core"], deliver=["mod:iron"], counts={"arffornia:drive_core": 4})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "mod:iron"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_a_count_below_one_is_refused(self):
        # Arrange
        pick = tutorial_pick(parts=[], deliver=["mod:iron"], counts={"mod:iron": 0})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "mod:iron"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_another_format_is_refused(self):
        # Act, Assert
        with self.assertRaisesRegex(ValueError, "format"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/2", "milestones": []})

    def test_fixed_counts_come_off_the_stage_share_first(self):
        # Arrange: stage 1 load 1,000, module share 0.5; the first milestone fixes 4 Drive Cores and 32 iron (44 pack
        # items), so the second milestone's only material shares the other 456.
        fixed = tutorial_pick(parts=["arffornia:drive_core"], deliver=["mod:iron"],
                              counts={"arffornia:drive_core": 4, "mod:iron": 32})
        free = {"key": "second", "title": {"en": "Second"}, "unlocks": ["beta:mixer"], "parts": [],
                "deliver": ["mod:redstone"]}
        params = pg.Params(stage_weights=(1, 1), tutorial=(fixed, free), load_base=1000,
                           tutorial_module=({"item": "arffornia:seed_core", "count": 32},))

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual([{"item": "mod:redstone", "count": 460}], unlocked(model)["beta:mixer"]["validation"]["items"])

    def test_counts_without_parts_are_refused(self):
        # Arrange
        pick = tutorial_pick(deliver=["mod:iron"], counts={"mod:iron": 32})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "parts"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_counts_without_a_deliver_list_are_refused(self):
        # Arrange
        pick = tutorial_pick(parts=["arffornia:drive_core"], counts={"arffornia:drive_core": 4})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "deliver"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_a_count_that_is_not_a_whole_number_is_refused(self):
        # Arrange
        pick = tutorial_pick(parts=[], deliver=["mod:iron"], counts={"mod:iron": True})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "mod:iron"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_counts_given_as_a_list_are_refused(self):
        # Arrange
        pick = tutorial_pick(parts=[], deliver=["mod:iron"], counts=[{"item": "mod:iron", "count": 32}])

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "counts"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_a_milestone_with_counts_and_an_empty_deliver_list_delivers_only_its_counted_parts(self):
        # Arrange
        pick = tutorial_pick(parts=["arffornia:drive_core"], deliver=[], counts={"arffornia:drive_core": 4})
        params = pg.Params(stage_weights=(1, 1), tutorial=(pick,), basics={1: PARTS})

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        self.assertEqual([{"item": "arffornia:drive_core", "count": 4}],
                         unlocked(model)["beta:basic_tank"]["validation"]["items"])

    def test_counts_that_deliver_nothing_are_refused(self):
        # Arrange
        pick = tutorial_pick(parts=[], deliver=[], counts={})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "at least one item"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_a_part_that_is_not_an_item_id_is_refused(self):
        # Arrange
        pick = tutorial_pick(parts=[{"item": "arffornia:drive_core"}], deliver=[], counts={"arffornia:drive_core": 4})

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "parts"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_null_counts_are_refused(self):
        # Arrange
        pick = tutorial_pick(parts=[], deliver=["mod:iron"], counts=None)

        # Act, Assert
        with self.assertRaisesRegex(ValueError, "counts"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [pick]})

    def test_a_module_given_as_a_list_is_refused(self):
        # Act, Assert
        with self.assertRaisesRegex(ValueError, "module"):
            pg.load_tutorial({"format": "arffornia.progression-tutorial/1", "milestones": [],
                              "module": [{"item": "arffornia:seed_core", "count": 32}]})

    def test_a_milestone_without_counts_keeps_the_computed_split(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), tutorial=(tutorial_pick(deliver=["mod:iron"]),), basics={1: PARTS})

        # Act
        model, _, _ = pg.generate(NOYAU, params)

        # Assert
        counts = [i["count"] for i in unlocked(model)["beta:basic_tank"]["validation"]["items"]]
        self.assertTrue(all(c > 32 for c in counts), counts)


class Stage1FilesTest(unittest.TestCase):
    """Snapshot of spec 026 "Stage 1 numbers" with spec 028's Water power: the checked-in tutorial and basics files give
    the pages' deliveries."""

    EXPECTED = [
        ("first_power", {"arffornia:drive_core": 4, "create:andesite_alloy": 32}, 44),
        ("water_power", {"arffornia:tarred_plank": 16, "create:shaft": 4}, 20),
        ("first_automation", {"arffornia:drive_core": 8, "arffornia:osmium_lattice": 8, "create:shaft": 1}, 57),
        ("first_electricity", {"arffornia:osmium_lattice": 12, "arffornia:charged_lens": 12, "create:iron_sheet": 32}, 128),
        ("ore_doubling", {"arffornia:drive_core": 16, "arffornia:osmium_lattice": 16, "mekanism:ingot_osmium": 64}, 176),
        ("first_storage", {"arffornia:osmium_lattice": 16, "arffornia:charged_lens": 16, "mekanism:dust_osmium": 64}, 192),
        ("first_farm", {"arffornia:charged_lens": 16, "arffornia:drive_core": 16,
                        "mysticalagriculture:inferium_essence": 32}, 144),
    ]

    def setUp(self):
        raw = json.loads((SPEC_017 / "stage1-tutorial.json").read_text(encoding="utf-8"))
        self.milestones, self.module = pg.load_tutorial(raw)
        self.basics, self.flagships = pg.load_basics(json.loads((SPEC_017 / "basics.json").read_text(encoding="utf-8")))
        self.gen = pg.Generator(NOYAU, pg.Params())

    def test_each_milestone_asks_the_parts_and_counts_of_the_spec(self):
        # Act
        asked = [(m["key"], m["counts"]) for m in self.milestones]

        # Assert
        self.assertEqual([(key, counts) for key, counts, _ in self.EXPECTED], asked)

    def test_each_milestone_costs_the_pack_items_of_the_spec(self):
        # Act
        costs = [sum(n * self.gen.pack_items(x) for x, n in m["counts"].items()) for m in self.milestones]

        # Assert
        self.assertEqual([cost for _, _, cost in self.EXPECTED], costs)

    def test_the_module_is_32_seed_cores_the_flagship_of_stage_one(self):
        # Act
        module = (self.module, self.flagships[1])

        # Assert
        self.assertEqual(([{"item": "arffornia:seed_core", "count": 32}], "arffornia:seed_core"), module)

    def test_stage_one_costs_about_1300_pack_items(self):
        # Act
        total = (sum(n * self.gen.pack_items(x) for m in self.milestones for x, n in m["counts"].items())
                 + sum(i["count"] * self.gen.pack_items(i["item"]) for i in self.module))

        # Assert
        self.assertEqual(1337, total)

    def test_the_generated_stage_one_delivers_the_table_of_the_spec(self):
        # Arrange
        params = pg.Params(stage_weights=(1, 1), tutorial=self.milestones, tutorial_module=tuple(self.module),
                           basics=self.basics, flagships=self.flagships)

        # Act
        model, stats, _ = pg.generate(NOYAU, params)

        # Assert
        generated = [(m["key"], {i["item"]: i["count"] for i in m["validation"]["items"]})
                     for m in model["milestones"] if m["stage"] == 1]
        self.assertEqual(([(f"tutorial/{key}", counts) for key, counts, _ in self.EXPECTED],
                          [{"item": "arffornia:seed_core", "count": 32}], 1337),
                         (generated, model["stages"][0]["module"], stats["load"]["1"]))

    def test_stages_two_and_three_name_their_flagships(self):
        # Act
        flagships = (self.flagships.get(2), self.flagships.get(3))

        # Assert
        self.assertEqual(("arffornia:relay_core", "arffornia:matrix_core"), flagships)


class ModuleVerdictTest(unittest.TestCase):
    def test_the_verdict_flags_a_module_too_early(self):
        # Arrange
        finding = {"severity": "error", "code": "module_too_early", "message": "x"}
        checks = {"summary": {"by_code": {}}, "stages": {"2": {"badge": "error", "findings": [finding]}}}

        # Act
        problems = pg.verdict(checks)

        # Assert
        self.assertEqual(["module_too_early: stage 2"], problems)

    def test_the_verdict_still_names_a_stage_below_its_threshold(self):
        # Arrange
        finding = {"severity": "error", "code": "threshold_unreachable", "message": "x"}
        checks = {"summary": {"by_code": {}}, "stages": {"3": {"badge": "error", "findings": [finding]}}}

        # Act
        problems = pg.verdict(checks)

        # Assert
        self.assertEqual(["stages below their threshold: 3"], problems)


if __name__ == "__main__":
    unittest.main()
