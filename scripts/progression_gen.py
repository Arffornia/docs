#!/usr/bin/env python3
"""Progression graph generator, deterministic part (spec 017, initiative #28). Stdlib only.

  python3 scripts/progression_gen.py <graph.json> -o proposal.json [--checks checks.json]
      [--report report.md] [--compare model.json] [--stages 11] [--max-unlocks 4] ...
  python3 scripts/progression_gen.py <graph.json> -o model.json --pin slice.json [--tutorial tutorial.json] [--tags tags.json]

Reads the compact recipe graph of `recipe_graph.py compact`, finds the keystones of every mod (its
machines and the assembled items that build machines and blocks), scores their power, places them
on stages and groups them into milestones, one graph per mod, plus a short tutorial on stage 1. Writes a draft snapshot that follows
progression-model.schema.json, then runs the editor checks of progression_check.py on it (lint of
spec 017 and completability). Design: docs/specs/017-progression-model/generator.md.
Exit code 1 when the proposal has an error badge, a leak or a cycle.
"""
from __future__ import annotations

import argparse
import collections
import heapq
import importlib.util
import itertools
import json
import math
import pathlib
import re
import sys
from dataclasses import dataclass, field

import alternatives
import progression
import progression_check
import recipe_graph as rg

ASSEMBLY_TYPES = frozenset({"minecraft:crafting", rg.INVENTORY, "minecraft:smithing", "create:mechanical_crafting",
                            "immersiveengineering:blueprint"})
# Namespaces that never get a graph: vanilla, the hub itself, and mods whose blocks are decoration or
# world generation. Their blocks do not count as "machines or blocks built by a keystone" either.
EXCLUDED_MODS = frozenset({"minecraft", "arffornia", "c", "neoforge"})
DECORATIVE_MODS = frozenset({
    "chipped", "rechiseled", "productivetrees", "regions_unexplored", "natures_spirit", "biomesoplenty", "createcasing",
    "handcrafted", "framedblocks", "simplylight", "domum_ornamentum", "xycraft_override", "statues", "geore", "jaopca",
    "glassential", "cookingforblockheads",
})
TIER_WORDS = {"basic": 0, "simple": 0, "primitive": 0, "starter": 0, "advanced": 1, "improved": 1, "reinforced": 1,
              "hardened": 1, "elite": 2, "superior": 2, "ultimate": 3, "absolute": 3, "supreme": 4}
SIZE = re.compile(r"^(\d+)([kmb])$")
# Endgame goals the owner's graphs lock as late milestones: the key block of a multiblock structure (reactor, SPS,
# turbine, induction matrix) and endgame equipment. Neither builds other blocks, so no other role finds them.
STRUCTURE = re.compile(r"(?:^|_)(reactor|fission|fusion|sps|turbine|boiler|induction|antimatter)(?:_\w+)?_(casing|controller)$")
EQUIPMENT = re.compile(r"^(jetpack|exo_jetpack|mekasuit|meka_tool|atomic_disassembler)(?:_|$)")
# Placed blocks are delivered in small counts (design rules D3): only materials and intermediates follow the load.
MACHINE_MAX, PLACED_MAX = 4, 16
# Curated names sit under icons in the viewer (milestone-names.json).
NAME_MAX, DESCRIPTION_MAX = 28, 90
NUMBERED = re.compile(r"^(?:t|tier|mk|lvl|level)(\d+)$")
STAGED = "arffornia:staged"
# Why an original has no codec JSON, by namespace, for the report.
NO_JSON = {"ironjetpacks": "Iron Jetpacks builds its recipes in code (Cucumber's DynamicRecipeManager, after the datapack "
                           "recipes), so a wrapper at the same id would duplicate the recipe key"}


# A mod without an entry in the tags file is tagged magic when it owns a recipe type named like a ritual, an altar
# or a spell.
MAGIC_TYPE = re.compile(r"ritual|altar|apparatus|imbuement|infusion|spell|glyph|spirit|mana|arcane|sacrific|cauldron")
# Items made only by such recipes take hand steps: they are delivered in small counts.
HAND_TYPE = MAGIC_TYPE
# Building variants and material blocks: they never make a mod stronger.
BUILDING_SHAPE = re.compile(r"_(stairs|slab|wall|fence|fence_gate|pane|button|pressure_plate|door|trapdoor|carpet"
                            r"|bricks?|tiles?|pillar|planks|glass|lamp)$|:(chiseled|polished|cut|smooth|cracked|mossy)_")
WEIGHT_MASS, WEIGHT_ASSEMBLED, WEIGHT_HAND = 1.0, 0.25, 0.02
# Thresholds of design-rules.md answered by Brian (docs#81, 28 Nov 2026), defaults of the design lints.
DESIGN_THRESHOLDS = {
    "curve_hours": [1.5, 4, 7, 5, 8, 10, 7, 10, 12, 8, 14],
    "graph_share_max": "1 - stage threshold",
    "hand_share_max": {"1": None, "2": 0.5, "3": 0.3, "4-6": 0.15, "7+": 0.05},
    "afk_cap_hours_per_module": 72,
    "catalyst_max_per_line": 16,
    "catalyst_per_components": 64,
}
CATALYST_MAX = DESIGN_THRESHOLDS["catalyst_max_per_line"]


@dataclass
class Params:
    stage_weights: tuple[float, ...] = (12, 24, 28, 28, 26, 24, 20, 16, 12, 10, 8)
    tutorial: tuple[dict, ...] = ()
    spine: bool = True
    magic_from: int = 2
    max_unlocks: int = 4
    shared_min: int = 3
    max_per_mod: int = 40
    max_per_big_mod: int = 60
    big_mod: int = 80
    weight_tier: float = 3.0
    weight_reach: float = 0.5
    load_base: float = 3000
    load_growth: float = 2.3
    module_share: float = 0.5
    basics_per_milestone: int = 2
    basics: dict[int, list[str]] = field(default_factory=dict)
    flagships: dict[int, str] = field(default_factory=dict)
    tutorial_module: tuple[dict, ...] = ()
    exclude: frozenset[str] = frozenset()
    tags: dict[str, tuple[str, ...]] = field(default_factory=dict)
    mod_names: dict[str, str] = field(default_factory=dict)
    names: dict[str, dict] = field(default_factory=dict)
    # Spec 029: display categories and machine catalogue, written only with `emit_029` (readers first, step b3).
    categories: dict = field(default_factory=dict)
    catalogue: dict = field(default_factory=dict)
    emit_029: bool = False

    @property
    def stages(self) -> int:
        return len(self.stage_weights)

    def load(self, stage: int) -> float:
        """Pack items delivered over a whole stage, milestones and Noyau module together (Brian, 28 Nov 2026;
        spec 026 Q2: the unit is the pack item)."""
        return self.load_base * self.load_growth ** (stage - 1)

    def has_module(self, stage: int) -> bool:
        return bool(self.basics.get(stage) or self.flagships.get(stage) or (stage == 1 and self.tutorial_module))


TUTORIAL_FORMAT = "arffornia.progression-tutorial/1"


def load_basics(raw: dict) -> tuple[dict[int, list[str]], dict[int, str]]:
    """The basics file: `{"<stage>": {"basics": [...], "flagship": "<item>"}}`, or the older `{"<stage>": [...]}`."""
    basics, flagships = {}, {}
    for key, entry in raw.items():
        stage = int(key)
        if isinstance(entry, list):
            basics[stage] = entry
            continue
        if not isinstance(entry, dict) or not isinstance(entry.get("basics"), list):
            raise ValueError(f"basics file, stage {key}: expected a list or an object with a basics list")
        basics[stage] = entry["basics"]
        if entry.get("flagship"):
            flagships[stage] = entry["flagship"]
    return basics, flagships


def load_tutorial(raw: dict) -> tuple[tuple[dict, ...], list[dict]]:
    """The stage 1 tutorial file: its milestones and its Noyau module. A milestone may name the `parts` it asks
    (instead of the basics in turn) and fix `counts` per item. A milestone with counts states both `parts` and
    `deliver` (either may be empty) and delivers exactly those items, so the generator adds no basic or
    intermediate the counts do not cover."""
    if raw.get("format") != TUTORIAL_FORMAT:
        raise ValueError(f"tutorial file: format {raw.get('format')!r}, expected {TUTORIAL_FORMAT}")
    for m in raw["milestones"]:
        if "counts" not in m:
            continue
        counts = m["counts"]
        where = f"tutorial {m.get('key')}"
        if not isinstance(counts, dict):
            raise ValueError(f"{where}: counts must be an object of item to count")
        for name in ("parts", "deliver"):
            if not isinstance(m.get(name), list) or not all(isinstance(x, str) for x in m[name]):
                raise ValueError(f"{where}: a milestone with counts needs a {name} list of item ids (it may be empty)")
        if not m["parts"] and not m["deliver"]:
            raise ValueError(f"{where}: a milestone with counts must deliver at least one item")
        wrong = sorted(set(counts) ^ (set(m["parts"]) | set(m["deliver"]))) + _bad_counts(counts)
        if wrong:
            raise ValueError(f"{where}: counts must give a whole count of at least 1 for every item it "
                             f"delivers and nothing else: {', '.join(wrong)}")
    module = raw.get("module") or {}
    if not isinstance(module, dict):
        raise ValueError("tutorial module: must be an object of item to count")
    wrong = _bad_counts(module)
    if wrong:
        raise ValueError(f"tutorial module: counts must be whole and at least 1: {', '.join(wrong)}")
    return tuple(raw["milestones"]), [{"item": x, "count": n} for x, n in module.items()]


def _bad_counts(counts: dict) -> list[str]:
    # JSON true is a Python int: only a real integer is a count.
    return sorted(x for x, n in counts.items() if type(n) is not int or n < 1)


@dataclass
class Keystone:
    item: str
    mod: str
    reasons: list[str]
    originals: list[str]
    recipe: str = ""
    ingredients: list[tuple[str, int]] = field(default_factory=list)
    depth: int = 0
    reach: int = 0
    tier: int = 0
    family: str = ""
    kin: str = ""
    goal: str = ""
    needs: frozenset[str] = frozenset()
    direct: frozenset[str] = frozenset()
    layer: int = 0
    score: float = 0.0
    stage: int = 1
    tutorial: str = ""
    why_stage: list[str] = field(default_factory=list)


def mod_of(item: str) -> str:
    return item.split(":", 1)[0]


def tier_and_family(item: str) -> tuple[int, str]:
    """Tier words and sizes in the item path (basic/advanced/elite, 1k/4k/16k, t2, mk3); the rest is its family."""
    tokens = item.split(":", 1)[1].split("/")[-1].split("_")
    tier, rest = 0, []
    for i, token in enumerate(tokens):
        size = SIZE.match(token)
        numbered = NUMBERED.match(token)
        if token in TIER_WORDS:
            tier = max(tier, TIER_WORDS[token])
        elif size:
            value = int(size.group(1)) * {"k": 1, "m": 1024, "b": 1 / 64}[size.group(2)]
            tier = max(tier, round(math.log(max(value, 1), 4)))
        elif numbered:
            tier = max(tier, int(numbered.group(1)))
        elif token == "tier" and i + 1 < len(tokens) and tokens[i + 1].isdigit():
            continue
        elif token.isdigit() and i > 0 and tokens[i - 1] == "tier":
            tier = max(tier, int(token))
        else:
            rest.append(token)
    return tier, "_".join(rest)


def goal_of(item: str) -> str:
    """`structure:<word>` for the key block of an endgame multiblock, `equipment:<word>` for endgame gear, else ''."""
    path = item.split(":", 1)[1].split("/")[-1]
    for kind, pattern in (("structure", STRUCTURE), ("equipment", EQUIPMENT)):
        match = pattern.search(path)
        if match:
            return f"{kind}:{match.group(1)}"
    return ""


def kin_of(family: str) -> str:
    """Ladders of one mod that end with the same word are one kin (smelting_factory, crushing_factory: factory;
    fluid_tank, chemical_tank: tank): the cap keeps or cuts them together and their same-tier steps share a stage."""
    return family.rsplit("_", 1)[-1] or family


def ladders(items: dict[str, tuple[int, str]]) -> dict[tuple[str, str], dict[str, int]]:
    """Tier families: items of one mod with the same family name and at least two tiers, one above the first
    (basic, advanced, elite, ultimate; 1k, 4k; mk1, mk2). Values: item -> tier."""
    groups: dict[tuple[str, str], dict[str, int]] = collections.defaultdict(dict)
    for x, (tier, family) in items.items():
        groups[(mod_of(x), family)][x] = tier
    return {key: steps for key, steps in groups.items()
            if len(set(steps.values())) >= 2 and max(steps.values()) >= 1}


def routes(pack: rg.Pack, open_first: frozenset[int] = frozenset()) -> tuple[list[int], list[frozenset[int]]]:
    """With every recipe enabled: the depth of each item (recipe steps on its shallowest route, -1 when out of
    reach) and the gated items that route goes through, the item itself included. The items of `open_first` (the
    tutorial's unlocks) count as raw resources, so a route through them comes before one through another machine."""
    n, empty = len(pack.ids), frozenset()
    depth, keys = [-1] * n, [empty] * n
    missing = [len(s) for s in pack.slots]
    satisfied = bytearray(pack.n_slots)
    recipe_depth, recipe_keys = [0] * len(pack.slots), [empty] * len(pack.slots)
    heap = [(0, x, -1) for x in {*pack.world, *open_first}]
    heapq.heapify(heap)
    while heap:
        d, x, via = heapq.heappop(heap)
        if depth[x] >= 0:
            continue
        depth[x] = d
        k = recipe_keys[via] if via >= 0 else empty
        if x in pack.gated:
            k = k | {x}
        keys[x] = k
        for r, s in pack.uses[x]:
            if satisfied[s]:
                continue
            satisfied[s] = 1
            recipe_depth[r] = max(recipe_depth[r], d)
            if k:
                recipe_keys[r] = recipe_keys[r] | k
            missing[r] -= 1
            if missing[r] == 0:
                for o in pack.outputs[r]:
                    if depth[o] < 0:
                        heapq.heappush(heap, (recipe_depth[r] + 1, o, r))
    return depth, keys


class Generator:
    def __init__(self, graph: dict, params: Params):
        self.graph, self.params = graph, params
        self.ids = [e[0] for e in graph["entries"]]
        self.kind = [e[1] for e in graph["entries"]]
        self.alts = [[self.ids[i] for i in a] for a in graph["alts"]]
        self.types = [row[0] for row in graph["types"]]
        self.machines = {self.ids[i] for row in graph["types"] for i in row[1]}
        self.blocks = set(graph.get("blocks", [])) | self.machines
        self.tag_of: dict[frozenset[str], str] = {}
        for tag, members in sorted(graph.get("tags", {}).items(), key=lambda kv: (len(kv[0]), kv[0])):
            self.tag_of.setdefault(frozenset(members), tag)
        self.capped: dict[str, tuple[int, int]] = {}
        self.why_not: dict[str, str] = {}
        if "crafting_json" not in graph:
            raise ValueError("the recipe graph has no crafting_json: compact the dump again with this recipe_graph.py")
        self.crafting_json: dict[str, dict] = graph["crafting_json"]
        self.mod_namespaces = {mod_of(x) for x, kind in zip(self.ids, self.kind) if kind == rg.ITEM} | {"minecraft"}
        self.unwrappable: list[dict] = []
        ritual_mods = {mod_of(t) for t in self.types if MAGIC_TYPE.search(t.split(":", 1)[-1])}
        self.untagged = sorted(ritual_mods - set(params.tags))
        self.tags = {mod: tuple(sorted(tags)) for mod, tags in params.tags.items()}
        self.tags.update((mod, ("magic",)) for mod in self.untagged)
        self.magic = {mod for mod, tags in self.tags.items() if "magic" in tags}
        self._pack_items: dict[str, float] = {}
        self.alternatives = {rid for rid, r in graph.get("routes", {}).items() if r.get("kind") == "alternative"}
        self.producers: dict[str, list[list]] = collections.defaultdict(list)
        for row in graph["recipes"]:
            for out in row[2]:
                for o in self.alts[out[0]]:
                    self.producers[o].append(row)

    def pack_items(self, item: str, visiting: frozenset[str] = frozenset(), closed: bool = False) -> float:
        """Spec 026 rule N5: items of other mods or vanilla an Arffornia item consumes, counted down through every
        Arffornia part, per item made. The hand recipe sets it: it is the route every player has (rule N3), while
        the cheaper machine routes open during the stage. A recipe that loops back to an item being priced (a
        storage block and its unpacking) is no route; an item with no recipe counts as one pack item. When no
        route is left, the item hangs on a closed cycle (items made only from each other): the walk is redone with
        `closed`, where an input that loops back counts as one pack item, like an item with no recipe."""
        if mod_of(item) != "arffornia":
            return 1
        if not visiting and item in self._pack_items:
            return self._pack_items[item]
        # Spec 029 X12: counts are priced on base routes; an alternative never makes a stage cheaper on paper.
        rows = [r for r in self.producers.get(item, []) if r[3] not in self.alternatives]
        if not rows:
            return 1
        inside = visiting | {item}
        assembly = [r for r in rows if self.types[r[0]] in ASSEMBLY_TYPES]
        machine = [r for r in rows if self.types[r[0]] not in ASSEMBLY_TYPES]
        # When every hand route loops back (an ingot whose only crafting recipe unpacks its own block), the machine
        # routes price it.
        value = self._route_cost(item, assembly, inside, closed)
        if math.isinf(value):
            value = self._route_cost(item, machine, inside, closed)
        if not visiting:
            # Inside a strict walk, an item whose every recipe loops back stays infinite: it is no cheaper route.
            if math.isinf(value):
                # Rounded: a cycle through a storage block divides by 9 then multiplies back (1.0000000000000002).
                value = round(self.pack_items(item, frozenset({item}), closed=True), 9)
            self._pack_items[item] = value
        return value

    def _route_cost(self, item: str, rows: list[list], inside: frozenset[str], closed: bool) -> float:
        """Cheapest pack items per item made over `rows`; infinite when none of them is a route."""
        best = math.inf
        for _, inputs, outputs, _ in rows:
            made = sum(o[1] for o in outputs if item in self.alts[o[0]]) or 1
            cost = 0.0
            for slot in inputs:
                options = [x for x in self.alts[slot[0]] if x not in inside]
                # A fluid or chemical slot states millibuckets: it counts as one pack item, like the dust behind it.
                count = slot[1] if slot[2] == rg.ITEM else 1
                if options:
                    cost += count * min(self._input_cost(x, inside, closed) for x in options)
                elif closed:
                    cost += count
                else:
                    cost = math.inf
                    break
            best = min(best, cost / made)
        return best

    def _input_cost(self, x: str, inside: frozenset[str], closed: bool) -> float:
        # Only the cycle itself is priced loosely: an input with a real route keeps it, or a storage block loop
        # below the cycle would come out cheaper than its machine route.
        value = self.pack_items(x, inside)
        return self.pack_items(x, inside, closed=True) if closed and math.isinf(value) else value

    def excluded(self, mod: str) -> bool:
        return mod in EXCLUDED_MODS or mod in DECORATIVE_MODS or mod in self.params.exclude

    def candidates(self) -> dict[str, Keystone]:
        """Assembled items (every recipe that makes them is a crafting-like assembly, so no machine produces them)
        that are a machine, a single-item ingredient of another mod's machine or block or of enough blocks of
        their own mod, or a step above the first of a tier ladder (advanced, elite, 4k, 16k...)."""
        base = rg.Pack(self.graph, {"milestones": []})
        start = base.reach(frozenset())
        world = set(base.world)
        storage_blocks = {x for tag, members in self.graph.get("tags", {}).items()
                          if tag.startswith("c:storage_blocks") for x in members}
        # Grown essences and block drops come from sources a recipe ban cannot remove.
        world |= {x for r, rid in enumerate(base.recipe_ids) if rid.startswith(("grow:", "source:"))
                  for x in base.outputs[r]}
        builds: dict[str, set[str]] = collections.defaultdict(set)
        for type_idx, inputs, outputs, _ in self.graph["recipes"]:
            if self.types[type_idx] not in ASSEMBLY_TYPES:
                continue
            made = {o for out in outputs for o in self.alts[out[0]]
                    if o in self.blocks and not self.excluded(mod_of(o)) and not BUILDING_SHAPE.search(o)}
            for slot in inputs:
                alternatives = self.alts[slot[0]]
                if len(alternatives) == 1 and slot[2] == rg.ITEM:
                    builds[alternatives[0]] |= made - {alternatives[0]}
        candidates: dict[str, Keystone] = {}
        for x, rows in self.producers.items():
            mod = mod_of(x)
            idx = base.index.get((rg.ITEM, x))
            machine_types = sorted({self.types[row[0]] for row in rows} - ASSEMBLY_TYPES)
            if self.excluded(mod):
                self.why_not[x] = "excluded mod"
            elif idx is None or idx in world:
                self.why_not[x] = "world resource"
            elif not start[idx]:
                self.why_not[x] = "never craftable from the start"
            elif rg.NEVER_WORLD.search(x) or x in storage_blocks or BUILDING_SHAPE.search(x):
                self.why_not[x] = "material block or building variant"
            elif machine_types:
                self.why_not[x] = "made by a machine: " + ", ".join(machine_types)
            if x in self.why_not:
                continue
            other = sorted({mod_of(o) for o in builds[x]} - {mod})
            own = sum(mod_of(o) == mod for o in builds[x])
            reasons = (["machine"] if x in self.machines else []) + [f"builds:{m}" for m in other]
            if own >= self.params.shared_min:
                reasons.append(f"shared:{own}")
            goal = goal_of(x)
            if goal:
                reasons.append("goal")
            candidates[x] = Keystone(x, mod, reasons, sorted({row[3] for row in rows}), goal=goal)
        # A step above the first is a keystone; the first step too when its ladder has three tiers or more, so the
        # basic factories and cables are gated like the hand graphs gate them.
        tiers = {x: tier_and_family(x) for x in candidates}
        for x, (tier, _) in tiers.items():
            if tier >= 1:
                candidates[x].reasons.append("tier")
        for (mod, family), steps in ladders(tiers).items():
            tall = len(set(steps.values())) >= 3
            for x, tier in steps.items():
                candidates[x].kin = f"{mod}:{kin_of(family)}"
                if tier == 0 and tall:
                    candidates[x].reasons.append("ladder_base")
        picks = {x: m["key"] for m in self.params.tutorial for x in m["unlocks"]}
        for x, key in picks.items():
            if x not in candidates:
                raise ValueError(f"tutorial {key}: {x} cannot be a tutorial unlock: "
                                 f"{self.why_not.get(x, 'no recipe makes it')}")
            candidates[x].reasons.append("tutorial")
            candidates[x].tutorial = key
        for x, k in candidates.items():
            if not k.reasons:
                self.why_not[x] = "no role: not a machine, builds no other mod's block, too few of its own, no tier step"
                continue
            why = self._unwrappable(self.producers[x])
            if why and k.tutorial:
                raise ValueError(f"tutorial {k.tutorial}: {x} cannot be a tutorial unlock: {why}")
            if why:
                self.why_not[x] = "the milestone lock cannot wrap it: " + why
                self.unwrappable.append({"item": x, "reasons": k.reasons, "why": why})
        found = {x: k for x, k in candidates.items() if k.reasons and x not in self.why_not}
        by_mod: dict[str, list[Keystone]] = collections.defaultdict(list)
        for k in found.values():
            by_mod[k.mod].append(k)
        kept = {}
        for mod, rows in by_mod.items():
            # The cap counts units: a kin of ladders (every tier of every factory) or a goal group is one unit,
            # kept or cut whole, so the cap never splits a family.
            units: dict[str, list[Keystone]] = collections.defaultdict(list)
            for k in rows:
                units[k.kin or (k.goal and f"{mod}:{k.goal}") or k.item].append(k)

            def rank(unit: list[Keystone]) -> tuple:
                return (-any(k.tutorial for k in unit), -any("machine" in k.reasons for k in unit),
                        -any(k.goal for k in unit), -max(len(builds[k.item]) for k in unit), min(k.item for k in unit))

            ordered = sorted(units.values(), key=rank)
            limit = self.params.max_per_mod
            if self.params.max_per_big_mod and len(rows) > self.params.big_mod:
                limit = self.params.max_per_big_mod
            for position, unit in enumerate(ordered, start=1):
                if position <= limit:
                    kept.update((k.item, k) for k in unit)
                    continue
                for k in unit:
                    self.why_not[k.item] = (f"cut by the cap: unit {position} of {len(ordered)} of {mod} "
                                            f"({len(unit)} keystone{'s' if len(unit) > 1 else ''}), cap {limit} units "
                                            f"(tutorial, machines, goals first, then by blocks built: "
                                            f"it builds {len(builds[k.item])})")
            self.capped[mod] = (min(len(ordered), limit), len(ordered))
        self._choose_recipes(kept, base)
        for x, k in kept.items():
            if not k.ingredients:
                self.why_not[x] = "no original recipe whose ingredients a player can reach"
        return {x: k for x, k in kept.items() if k.ingredients}

    def _unwrappable(self, rows: list[list]) -> str:
        """Why the `arffornia:staged` lock cannot keep every original of an item, '' when it can. It wraps crafting
        recipes only (a mechanical crafter or a blueprint has no player to lock), and needs the original's codec
        JSON to write it verbatim."""
        for type_idx, _, _, recipe_id in sorted(rows, key=lambda row: row[3]):
            rtype = self.types[type_idx]
            if rtype not in rg.CRAFTING:
                return f"original {recipe_id} is a {rtype} recipe; the lock wraps crafting recipes only"
            if recipe_id not in self.crafting_json:
                why = NO_JSON.get(mod_of(recipe_id))
                return f"original {recipe_id} has no codec JSON in the dump" + (f": {why}" if why else "")
            if str(self.crafting_json[recipe_id].get("type", "")).startswith("kubejs:"):
                return (f"original {recipe_id} is added by a KubeJS script after the datapack recipes, so a wrapper "
                        "at its id would not hold")
            if mod_of(recipe_id) not in self.mod_namespaces:
                return (f"original {recipe_id} sits under a namespace no mod owns, so a KubeJS script or another "
                        "datapack adds it and a wrapper at its id would race it")
        return ""

    def _choose_recipes(self, keystones: dict[str, Keystone], base: rg.Pack) -> None:
        """The ingredients of a keystone's shallowest original recipe: the milestone's intermediate delivery is
        picked among them."""
        depth, _ = routes(base)

        def item_depth(x: str) -> int:
            i = base.index.get((rg.ITEM, x))
            return depth[i] if i is not None and depth[i] >= 0 else 1 << 30

        for k in keystones.values():
            best = None
            for _, inputs, _, recipe_id in self.producers[k.item]:
                slots = [self.alts[s[0]] for s in inputs if s[2] == rg.ITEM and self.alts[s[0]]]
                if not slots or any(k.item in alternatives for alternatives in slots):
                    continue
                cost = max(min(item_depth(a) for a in alternatives) for alternatives in slots)
                if cost < 1 << 30 and (best is None or (cost, recipe_id) < best[0]):
                    best = ((cost, recipe_id), slots)
            if best is None:
                continue
            k.recipe = best[0][1]
            counts: dict[str, int] = {}
            for alternatives in best[1]:
                tag = self.tag_of.get(frozenset(alternatives)) if len(alternatives) > 1 else None
                name = "#" + tag if tag else min(alternatives, key=lambda a: (item_depth(a), a))
                counts[name] = counts.get(name, 0) + 1
            k.ingredients = list(counts.items())

    def gated_model(self, keystones: dict[str, Keystone]) -> dict:
        return {"milestones": [{"key": "all", "graph": "all", "stage": 1, "requires": [], "validation": None,
                                "unlocks": [unlock(k, "all", self.crafting_json)
                                            for k in sorted(keystones.values(), key=lambda k: k.item)]}]}

    def score(self, keystones: dict[str, Keystone]) -> rg.Pack:
        """Drops keystones that gating makes unreachable, then fills depth, needs, reach, tier and score."""
        for _ in range(4):
            # Spec 029: an alternative is never mandatory, so what an item needs is read on base routes.
            pack = rg.Pack(self.graph, self.gated_model(keystones), base_only=True)
            depth, keys = routes(pack)
            lost = [x for x in keystones if depth[pack.index[(rg.ITEM, x)]] < 0]
            if not lost:
                break
            for x in lost:
                del keystones[x]
                self.why_not[x] = "unreachable once the recipes of the gated items are banned"
        reach = collections.Counter()
        for i, k in enumerate(keys):
            if depth[i] >= 0 and not self.excluded(mod_of(pack.ids[i])):
                reach.update(j for j in k if j != i)
        for x, k in keystones.items():
            i = pack.index[(rg.ITEM, x)]
            k.depth, k.reach = depth[i], reach[i]
            k.needs = frozenset(pack.ids[j] for j in keys[i] if j != i)
            k.tier, k.family = tier_and_family(x)
            k.score = k.depth + self.params.weight_tier * k.tier + self.params.weight_reach * math.log2(1 + k.reach)
        keys = self._tutorial_routes(keystones, pack, keys)
        for k in sorted(keystones.values(), key=lambda k: (len(k.needs), k.depth, k.item)):
            k.direct = k.needs - {n for j in k.needs for n in keystones[j].needs}
            k.layer = 1 + max((keystones[j].layer for j in k.direct), default=-1)
        self.pack, self.depth, self.keys = pack, depth, keys
        return pack

    def _tutorial_routes(self, keystones: dict[str, Keystone], pack: rg.Pack,
                         keys: list[frozenset[int]]) -> list[frozenset[int]]:
        """Stage 1 opens the tutorial's picks and only the machines they cannot do without: of those on their
        shallowest routes, another mod's crusher is dropped when the pick's own mod has a machine for the job. Every
        later route then goes through what the tutorial opened. Sets `needs`, returns the gated items per item."""
        if not self.params.tutorial:
            return keys
        single = rg.Pack(self.graph, {"milestones": [
            {"key": x, "graph": "all", "stage": 1, "requires": [], "validation": None,
             "unlocks": [unlock(k, x, self.crafting_json)]} for x, k in sorted(keystones.items())]}, base_only=True)

        def smallest(wanted: list[str], opened: list[str], have: list[str]) -> list[str]:
            """`opened` without what `wanted` can be made without, other mods' machines dropped first."""
            mods = {mod_of(x) for x in wanted}
            for j in sorted(opened, key=lambda j: (mod_of(j) in mods, -keystones[j].depth, j)):
                rest = [i for i in opened if i != j]
                avail = single.reach(frozenset([*have, *rest, *wanted]))
                if all(avail[single.index[(rg.ITEM, x)]] for x in [*wanted, *rest]):
                    opened = rest
            return opened

        opened: list[str] = []
        for m in self.params.tutorial:
            picks = [x for x in m["unlocks"] if x in keystones]
            later = {x for t in self.params.tutorial for x in t["unlocks"]} - set(opened) - set(picks)
            on_route = sorted({j for x in picks for j in keystones[x].needs} - set(opened) - set(picks))
            if not picks or later & set(on_route):
                # An ordering error, or a dropped pick: `_pull_tutorial_needs` reports it.
                return keys
            todo = [*smallest(picks, on_route, opened), *picks]
            while todo:
                x = next(x for x in sorted(todo, key=lambda x: (keystones[x].depth, x))
                         if single.reach(frozenset([*opened, x]))[single.index[(rg.ITEM, x)]])
                needs = smallest([x], opened, [])
                keystones[x].needs = frozenset(needs).union(*(keystones[j].needs for j in needs))
                opened.append(x)
                todo.remove(x)
        first = frozenset(pack.index[(rg.ITEM, x)] for x in opened)
        _, found = routes(pack, first)
        closed = {pack.index[(rg.ITEM, x)]: frozenset(pack.index[(rg.ITEM, j)] for j in keystones[x].needs) for x in opened}
        keys = [k.union(*(closed[j] for j in k if j in closed)) for k in found]
        for x, k in keystones.items():
            i = pack.index[(rg.ITEM, x)]
            if i not in first:
                k.needs = frozenset(pack.ids[j] for j in keys[i] if j != i)
        return keys

    def place(self, keystones: dict[str, Keystone]) -> None:
        """Stage by power, cut along the stage weights; then never before what it needs, never before a lower
        tier of its family, and a magic mod never before `magic_from`. With a tutorial, stage 1 holds its picks
        and the keystones they need, nothing else."""
        self._pull_tutorial_needs(keystones)
        ranked = sorted((k for k in keystones.values() if not k.tutorial), key=lambda k: (k.score, k.item))
        weights = self.params.stage_weights
        first = 2 if self.params.tutorial and self.params.stages > 1 else 1
        bounds = list(itertools.accumulate(weights))
        for rank, k in enumerate(ranked):
            position = (rank + 0.5) / len(ranked) * bounds[-1]
            k.stage = 1 + next(i for i, b in enumerate(bounds) if position < b or i == len(bounds) - 1)
            k.why_stage = [f"power rank {rank + 1} of {len(ranked)} (score {k.score:.1f}: depth {k.depth}, tier {k.tier}, "
                           f"reach {k.reach}): stage {k.stage}"]
            if k.stage < first:
                k.stage = first
                k.why_stage.append(f"stage 1 is the tutorial: stage {first}")
            if k.mod in self.magic and k.stage < min(self.params.magic_from, self.params.stages):
                k.stage = min(self.params.magic_from, self.params.stages)
                k.why_stage.append(f"tag magic: stage {k.stage} at the earliest")
        for stage, flagship in sorted(self.params.flagships.items(), reverse=True):
            x = self.pack.index.get((rg.ITEM, flagship))
            for j in self.keys[x] if x is not None else ():
                k = keystones[self.pack.ids[j]]
                if k.stage > max(stage, first):
                    k.stage = max(stage, first)
                    k.why_stage.append(f"the stage {stage} module needs it: stage {k.stage}")
        for k in keystones.values():
            if k.tutorial:
                k.stage, k.why_stage = 1, [f"stage 1 tutorial, milestone {k.tutorial}"]
        self.first = first
        self._constrain(keystones)
        self._pull_entries(keystones)
        self._late_goals(keystones)
        self._sync_kin(keystones)
        # Closing a gap can bring what an entry machine waits for to the mod's opening stage, and pulling an entry
        # machine can leave a gap: a few rounds of both settle it.
        for _ in range(3):
            self._close_gaps(keystones)
            self._pull_entries(keystones)
        self._close_gaps(keystones)

    def _floor(self, k: Keystone, keystones: dict[str, Keystone], moving: frozenset[str] = frozenset()) -> tuple[int, str]:
        """The earliest stage `k` may sit on, and why: after what it needs, after the lower tiers of its family, the
        magic floor and the tutorial stage. Keystones in `moving` move with it and do not count."""
        floor, why = self.first, "stage 1 is the tutorial" if self.first > 1 else ""
        if k.mod in self.magic and self.params.magic_from > floor:
            floor, why = min(self.params.magic_from, self.params.stages), "tag magic"
        for j in sorted(k.direct - moving):
            if keystones[j].stage > floor:
                floor, why = keystones[j].stage, f"needs {j} (stage {keystones[j].stage})"
        for lower in self.families[(k.mod, k.family)]:
            if lower.tier < k.tier and lower.stage > floor and lower.item not in moving:
                floor, why = lower.stage, f"lower tier {lower.item} is on stage {lower.stage}"
        return floor, why

    def _constrain(self, keystones: dict[str, Keystone]) -> None:
        """Moves keystones later until none sits before what it needs or before a lower tier of its family."""
        self.families: dict[tuple[str, str], list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            self.families[(k.mod, k.family)].append(k)
        order = sorted(keystones.values(), key=lambda k: (k.depth, k.item))
        changed = True
        while changed:
            changed = False
            for k in order:
                if k.tutorial:
                    continue
                floor, why = self._floor(k, keystones)
                if floor > k.stage:
                    k.stage, changed = floor, True
                    k.why_stage.append(f"{why}: stage {k.stage}")

    def _mod_rows(self, keystones: dict[str, Keystone]) -> dict[str, list[Keystone]]:
        rows: dict[str, list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            if not k.tutorial:
                rows[k.mod].append(k)
        return rows

    def _pull_entries(self, keystones: dict[str, Keystone]) -> None:
        """A mod's entry machines (tier 0, nothing to wait for after the stage the mod opens) come first: the
        `max_unlocks` weakest on the opening stage, the others on the next one at the latest. The Mekanism crusher
        needs only the tutorial's infuser and casing, so it sits with the mod's first milestones."""
        for mod, rows in sorted(self._mod_rows(keystones).items()):
            opening = min(k.stage for k in rows)
            entries = sorted((k for k in rows if "machine" in k.reasons and k.tier == 0 and not k.goal
                              and self._floor(k, keystones)[0] <= opening),
                             key=lambda k: (k.score, k.item))
            for i, k in enumerate(entries):
                target = min(opening + (i >= self.params.max_unlocks), self.params.stages)
                if k.stage > target:
                    k.stage = target
                    k.why_stage.append(f"entry machine of {mod} (opens on stage {opening}): stage {target}")

    def _late_goals(self, keystones: dict[str, Keystone]) -> None:
        """The key block of an endgame structure is a late goal of its mod: never before the mod's last other stage."""
        for mod, rows in sorted(self._mod_rows(keystones).items()):
            others = [k.stage for k in rows if not k.goal.startswith("structure:")]
            last = max(others, default=0)
            for k in rows:
                if k.goal.startswith("structure:") and k.stage < last:
                    k.stage = last
                    k.why_stage.append(f"endgame structure, a late goal of {mod}: stage {last}")
        self._constrain(keystones)

    def _kin_groups(self, keystones: dict[str, Keystone]) -> dict[tuple[str, int], list[Keystone]]:
        groups: dict[tuple[str, int], list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            if k.kin and not k.tutorial:
                groups[(k.kin, k.tier)].append(k)
        return groups

    def _sync_kin(self, keystones: dict[str, Keystone]) -> None:
        """Steps of one tier in a kin share a stage, the latest of them, so they form one milestone (every elite
        factory together, as in the hand graph)."""
        changed = True
        while changed:
            changed = False
            for (kin, tier), rows in sorted(self._kin_groups(keystones).items()):
                top = max(k.stage for k in rows)
                for k in rows:
                    if k.stage < top:
                        k.stage, changed = top, True
                        k.why_stage.append(f"tier {tier} of {kin} shares a stage: stage {top}")
            if changed:
                self._constrain(keystones)

    def _close_gaps(self, keystones: dict[str, Keystone]) -> None:
        """No empty stage inside a mod's span. The keystones after a gap move one stage earlier, a kin tier as a
        whole, as long as nothing lands before what it needs: 2, 4, 5 becomes 2, 3, 4. When at most a quarter of the
        mod sits before the gap and none of it is a machine, those move later instead, as long as nothing lands after what needs it: a lone early
        part of a late mod (6, 10, 11) does not pull the mod's late game early."""
        kin_of_k = {id(k): rows for rows in self._kin_groups(keystones).values() for k in rows}
        dependents: dict[str, list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            for j in k.direct:
                dependents[j].append(k)

        def ceiling(k: Keystone, moving: frozenset[str]) -> int:
            above = [d.stage for d in dependents[k.item] if d.item not in moving]
            above += [h.stage for h in self.families[(k.mod, k.family)] if h.tier > k.tier and h.item not in moving]
            return min(above, default=self.params.stages)

        def shift(rows: list[Keystone], gap: int, step: int, mod: str) -> bool:
            side = [k for k in rows if (k.stage > gap if step < 0 else k.stage < gap)]
            moved, done = False, set()
            for k in sorted(side, key=lambda k: (step * -k.stage, k.depth, k.item)):
                if id(k) in done:
                    continue
                unit = [j for j in kin_of_k.get(id(k), [k]) if j.stage == k.stage]
                done.update(id(j) for j in unit)
                target = k.stage + step
                if step < 0 and any(j.goal.startswith("structure:") for j in unit) and any(
                        o.stage > target and not o.goal.startswith("structure:") for o in rows):
                    continue
                moving = frozenset(j.item for j in unit)
                fits = all(self._floor(j, keystones, moving)[0] <= target for j in unit) if step < 0 else \
                    all(ceiling(j, moving) >= target for j in unit)
                if fits:
                    for j in unit:
                        j.stage = target
                        j.why_stage.append(f"closes the empty stage {gap} of {mod}: stage {target}")
                    moved = True
            return moved

        for mod, rows in sorted(self._mod_rows(keystones).items()):
            for _ in range(4 * self.params.stages):
                used = {k.stage for k in rows}
                gap = next((s for s in range(min(used), max(used)) if s not in used), None)
                if gap is None:
                    break
                head = [k for k in rows if k.stage < gap]
                lone = 4 * len(head) <= len(rows) and not any("machine" in k.reasons for k in head)
                first, second = (1, -1) if lone else (-1, 1)
                if not shift(rows, gap, first, mod) and not shift(rows, gap, second, mod):
                    break

    def _pull_tutorial_needs(self, keystones: dict[str, Keystone]) -> None:
        """A tutorial pick needs the keystones on its route on stage 1 too: they join the first tutorial milestone
        that needs them. A pick that needs a pick of a later tutorial milestone is an ordering error."""
        order = {m["key"]: i for i, m in enumerate(self.params.tutorial)}
        self.pulled: dict[str, list[str]] = collections.defaultdict(list)
        for m in self.params.tutorial:
            for x in m["unlocks"]:
                if x not in keystones:
                    raise ValueError(f"tutorial {m['key']}: {x} was dropped: {self.why_not.get(x, 'unknown reason')}")
                for j in sorted(keystones[x].needs):
                    need = keystones[j]
                    if need.tutorial and order[need.tutorial] > order[m["key"]]:
                        raise ValueError(f"tutorial {m['key']}: {x} needs {j} of the later milestone {need.tutorial}; "
                                         "reorder the tutorial file")
                    if not need.tutorial:
                        need.tutorial = m["key"]
                        need.reasons.append("tutorial")
                        self.pulled[m["key"]].append(j)

    def _chunks(self, keystones: dict[str, Keystone]) -> list[tuple[str, list[Keystone]]]:
        """(graph, keystones) per milestone, in an order every link points backwards in."""
        tutorial = []
        for m in self.params.tutorial:
            picks = [keystones[x] for x in m["unlocks"]]
            pulled = sorted((keystones[x] for x in self.pulled.get(m["key"], [])), key=lambda k: (k.layer, k.item))
            tutorial.append((TUTORIAL, pulled + picks, m))
        # A kin tier (every elite factory) or a goal group (the four MekaSuit pieces) is never split; kin tiers of
        # one mod, stage and tier share milestones up to the size of the largest of them (elite cables together).
        # Other keystones group by mod, stage and dependency layer, `max_unlocks` at most.
        groups: dict[tuple, list[Keystone]] = collections.defaultdict(list)
        kins: dict[tuple, dict[str, list[Keystone]]] = collections.defaultdict(lambda: collections.defaultdict(list))
        for k in keystones.values():
            if k.tutorial:
                continue
            if k.kin and (k.tier >= 1 or "ladder_base" in k.reasons):
                kins[(k.mod, k.stage, k.tier)][k.kin].append(k)
            elif k.goal:
                groups[(k.mod, k.stage, k.goal)].append(k)
            else:
                groups[(k.mod, k.stage, k.layer)].append(k)
        out = []
        for (mod, _, key), members in sorted(groups.items(), key=lambda kv: tuple(map(str, kv[0]))):
            members.sort(key=lambda k: (-k.reach, k.item))
            size = len(members) if isinstance(key, str) else self.params.max_unlocks
            out += [(graph_key(mod), members[i:i + size], None) for i in range(0, len(members), size)]
        for (mod, _, _), by_kin in sorted(kins.items()):
            units = sorted(by_kin.values(), key=lambda u: (-len(u), u[0].kin))
            size, bins = max(self.params.max_unlocks, len(units[0])), []
            for unit in units:
                fit = next((b for b in bins if len(b) + len(unit) <= size), None)
                if fit is None:
                    bins.append(fit := [])
                fit += sorted(unit, key=lambda k: k.item)
            out += [(graph_key(mod), b, None) for b in bins]
        return tutorial + topological(out)

    def milestones(self, keystones: dict[str, Keystone]) -> tuple[list[dict], list[dict]]:
        rows, owner, used, picked_by = [], {}, set(), {}
        for graph, chunk, pick in self._chunks(keystones):
            slug = pick["key"] if pick else progression.slug(chunk[0].item.split(':', 1)[1].split('/')[-1])
            base = f"{graph}/{slug}"[:120]
            key, n = base, 2
            while key in used:
                key, n = f"{base}_{n}", n + 1
            used.add(key)
            owner.update((k.item, key) for k in chunk)
            rows.append((key, graph, chunk))
            if pick:
                picked_by[key] = pick

        requires: dict[str, set[str]] = {key: {owner[j] for k in chunk for j in k.direct} - {key}
                                         for key, _, chunk in rows}
        if self.params.spine:
            previous: dict[tuple[str, int], str] = {}
            for key, graph, chunk in rows:
                group = (graph, chunk[0].stage)
                if group in previous:
                    requires[key].add(previous[group])
                previous[group] = key
        ancestors: dict[str, set[str]] = {}
        for key, _, _ in rows:
            ancestors[key] = set().union(*({p} | ancestors[p] for p in requires[key]))
            requires[key] = {p for p in requires[key] if not any(p in ancestors[q] for q in requires[key] if q != p)}

        basics_of = self._link_basics(rows, picked_by, owner, requires, ancestors)
        chunk_of = {key: chunk for key, _, chunk in rows}
        self.by_mod: dict[str, list[int]] = collections.defaultdict(list)
        for i, x in enumerate(self.pack.ids):
            self.by_mod[mod_of(x)].append(i)
        out, graphs, fixed = [], {}, set()
        for key, graph, chunk in rows:
            pick = picked_by.get(key)
            lead = keystones[pick["unlocks"][0]] if pick else chunk[0]
            stage = chunk[0].stage
            graphs.setdefault(graph, (None if graph == TUTORIAL else lead.mod, lead.item))
            picked = list(pick["parts"]) if pick and "parts" in pick else basics_of[key]
            allowed = {self.pack.index[(rg.ITEM, k.item)] for a in ancestors[key] for k in chunk_of[a]}
            if pick and ("counts" in pick or pick.get("deliver")):
                deliver = list(dict.fromkeys(picked + pick.get("deliver", [])))
            else:
                intermediate = self._intermediate(chunk, allowed, lead.mod)
                deliver = list(dict.fromkeys(picked + ([intermediate] if intermediate else [])))
                if not deliver:
                    # Nothing ungated fits: the player shows an item the milestones just before unlocked.
                    deliver = [k.item for p in sorted(requires[key]) for k in chunk_of[p]][:1]
            out.append({
                "key": key,
                "graph": graph,
                "stage": stage,
                "title": pick["title"] if pick else {"en": title(lead.item) + (f" and {len(chunk) - 1} more" if len(chunk) > 1 else "")},
                "requires": sorted(requires[key]),
                "validation": {"type": "deliver", "items": [{"item": x, "count": (pick or {}).get("counts", {}).get(x, 1)}
                                                            for x in deliver]} if deliver else None,
                "unlocks": [unlock(k, key, self.crafting_json) for k in chunk],
                "effort": None,
                "power": {"score": round(max(k.score for k in chunk), 2), "depth": max(k.depth for k in chunk),
                          "reach": sum(k.reach for k in chunk), "tier": max(k.tier for k in chunk),
                          "needs": sorted({j for k in chunk for j in k.direct} - {k.item for k in chunk}),
                          "keystones": {k.item: k.reasons for k in chunk}},
                "source": "tool",
            })
            if ((pick or {}).get("teaches") or {}).get("en"):
                out[-1]["description"] = dict(pick["teaches"])
            fixed.update((key, x) for x in (pick or {}).get("counts", {}))
        self._counts(out, fixed)
        self.graph_names: dict[str, str] = {}
        graph_rows = self.graph_rows(graphs)
        self.graph_names.update((g["key"], g["name"]["en"]) for g in graph_rows)
        return out, graph_rows

    def graph_rows(self, graphs: dict[str, tuple[str | None, str]]) -> list[dict]:
        """graphs: key -> (mod, icon item); the tutorial has no mod."""
        rows = []
        for graph, (mod, icon) in sorted(graphs.items()):
            name = "Tutorial" if graph == TUTORIAL else self.params.mod_names.get(mod, mod.replace("_", " ").title())
            tags = list(self.tags.get(mod, ())) if mod else []
            branch = "neutral" if graph == TUTORIAL else "magic" if "magic" in tags else "tech"
            rows.append({"key": graph, "name": {"en": name}, "mod_id": mod, "branch": branch, "tags": tags,
                         "icon_item": icon})
        return rows

    def _link_basics(self, rows: list[tuple], picked_by: dict[str, dict], owner: dict[str, str],
                     requires: dict[str, set[str]], ancestors: dict[str, set[str]]) -> dict[str, list[str]]:
        """The stage's basics each milestone asks, in turn. A basic may need keystones of another graph: the milestone
        then requires the milestones that unlock them, or no list of prerequisites tells the player where the part
        comes from. A basic behind the milestone's own unlocks, or behind a milestone that waits for it, is passed
        over for the next one. Updates `requires` and `ancestors`."""
        stage_of = {key: chunk[0].stage for key, _, chunk in rows}
        seen_in_stage: collections.Counter = collections.Counter()
        chosen = {}
        for key, _, _ in rows:
            stage = stage_of[key]
            basics = self.params.basics.get(stage, [])
            turn = seen_in_stage[stage]
            seen_in_stage[stage] += 1
            fixed = (picked_by.get(key) or {}).get("parts")
            chosen[key] = []
            for i in range(len(basics) if fixed is None else 0):
                if len(chosen[key]) == self.params.basics_per_milestone:
                    break
                basic = basics[(turn + i) % len(basics)]
                x = self.pack.index.get((rg.ITEM, basic))
                needs = {owner[self.pack.ids[j]] for j in (self.keys[x] if x is not None else ())} - ancestors[key]
                if any(k == key or key in ancestors[k] or stage_of[k] > stage for k in needs):
                    continue
                chosen[key].append(basic)
                if needs:
                    requires[key] |= needs
                    gained = needs.union(*(ancestors[k] for k in needs))
                    for k in ancestors:
                        if k == key or key in ancestors[k]:
                            ancestors[k] = ancestors[k] | gained
        for key in requires:
            requires[key] = {p for p in requires[key] if not any(p in ancestors[q] for q in requires[key] if q != p)}
        return chosen

    def _intermediate(self, chunk: list[Keystone], allowed: set[int], mod: str) -> str:
        """An ungated item of the milestone's own mod that its prerequisites let the player make: an ingredient
        of its unlocks when one qualifies, else the deepest such item no deeper than the unlocks. Falls back to
        the deepest ingredient of another mod."""
        pack, depth = self.pack, self.depth
        ceiling = max(k.depth for k in chunk)
        tags = self.graph.get("tags", {})
        ingredients = {member for k in chunk for name, _ in k.ingredients
                       for member in (tags.get(name[1:], []) if name.startswith("#") else [name])}

        def ok(i: int, shallowest: int = 1) -> bool:
            return (i < len(self.kind) and self.kind[i] == rg.ITEM and i not in pack.gated
                    and shallowest <= depth[i] < ceiling and self.keys[i] <= allowed
                    and not rg.NEVER_WORLD.search(pack.ids[i]) and pack.ids[i] != rg.CRAFTER)

        own = [(pack.ids[i] not in self.blocks, pack.ids[i] in ingredients, bool(pack.uses[i]), depth[i], pack.ids[i])
               for i in self.by_mod.get(mod, ()) if ok(i)]
        if own:
            return max(own)[-1]
        other = [(depth[pack.index[(rg.ITEM, x)]], x) for x in ingredients
                 if (rg.ITEM, x) in pack.index and ok(pack.index[(rg.ITEM, x)], 0)]
        return max(other)[1] if other else ""

    def _counts(self, milestones: list[dict], fixed_rows: set[tuple[str, str]] = frozenset()) -> None:
        """Splits each stage's milestone load over its material deliveries by weight: mass-producible items get
        large counts, assembled ones a quarter of that, items made by hand or ritual steps a sliver. Placed blocks
        are asked in small counts outside the split: a machine 1 to MACHINE_MAX, another block up to PLACED_MAX,
        growing with the stage. An item one machine makes below 1 per minute is a catalyst (design rules D4), at most
        CATALYST_MAX. Counts the tutorial file fixes (`fixed_rows`, milestone key and item) stay, and their pack items
        come off the stage's share first."""
        rates = {x: row["rate"] for x, row in throughput(self)["items"].items()}
        by_stage: dict[int, list[dict]] = collections.defaultdict(list)
        fixed: dict[int, float] = collections.defaultdict(float)
        for m in milestones:
            for r in (m["validation"] or {}).get("items", []):
                if fixed_rows and (m["key"], r["item"]) in fixed_rows:
                    fixed[m["stage"]] += r["count"] * self.pack_items(r["item"])
                else:
                    by_stage[m["stage"]].append(r)
        for stage, rows in by_stage.items():
            share = 1 - self.params.module_share if self.params.has_module(stage) else 1
            budget = max(0.0, self.params.load(stage) * share - fixed[stage])
            materials = [r for r in rows if r["item"] not in self.blocks]
            weights = [self._weight(r["item"]) for r in materials]
            total = sum(weights)
            for r, w in zip(materials, weights):
                r["count"] = nice(budget * w / total / self.pack_items(r["item"]))
                if w == WEIGHT_HAND:
                    r["count"] = min(r["count"], CATALYST_MAX)
            for r in rows:
                if r["item"] in self.blocks:
                    cap = MACHINE_MAX if r["item"] in self.machines else PLACED_MAX
                    r["count"] = max(1, round(cap * stage / self.params.stages))
                rate = rates.get(r["item"])
                if rate is not None and rate < 1:
                    r["count"] = min(r["count"], CATALYST_MAX)

    def _weight(self, item: str) -> float:
        rows = self.producers.get(item, [])
        types = {self.types[row[0]] for row in rows}
        if types and all(HAND_TYPE.search(t.split(":", 1)[-1]) for t in types):
            weight = WEIGHT_HAND
        elif types and types <= ASSEMBLY_TYPES:
            weight = WEIGHT_ASSEMBLED
        else:
            weight = WEIGHT_MASS
        return weight


TUTORIAL = "tutorial"


def topological(chunks: list[tuple[str, list[Keystone], None]]) -> list[tuple[str, list[Keystone], None]]:
    """Chunks in an order every keystone link points backwards in: by lowest layer, a chunk only after the chunks
    that hold what it needs. Chunks caught in a loop are split, by kin and then by keystone: single keystones
    never loop, since a keystone only needs shallower ones."""
    while True:
        owner = {k.item: i for i, (_, members, _) in enumerate(chunks) for k in members}
        after = [{owner[j] for k in members for j in k.direct if j in owner} - {i}
                 for i, (_, members, _) in enumerate(chunks)]
        order, placed = [], set()
        pending = sorted(range(len(chunks)), key=lambda i: (min(k.layer for k in chunks[i][1]), i))
        while pending:
            i = next((i for i in pending if after[i] <= placed), None)
            if i is None:
                break
            pending.remove(i)
            placed.add(i)
            order.append(chunks[i])
        if not pending:
            return order
        stuck = set(pending)
        split = []
        for i, (graph, members, pick) in enumerate(chunks):
            kins = {k.kin for k in members}
            if i not in stuck or len(members) == 1:
                split.append((graph, members, pick))
            elif len(kins) > 1:
                split += [(graph, [k for k in members if k.kin == kin], pick) for kin in sorted(kins)]
            else:
                split += [(graph, [k], pick) for k in members]
        chunks = split


def nice(value: float) -> int:
    """At least 1; two significant digits above 100, so counts read like 3,000 or 120,000, not 2,987."""
    value = max(1, round(value))
    if value < 100:
        return value
    scale = 10 ** (len(str(value)) - 2)
    return round(value / scale) * scale


def unlock(k: Keystone, key: str, bodies: dict[str, dict]) -> dict:
    """Owner decisions 2026-12-09 (locked-recipes R1 to R4): every original stays at its id, wrapped by the mod's
    `arffornia:staged` lock with the milestone's gate; the inner recipe is the dump's codec JSON, verbatim. The title is
    set once the curated names are applied (`generate`)."""
    return {"item": k.item, "gate_mode": "crafting", "recipes_to_ban": [], "recipe": None,
            "recipes": [{"id": rid, "body": {"type": STAGED, "gate": f"arffornia:milestone/{key}", "title": None,
                                             "recipe": bodies[rid]}} for rid in k.originals],
            "shop_price": None}


def title_wrappers(milestones: list[dict]) -> None:
    for m in milestones:
        for u in m["unlocks"]:
            for wrapper in u.get("recipes") or []:
                wrapper["body"]["title"] = dict(m["title"])


def graph_key(mod: str) -> str:
    return progression.slug(mod)


def title(item: str) -> str:
    return item.split(":", 1)[1].split("/")[-1].replace("_", " ").title()


def apply_names(milestones: list[dict], names: dict[str, dict]) -> dict:
    """Titles and descriptions from the curated names file, keyed by milestone key. A key is the graph and the
    slug of the milestone's lead unlock, so a regeneration that picks another lead of the same unlocks would orphan
    its entry: an entry keyed by any unlock of the milestone still applies, and is reported as rekeyed. Tutorial
    milestones keep the titles of the tutorial file unless an entry overrides them."""
    used = {m["key"] for m in milestones if m["key"] in names}
    missing, rekeyed, named = [], {}, []
    for m in milestones:
        key = m["key"] if m["key"] in names else None
        if key is None:
            aliases = (f"{m['graph']}/{progression.slug(u['item'].split(':', 1)[1].split('/')[-1])}"[:120]
                       for u in m["unlocks"])
            key = next((a for a in aliases if a in names and a not in used), None)
            if key:
                used.add(key)
                rekeyed[key] = m["key"]
        if key is None:
            if m["graph"] != TUTORIAL:
                missing.append(m["key"])
            continue
        entry = names[key]
        named.append(m["key"])
        m["title"] = {"en": entry["name"], "fr": entry["name_fr"]}
        m["description"] = {"en": entry["description"], "fr": entry["description_fr"]}
    return {"curated": len(milestones) - len(missing), "missing": missing, "rekeyed": rekeyed, "named": named,
            "stale": sorted(set(names) - used)}


def names_lint(model: dict, names: dict) -> list[dict]:
    """Milestones without a curated name, entries that matched through another unlock or match nothing, and
    curated texts too long for the viewer."""
    findings = [{"severity": "warning", "code": "unnamed", "message": f"{key} has no curated name"}
                for key in names["missing"]]
    findings += [{"severity": "warning", "code": "name_rekeyed", "message": f"entry {old} now names {new}: rename the key"}
                 for old, new in sorted(names["rekeyed"].items())]
    findings += [{"severity": "warning", "code": "name_stale", "message": f"entry {key} matches no milestone"}
                 for key in names["stale"]]
    named = set(names["named"])
    for m in model["milestones"]:
        if m["key"] not in named:
            continue
        for field_, cap, code in (("title", NAME_MAX, "name_long"), ("description", DESCRIPTION_MAX, "description_long")):
            for lang, text in m[field_].items():
                if len(text) > cap:
                    findings.append({"severity": "warning", "code": code,
                                     "message": f"{m['key']} {lang} {field_} has {len(text)} characters (at most {cap})"})
    return findings


def modules(params: Params, gen: Generator) -> dict[int, list[dict]]:
    """Fixed counts, never scaled by team size. The module asks for the stage's flagship only (spec 026 rule N1):
    the module's share of the stage load divided by the flagship's pack items. Stage 1 takes the tutorial file's
    module when it sets one (Q2: stage 1 is sized by time). A stage with basics and no flagship splits the share
    over its basics, as before flagships."""
    out = {}
    for stage in range(1, params.stages + 1):
        share = params.load(stage) * params.module_share
        if stage == 1 and params.tutorial_module:
            out[stage] = [dict(row) for row in params.tutorial_module]
        elif params.flagships.get(stage):
            flagship = params.flagships[stage]
            out[stage] = [{"item": flagship, "count": nice(share / gen.pack_items(flagship))}]
        elif params.basics.get(stage):
            basics = params.basics[stage]
            out[stage] = [{"item": b, "count": nice(share / len(basics) / gen.pack_items(b))} for b in basics]
    return out


def generate(graph: dict, params: Params, source: str = "") -> tuple[dict, dict, Generator]:
    gen = Generator(graph, params)
    keystones = gen.candidates()
    gen.score(keystones)
    gen.place(keystones)
    milestones, graphs = gen.milestones(keystones)
    names = apply_names(milestones, params.names)
    title_wrappers(milestones)
    module = modules(params, gen)
    stages = [{"number": n, "name": {"en": f"Stage {n}"}, "threshold": progression.DEFAULT_THRESHOLD,
               "module": module.get(n, [])} for n in range(1, params.stages + 1)]
    model = {"schema_version": 1, "version": 0, "status": "draft", "source": source,
             "stages": stages, "graphs": graphs or [{"key": "empty", "name": {"en": "Empty"}, "branch": "neutral"}],
             "milestones": milestones}
    stats = {
        "mods": sum(g["key"] != TUTORIAL for g in graphs),
        "magic_mods": sum("magic" in g["tags"] for g in graphs),
        "tags": dict(sorted(collections.Counter(t for g in graphs for t in g["tags"]).items())),
        "untagged": sorted(g["mod_id"] for g in graphs if g["mod_id"] and g["mod_id"] not in params.tags),
        "keystones": len(keystones),
        "milestones": len(milestones),
        "by_reason": dict(sorted(collections.Counter(r.split(":")[0] for k in keystones.values()
                                                     for r in k.reasons).items())),
        "per_stage": {str(n): sum(m["stage"] == n for m in milestones) for n in range(1, params.stages + 1)},
        "cross_graph_links": sum(any(p.split("/")[0] != m["graph"] for p in m["requires"]) for m in milestones),
        "load": {str(n): round(sum(i["count"] * gen.pack_items(i["item"]) for m in milestones if m["stage"] == n
                                   for i in (m["validation"] or {}).get("items", []))
                               + sum(i["count"] * gen.pack_items(i["item"]) for i in module.get(n, [])))
                 for n in range(1, params.stages + 1)},
        "names": names,
        "unwrappable": sorted(gen.unwrappable, key=lambda row: row["item"]),
        "equivalents": [{"recipe": w["id"], "item": u["item"], "milestone": m["key"]} for m in milestones
                        for u in m["unlocks"] for w in u.get("recipes") or [] if w["id"] in graph.get("equivalents", [])],
    }
    if params.emit_029:
        stats["cross_mod"] = cross_mod_fields(model, graph, params)
    elif any(r.get("kind") == "alternative" for r in graph.get("routes", {}).values()):
        stats["cross_mod"] = alternatives.analyse(graph, model, params.categories or None, params.catalogue)
    gen.keystones = keystones
    return model, stats, gen


PIN_FORMAT = "arffornia.slice/2"
PIN_FIELDS = frozenset({"format", "name", "mods", "free", "stages", "milestones"})
PIN_STAGE_FIELDS = frozenset({"module"})
PIN_MILESTONE_FIELDS = frozenset({"key", "stage", "requires", "deliver", "unlocks"})


def _check_fields(where: str, row: dict, required: frozenset[str], optional: frozenset[str]) -> None:
    if unknown := sorted(set(row) - required - optional):
        raise ValueError(f"{where}: unknown field {', '.join(unknown)}")
    if missing := sorted(required - set(row)):
        raise ValueError(f"{where}: missing field {', '.join(missing)}")


def check_pin(pin: dict, texts: dict[str, dict]) -> None:
    """Stops on a pin the generator cannot build. Cycles, later-stage links and locked inputs are left to the checker,
    which explains them."""
    if pin.get("format") != PIN_FORMAT:
        raise ValueError(f"pin: format {pin.get('format')!r}, expected {PIN_FORMAT}")
    _check_fields("pin", pin, PIN_FIELDS, frozenset({"about"}))
    mods = set(pin["mods"]) | {"minecraft", "arffornia"}
    keys = [m["key"] for m in pin["milestones"]]
    opened: dict[str, str] = {}
    for n, stage in enumerate(pin["stages"], start=1):
        _check_fields(f"pin, stage {n}", stage, PIN_STAGE_FIELDS, frozenset({"threshold"}))
        if not 0 < stage.get("threshold", progression.DEFAULT_THRESHOLD) <= 1:
            raise ValueError(f"pin, stage {n}: threshold must be above 0 and at most 1")
        if wrong := _bad_counts(stage["module"]):
            raise ValueError(f"pin, stage {n}: module counts must be whole and at least 1: {', '.join(wrong)}")
    for m in pin["milestones"]:
        where = f"pin {m['key']}"
        _check_fields(where, m, PIN_MILESTONE_FIELDS, frozenset({"title", "description"}))
        if keys.count(m["key"]) > 1:
            raise ValueError(f"{where}: pinned twice")
        if not (m.get("title") or texts.get(m["key"], {}).get("title", {})).get("en"):
            raise ValueError(f"{where}: no English title")
        if type(m["stage"]) is not int or not 1 <= m["stage"] <= len(pin["stages"]):
            raise ValueError(f"{where}: stage {m['stage']} is not one of the {len(pin['stages'])} stages")
        if unknown := sorted(set(m["requires"]) - set(keys)):
            raise ValueError(f"{where}: requires an unknown milestone: {', '.join(unknown)}")
        if not m["deliver"]:
            raise ValueError(f"{where}: nothing to deliver")
        if wrong := _bad_counts(m["deliver"]):
            raise ValueError(f"{where}: a delivery needs a whole count of at least 1: {', '.join(wrong)}")
        if outside := sorted(x for x in [*m["deliver"], *m["unlocks"]] if mod_of(x) not in mods):
            raise ValueError(f"{where}: items of mods outside the slice: {', '.join(outside)}")
        if not m["unlocks"]:
            raise ValueError(f"{where}: unlocks nothing")
        for x in m["unlocks"]:
            if x in pin["free"]:
                raise ValueError(f"{where}: {x} must stay free")
            if x in opened:
                raise ValueError(f"{where}: {x} is already opened by {opened[x]}")
            opened[x] = m["key"]


def generate_pinned(graph: dict, params: Params, pin: dict) -> dict:
    """The snapshot of a hand-made order (`--pin`): stages, requirements, deliveries and unlocks are taken as written,
    and only the recipe wrappers come from the graph. Nothing is scored, placed or counted, so `power` is null."""
    texts = {f"{TUTORIAL}/{m['key']}": {"title": m["title"], "description": m.get("teaches")} for m in params.tutorial}
    check_pin(pin, texts)
    gen = Generator(graph, params)
    mod_of_graph = {graph_key(mod): mod for mod in pin["mods"]}
    milestones, graphs = [], {}
    for m in pin["milestones"]:
        key, where = m["key"], f"pin {m['key']}"
        graph_ = key.split("/")[0]
        if graph_ != TUTORIAL and graph_ not in mod_of_graph:
            raise ValueError(f"{where}: {graph_} is not the graph of a mod of the slice")
        graphs.setdefault(graph_, (mod_of_graph.get(graph_), m["unlocks"][0]))
        unlocks = []
        for x in m["unlocks"]:
            rows = gen.producers.get(x, [])
            why = gen._unwrappable(rows) if rows else "no recipe makes it"
            if why:
                raise ValueError(f"{where}: {x} cannot be an unlock: {why}")
            unlocks.append(unlock(Keystone(x, mod_of(x), [], sorted({row[3] for row in rows})), key, gen.crafting_json))
        text = {**texts.get(key, {}), **{f: m[f] for f in ("title", "description") if m.get(f)}}
        milestones.append({"key": key, "graph": graph_, "stage": m["stage"], "title": dict(text["title"]),
                           "requires": sorted(m["requires"]),
                           "validation": {"type": "deliver", "items": [{"item": x, "count": n}
                                                                       for x, n in m["deliver"].items()]},
                           "unlocks": unlocks, "effort": None, "power": None, "source": "manual"})
        if text.get("description"):
            milestones[-1]["description"] = dict(text["description"])
    title_wrappers(milestones)
    stages = [{"number": n, "name": {"en": f"Stage {n}"}, "threshold": s.get("threshold", progression.DEFAULT_THRESHOLD),
               "module": [{"item": x, "count": c} for x, c in s["module"].items()]}
              for n, s in enumerate(pin["stages"], start=1)]
    return {"schema_version": 1, "version": 0, "status": "draft", "source": f"progression_gen.py --pin {pin['name']}",
            "stages": stages, "graphs": gen.graph_rows(graphs), "milestones": milestones}


def route_name_key(recipe_id: str) -> str:
    namespace, _, path = recipe_id.partition(":")
    return f"arffornia.route.{namespace}.{path.replace('/', '.')}"


def graph_categories(mod: str | None, tags: list[str], mod_tags: dict) -> list[str]:
    """Display categories of a graph (spec 029): every category whose tags meet the graph's, in priority order, the
    mod's `primary` first."""
    found = [name for name, c in mod_tags.get("categories", {}).items() if set(c["tags"]) & set(tags)]
    primary = mod_tags.get("primary", {}).get(mod or "")
    if primary:
        found = [primary] + [c for c in found if c != primary]
    return found


def _canonical(entry: dict) -> dict:
    """An input in the snapshot form of spec 029: `{"item", "count"}` (a tag as `#ns:path`) or `{"fluid", "amount"}`."""
    out = {"fluid": entry["fluid"], "amount": entry["amount"]} if entry.get("fluid") else {"item": entry["item"],
                                                                                         "count": entry["count"]}
    if entry.get("role"):
        out["role"] = entry["role"]
    return out


def _drive_field(drive: str | None) -> dict | None:
    if not drive:
        return None
    kind = rg.drive_type(drive)
    return {"type": kind, "min_rpm": int(drive.split("@")[1])} if "@" in drive else {"type": kind}


def cross_mod_fields(model: dict, graph: dict, params: Params) -> dict:
    """Spec 029 snapshot fields: `machines` and `components` at the top, `machines` per milestone, `categories` per
    graph. Returns the alternatives report the routes were priced from."""
    routes = graph.get("routes", {})
    machines = params.catalogue.get("machines", {})
    mod_tags = params.categories
    primary = {mod: cats[0] for mod, cats in alternatives.categories_of_mods(mod_tags).items() if cats} if mod_tags else {}
    for g in model["graphs"]:
        if g["key"] == TUTORIAL:
            g.pop("mod_id", None)
        elif mod_tags:
            g["categories"] = graph_categories(g.get("mod_id"), g.get("tags", []), mod_tags)
    report = alternatives.analyse(graph, model, mod_tags or None, params.catalogue)
    priced = {a["recipe"]: a for a in report["alternatives"]}
    opens = report["opening_stages"]
    book = alternatives.Book(graph)
    base_costs = alternatives.Costs(book, exclude=frozenset(r for r, v in routes.items() if v.get("kind") == "alternative"))
    first = alternatives.first_milestones(graph, model, opens, sorted(priced))
    by_item: dict[str, list[str]] = collections.defaultdict(list)
    for rid, route in routes.items():
        item = alternatives.main_result(route)
        if item and route.get("machine"):
            by_item[item].append(rid)

    ids = [e[0] for e in graph["entries"]]
    alts = [[ids[i] for i in a] for a in graph["alts"]]
    consumers: dict[str, set[str]] = collections.defaultdict(set)
    inputs_of: dict[str, list[str]] = {}
    for _, ins, outs, rid in graph["recipes"]:
        made = [alts[o[0]][0] for o in outs if alts[o[0]]]
        used = [x for s_ in ins for x in alts[s_[0]]]
        inputs_of[rid] = used
        for x in used:
            consumers[x].update(made)

    def serves(item: str) -> list[str]:
        """The display categories of the mods whose recipes consume `item`, through Arffornia intermediates."""
        seen, queue, mods = {item}, [item], set()
        while queue:
            x = queue.pop()
            for y in consumers.get(x, ()):
                ns = y.split(":")[0]
                if ns == "arffornia" and y not in seen:
                    seen.add(y)
                    queue.append(y)
                elif ns not in rg.NEUTRAL_NAMESPACES:
                    mods.add(ns)
        return sorted({primary[m] for m in mods if m in primary})

    reached: set[str] = set()

    def base_machines(item: str, seen: set[str]) -> set[str]:
        if not item.startswith("arffornia:") or item in seen:
            return set()
        seen.add(item)
        reached.add(item)
        out = set()
        for rid in by_item.get(item, []):
            route = routes[rid]
            if route.get("kind") == "alternative":
                continue
            out.add(route["machine"])
            for entry in route["inputs"]:
                key = entry.get("item") or entry.get("fluid") or ""
                out |= base_machines(key, seen)
        return out

    def stage_order(m: str) -> tuple:
        stage = (machines.get(m) or {}).get("stage")
        return (stage is None, stage or 0, m)

    for m in model["milestones"]:
        needed: set[str] = set()
        validation = m.get("validation") or {}
        for i in validation.get("items", []) if validation.get("type") == "deliver" else []:
            needed |= base_machines(i["item"], set())
        for unlock in m["unlocks"]:
            keys = [i["item"] for i in (unlock.get("recipe") or {}).get("ingredients") or [] if i]
            keys += [x for w in unlock.get("recipes") or [] for x in inputs_of.get(w["id"], [])]
            for key in keys:
                needed |= base_machines(key, set())
        if needed:
            m["machines"] = sorted(needed, key=stage_order)

    # Delivered by a milestone or module, or behind an unlock's recipe: the cards of both show the alternatives.
    asked = {i for counter in alternatives.asked_per_stage(model).values() for i in counter} | reached
    components = {}
    for item in sorted(asked & set(by_item)):
        rows = []
        for rid in sorted(by_item[item], key=lambda r: (routes[r].get("kind") == "alternative",
                                                       -(priced.get(r, {}).get("gain") or 0), r)):
            route = routes[rid]
            x = book.item(item)
            row = {"recipe": rid, "kind": route.get("kind", "base"), "machine": route["machine"],
                   "inputs": [_canonical(e) for e in route["inputs"]],
                   "output": alternatives.output_count(route, item), "stage": opens.get(rid),
                   "drive": _drive_field(route.get("drive")), "mods": route.get("mods", [])}
            cost = base_costs.recipe(rid, x) if x is not None else math.inf
            row["raw_cost"] = None if math.isinf(cost) else round(cost, 4)
            if row["kind"] == "alternative":
                a = priced.get(rid, {})
                base = routes.get(route.get("base") or "", {})
                extra = set(route.get("mods", [])) - set(base.get("mods", []))
                row.update({"name_key": route_name_key(rid),
                            "categories": sorted({primary[m] for m in extra if m in primary}),
                            "first_milestone": first.get(rid), "gain": a.get("gain"), "why": route.get("why")})
            rows.append({k: v for k, v in row.items() if v is not None or k in ("stage", "drive")})
        components[item] = {"serves": serves(item), "routes": rows}
    model["components"] = components

    makes: dict[str, set[str]] = collections.defaultdict(set)
    for item, rids in by_item.items():
        for rid in rids:
            makes[routes[rid]["machine"]].add(item)
    model["machines"] = {
        mid: {"name": spec["name"], "icon_item": spec["controller"], "processes": spec["processes"],
              "stage": spec["stage"], "drives": spec["drives"], "makes": sorted(makes.get(mid, ())),
              "serves": sorted({c for item in makes.get(mid, ()) for c in serves(item)})}
        for mid, spec in sorted(machines.items())}
    return report


POWER_WORDS = re.compile(r"generator|reactor|turbine|solar|panel|dynamo|furnator|alternator|energizing_orb|battery")
STORAGE_WORDS = re.compile(r"cell|disk|drive|storage|tank|chest|cube|bin|crate|barrel|backpack|pipe|cable|conduit"
                           r"|bus|interface|controller|network|duct|belt")
INTENSITY = ("normal", "normal", "peak", "relief", "normal", "peak", "relief", "normal", "peak", "relief", "peak")


def design_fields(gen: "Generator", model: dict) -> dict:
    """Inputs of the design lints (design-rules.md) that the generator can set today, null otherwise. They live
    in a sidecar file until the snapshot schema gains them as optional fields: the website validates imports
    against its vendored copy, which rejects unknown properties."""
    keystones = gen.keystones
    machine_types: dict[str, list[str]] = collections.defaultdict(list)
    for row in gen.graph["types"]:
        for i in row[1]:
            machine_types[gen.ids[i]].append(row[0])
    groups = collections.Counter((m["graph"], m["stage"]) for m in model["milestones"])
    last = {(m["graph"], m["stage"]): m["key"] for m in model["milestones"]}
    milestones = {}
    for m in model["milestones"]:
        items = [u["item"] for u in m["unlocks"]]
        reasons = {r.split(":")[0] for x in items for r in keystones[x].reasons}
        teaches = sorted({t for x in items for t in machine_types.get(x, [])})
        names = " ".join(x.split(":", 1)[1] for x in items)
        rituals = [t for t in teaches if MAGIC_TYPE.search(t.split(":", 1)[-1])]
        if m["graph"] == TUTORIAL:
            shape = "tutorial"
        elif groups[(m["graph"], m["stage"])] >= 3 and last[(m["graph"], m["stage"])] == m["key"]:
            shape = "capstone"
        elif "goal" in reasons:
            shape = "capstone"
        elif rituals:
            shape = "ritual"
        elif "machine" in reasons:
            shape = "power" if POWER_WORDS.search(names) else "new_machine"
        elif reasons <= {"tier", "ladder_base"}:
            shape = "tier_up"
        elif STORAGE_WORDS.search(names):
            shape = "logistics"
        else:
            shape = "new_chain"
        gives = set()
        if "machine" in reasons:
            gives.add("automation")
        if POWER_WORDS.search(names):
            gives.add("power")
        if STORAGE_WORDS.search(names):
            gives.add("storage")
        if "tier" in reasons:
            gives.add("throughput")
        if reasons & {"builds", "shared"} or not gives:
            gives.add("new_item")
        lead = title(items[0])
        built = sorted({r.split(":", 1)[1] for x in items for r in keystones[x].reasons if r.startswith("builds:")})
        if teaches:
            reason = f"First {lead}: new {', '.join(teaches)} recipes."
        elif built:
            reason = f"{lead}: the part that builds {', '.join(built)} machines."
        elif "goal" in reasons:
            reason = f"{lead}: an endgame goal of {gen.graph_names.get(m['graph'], m['graph'])}."
        elif reasons == {"ladder_base"}:
            reason = f"{lead}: the first step of a tier ladder."
        elif reasons <= {"tier", "ladder_base"}:
            reason = f"{lead}: the next tier."
        else:
            reason = f"{lead}: a shared part of {gen.graph_names.get(m['graph'], m['graph'])} machines."
        milestones[m["key"]] = {"shape": shape, "teaches": teaches, "reason": {"en": reason}, "gives": sorted(gives),
                                "effort_minutes": None}
    stages = {str(s["number"]): {"intensity": INTENSITY[s["number"] - 1] if len(model["stages"]) == len(INTENSITY)
                                 else None} for s in model["stages"]}
    return {"format": "arffornia.progression-design/1", "reference": "median solo, effort in minutes",
            "thresholds": DESIGN_THRESHOLDS, "milestones": milestones, "stages": stages}


def throughput(gen: "Generator") -> dict:
    """Items per minute of one machine for each item a machine recipe makes (design rules, throughput register):
    from the recipe's processing time when the dump states one, else 200 ticks. Crafting and hand steps: null."""
    durations = gen.graph.get("durations", {})
    items: dict[str, dict] = {}
    for x, rows in sorted(gen.producers.items()):
        best = None
        for type_idx, _, outputs, recipe_id in rows:
            rtype = gen.types[type_idx]
            if rtype in ASSEMBLY_TYPES or HAND_TYPE.search(rtype.split(":", 1)[-1]):
                continue
            count = sum(out[1] for out in outputs if x in gen.alts[out[0]]) or 1
            ticks = durations.get(recipe_id)
            rate = round(count * 1200 / (ticks or DEFAULT_TICKS), 2)
            row = {"rate": rate, "recipe": recipe_id, "type": rtype, "source": "dump" if ticks else "default"}
            if best is None or rate > best["rate"]:
                best = row
        items[x] = best or {"rate": None, "recipe": None, "type": None, "source": "hand"}
    return {"format": "arffornia.progression-throughput/1", "unit": "items per minute, one machine",
            "default_ticks": DEFAULT_TICKS, "overrides": {}, "items": items}


DEFAULT_TICKS = 200


def flat_effort(model: dict) -> list[dict]:
    """#28 pacing: flags three stages in a row whose median depth moves less than 10 %. Depth stands in for
    effort until the generator estimates minutes (design rules C1)."""
    medians = []
    for stage in sorted({m["stage"] for m in model["milestones"]}):
        efforts = sorted((m["power"] or {}).get("depth", 0) for m in model["milestones"] if m["stage"] == stage)
        medians.append((stage, efforts[len(efforts) // 2]))
    findings = []
    for window in zip(medians, medians[1:], medians[2:]):
        values = [v for _, v in window]
        if max(values) - min(values) <= 0.1 * max(values):
            findings.append({"severity": "warning", "code": "flat_effort",
                             "message": f"stages {window[0][0]} to {window[-1][0]} have the same median depth {values[0]}"})
    return findings


def graph_share(model: dict) -> list[dict]:
    """Design rule P1: a player can skip any one mod, so no graph holds more than 1 - threshold of a stage."""
    findings = []
    for stage in model["stages"]:
        rows = [m for m in model["milestones"] if m["stage"] == stage["number"]]
        for graph, n in sorted(collections.Counter(m["graph"] for m in rows).items()):
            if graph != TUTORIAL and n / len(rows) > 1 - stage["threshold"]:
                findings.append({"severity": "warning", "code": "graph_share",
                                 "message": f"stage {stage['number']}: {graph} holds {n} of {len(rows)} milestones"})
    return findings


def stage_gap(model: dict) -> list[dict]:
    """Pacing per mod: no empty stage between a graph's first and last milestone."""
    findings = []
    for graph, stages in sorted(graph_stages(model).items()):
        for gap in (s for s in range(stages[0], stages[-1]) if s not in stages):
            findings.append({"severity": "warning", "code": "stage_gap",
                             "message": f"{graph} has no milestone on stage {gap}, inside its span {stages[0]} to {stages[-1]}"})
    return findings


def late_entry(model: dict) -> list[dict]:
    """Pacing per mod: an entry machine (tier 0, waiting for nothing after the stage its graph opens) sits on that
    stage or the next one. What it waits for: the milestones that unlock the keystones on its route
    (`power.needs`, else its machine recipe's ingredients), and its prerequisites outside its own graph's stage (the spine
    only orders a stage)."""
    first = {graph: stages[0] for graph, stages in graph_stages(model).items()}
    by_key = {m["key"]: m for m in model["milestones"]}
    unlocked_on = {u["item"]: m["stage"] for m in model["milestones"] for u in m["unlocks"]}
    findings = []
    for m in model["milestones"]:
        if m["graph"] == TUTORIAL:
            continue
        hard = [by_key[p]["stage"] for p in m.get("requires", []) if p in by_key
                and (by_key[p]["graph"] != m["graph"] or by_key[p]["stage"] != m["stage"])]
        keystones = (m.get("power") or {}).get("keystones", {})
        late = []
        for u in m["unlocks"]:
            reasons = keystones.get(u["item"], [])
            if "machine" not in reasons or "goal" in reasons or tier_and_family(u["item"])[0] != 0:
                continue
            needs = (m.get("power") or {}).get("needs")
            if needs is None:
                needs = [i["item"] for i in (u.get("recipe") or {}).get("ingredients") or [] if i]
            inputs = [unlocked_on.get(x, 0) for x in needs]
            if max(hard + inputs, default=0) <= first[m["graph"]] < m["stage"] - 1:
                late.append(u["item"])
        if late:
            findings.append({"severity": "warning", "code": "late_entry",
                             "message": f"{m['graph']}: entry machine {', '.join(late)} on stage {m['stage']}, "
                                        f"the graph opens on stage {first[m['graph']]}"})
    return findings


def graph_stages(model: dict) -> dict[str, list[int]]:
    stages: dict[str, set[int]] = collections.defaultdict(set)
    for m in model["milestones"]:
        if m["graph"] != TUTORIAL:
            stages[m["graph"]].add(m["stage"])
    return {graph: sorted(s) for graph, s in stages.items()}


def placed_bulk(model: dict, machines: set[str], blocks: set[str]) -> list[dict]:
    """Design rules D3: a placed block is asked in small counts, a machine MACHINE_MAX at most, another block
    PLACED_MAX."""
    findings = []
    for m in model["milestones"]:
        for line in (m["validation"] or {}).get("items", []):
            cap = MACHINE_MAX if line["item"] in machines else PLACED_MAX if line["item"] in blocks else None
            if cap is not None and line["count"] > cap:
                findings.append({"severity": "warning", "code": "placed_bulk",
                                 "message": f"{m['key']} asks {line['count']:,} {line['item']}, a placed block (at most {cap})"})
    return findings


DESIGN_RULES = [flat_effort, graph_share, stage_gap, late_entry]


def design_lint(model: dict, extra: pathlib.Path | None = None, graph: dict | None = None) -> list[dict]:
    """Pacing and design rules run on the proposal after the checks. `extra` is a Python file that defines
    `rules(model) -> list[finding]`, for rules written outside this script (initiative #28 design lint). With the
    recipe graph, the placed-block rule runs too."""
    rules = list(DESIGN_RULES)
    if graph:
        ids = [e[0] for e in graph["entries"]]
        machines = {ids[i] for row in graph["types"] for i in row[1]}
        blocks = set(graph.get("blocks", [])) | machines
        rules.append(lambda m: placed_bulk(m, machines, blocks))
    if extra:
        spec = importlib.util.spec_from_file_location("design_rules", extra)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        rules.append(module.rules)
    return [f for rule in rules for f in rule(model)]


def register(gen: Generator, model: dict) -> list[dict]:
    """Every mod of the pack that gets no graph, or only part of one, with the reason."""
    items = collections.Counter(mod_of(x) for x, kind in zip(gen.ids, gen.kind) if kind == rg.ITEM)
    covered = {g["mod_id"] for g in model["graphs"] if g.get("mod_id")}
    gated = collections.Counter(mod_of(u["item"]) for m in model["milestones"] for u in m["unlocks"])
    own_mechanics = collections.Counter(mod_of(x) for x, rows in gen.producers.items()
                                        if rows and all(HAND_TYPE.search(gen.types[r[0]].split(":", 1)[-1])
                                                        for r in rows))
    rows = []
    for mod in sorted(items):
        reasons = []
        if mod in EXCLUDED_MODS:
            reasons.append("vanilla, the hub or a common namespace")
        elif mod in DECORATIVE_MODS:
            reasons.append("decoration or world generation")
        elif mod in gen.params.exclude:
            reasons.append("excluded by --exclude")
        elif gated[mod] == 0:
            reasons.append("no assembled machine, part or tier step to gate")
        if gated[mod] and mod in gen.capped and gen.capped[mod][0] < gen.capped[mod][1]:
            reasons.append(f"{gen.capped[mod][0]} of {gen.capped[mod][1]} keystone units kept (--max-per-mod)")
        if own_mechanics[mod]:
            n = own_mechanics[mod]
            reasons.append(f"{n} item{'s' if n > 1 else ''} made by its own rituals, altars or infusions, left untouched")
        if reasons:
            rows.append({"mod": mod, "items": items[mod], "status": "partial" if mod in covered else "excluded",
                         "reasons": reasons})
    return rows


def register_markdown(rows: list[dict]) -> str:
    excluded = sum(r["status"] == "excluded" for r in rows)
    lines = ["# Excluded or partial mods", "",
             "Generated by `make progression-generate` ([generator](generator.md)). A mod that does not fit the",
             "progression is listed here with the reason instead of being forced into it. Its own mechanics",
             "(altars, rituals, infusions) are never rewritten: the generator only gates items made on a",
             "crafting grid. Edit the lists in `scripts/progression_gen.py`, not this page.", "",
             f"{excluded} mods have no graph, {len(rows) - excluded} have a partial one.", "",
             "| Mod | Items | Status | Reason |", "|---|---|---|---|"]
    lines += [f"| `{r['mod']}` | {r['items']} | {r['status']} | {'; '.join(r['reasons'])} |" for r in rows]
    return "\n".join(lines)


def compare(proposal: dict, reference: dict) -> dict:
    """How many of the hand tree's unlocks the generator also gates, for the mods both cover."""
    proposed = {u["item"] for m in proposal["milestones"] for u in m["unlocks"]}
    mods = {g["mod_id"] for g in proposal["graphs"]}
    hand = {u["item"] for m in reference["milestones"] for u in m["unlocks"] if mod_of(u["item"]) in mods}
    return {"hand_unlocks": len(hand), "also_gated": len(hand & proposed),
            "recall": round(len(hand & proposed) / len(hand), 3) if hand else None}


def checklist(gen: Generator, model: dict, reference: dict) -> dict:
    """Decision of 29 Nov 2026: the hand-made graphs are a checklist, not a base. For every hand graph, where each
    of its unlocks went in the proposal and why, the keystones the generator adds in the same mods, and the
    machines of those mods that stay free."""
    at = {u["item"]: m for m in model["milestones"] for u in m["unlocks"]}
    keystones = gen.keystones
    out = []
    for g in reference["graphs"]:
        hand = [m for m in reference["milestones"] if m["graph"] == g["key"]]
        items = {u["item"] for m in hand for u in m["unlocks"]}
        mods = sorted({mod_of(x) for x in items} - EXCLUDED_MODS)
        rows = []
        for m in hand:
            own = {u["item"] for u in m["unlocks"]}
            for x in sorted(own):
                row = {"item": x, "hand_milestone": m["key"], "hand_stage": m["stage"]}
                if x in at:
                    p = at[x]
                    row.update(status="kept" if p["stage"] == m["stage"] else "moved", stage=p["stage"],
                               milestone=p["key"], roles=keystones[x].reasons, why=keystones[x].why_stage,
                               needs=sorted((j, keystones[j].stage) for j in keystones[x].direct),
                               with_items=sorted(u["item"] for u in p["unlocks"] if u["item"] not in own))
                else:
                    row.update(status="dropped", why=[gen.why_not.get(x) or ("no recipe makes it" if x not in
                                                                              gen.producers else "not a keystone")])
                    row.update(open_from(gen, x))
                rows.append(row)
        added = [{"item": k.item, "stage": k.stage, "milestone": at[k.item]["key"], "roles": k.reasons,
                  "why": k.why_stage}
                 for k in sorted(keystones.values(), key=lambda k: (k.stage, k.item))
                 if k.mod in mods and k.item not in items and k.item in at]
        free = [{"item": x, "why": gen.why_not.get(x, "not a keystone")}
                for x in sorted(gen.machines) if mod_of(x) in mods and x not in keystones]
        counts = collections.Counter(r["status"] for r in rows)
        out.append({"graph": g["key"], "name": g["name"], "mods": mods, "hand_milestones": len(hand),
                    "milestones": len({at[k.item]["key"] for k in keystones.values() if k.mod in mods and k.item in at}),
                    "counts": {s: counts.get(s, 0) for s in ("kept", "moved", "dropped")} | {"added": len(added)},
                    "unlocks": rows, "added": added, "machines_free": free})
    return {"format": "arffornia.progression-checklist/1", "graphs": out}


def open_from(gen: Generator, item: str) -> dict:
    """A free item still waits for the gated items on its shallowest route: the stage of the latest one."""
    i = gen.pack.index.get((rg.ITEM, item))
    if i is None or gen.depth[i] < 0:
        return {"open_at": None, "via": None}
    gated = [gen.keystones[gen.pack.ids[j]] for j in gen.keys[i] if gen.pack.ids[j] in gen.keystones]
    last = max(gated, key=lambda k: (k.stage, k.item), default=None)
    return {"open_at": last.stage if last else 1, "via": last.item if last else None}


def checklist_table(data: dict) -> list[str]:
    lines = ["| Hand graph | Mods | Hand milestones | Generated milestones | Kept | Moved | Dropped | Added | Machines left free |",
             "|---|---|---|---|---|---|---|---|---|"]
    for g in data["graphs"]:
        c = g["counts"]
        lines.append(f"| {g['name']['en']} | {', '.join(g['mods'])} | {g['hand_milestones']} | {g['milestones']} | "
                     f"{c['kept']} | {c['moved']} | {c['dropped']} | {c['added']} | {len(g['machines_free'])} |")
    return lines


def checklist_markdown(data: dict) -> str:
    lines = ["# Hand graphs against the proposal", "",
             "Each hand-made unlock: kept on its stage, moved to another stage, or dropped, with the generator's "
             "reason. Added: keystones of the same mods that the hand graph does not have.", ""] + checklist_table(data)
    for g in data["graphs"]:
        lines += ["", f"## {g['name']['en']}", "", "Stage of a dropped unlock: the stage its recipe route opens, as a free item.",
                  "", "| Unlock | Hand stage | Status | Stage | Why |", "|---|---|---|---|---|"]
        for r in g["unlocks"]:
            stage = r.get("stage", r.get("open_at") or "")
            lines.append(f"| `{r['item']}` | {r['hand_stage']} | {r['status']} | {stage} | {'; '.join(r['why'])} |")
        if g["added"]:
            lines += ["", "| Added | Stage | Roles |", "|---|---|---|"]
            lines += [f"| `{a['item']}` | {a['stage']} | {', '.join(a['roles'])} |" for a in g["added"]]
    return "\n".join(lines)


def verdict(checks: dict) -> list[str]:
    """Reasons the proposal is not acceptable as a draft: errors, leaks, cycles, an unreachable threshold."""
    problems = []
    by_code = checks["summary"]["by_code"]
    for code in ("cycle", "requires_later_stage", "not_completable", "delivers_own_unlock", "never_craftable",
                 "unknown_item", "leak", "missing_link", "unlock_unusable", "no_validation", "unwrapped_original",
                 "crafter_retired"):
        if by_code.get(code):
            problems.append(f"{code}: {by_code[code]}")
    stage_errors: dict[str, list[str]] = collections.defaultdict(list)
    for n, st in checks["stages"].items():
        for code in sorted({f["code"] for f in st["findings"] if f["severity"] == "error"}):
            stage_errors[code].append(n)
    for code, stages in sorted(stage_errors.items()):
        if code != "threshold_unreachable":
            problems.append(f"{code}: stage {', '.join(stages)}")
    if stage_errors.get("threshold_unreachable"):
        problems.append(f"stages below their threshold: {', '.join(stage_errors['threshold_unreachable'])}")
    return problems


def report(stats: dict, checks: dict, problems: list[str], design: list[dict], comparison: dict | None) -> str:
    s = checks["summary"]
    lines = ["| | Count |", "|---|---|",
             f"| Mods with a graph | {stats['mods']}, {stats['magic_mods']} of them tagged magic |",
             f"| Tags | {', '.join(f'{t} {n}' for t, n in stats['tags'].items())} |",
             f"| Mods with a graph and no entry in the tags file | {', '.join(stats['untagged']) or 'none'} |",
             f"| Keystones gated | {stats['keystones']} |",
             f"| Milestones proposed | {stats['milestones']} |",
             f"| Milestones with a curated name | {stats['names']['curated']} |",
             f"| Milestones with a cross-graph link | {stats['cross_graph_links']} |",
             f"| Badges: ok / warning / error | {s['ok']} / {s['warning']} / {s['error']} |", ""]
    lines += ["| Keystone reason | Count |", "|---|---|"] + [f"| {k} | {v} |" for k, v in stats["by_reason"].items()]
    lines += ["", "| Stage | Milestones | Pack items delivered |", "|---|---|---|"]
    lines += [f"| {k} | {v} | {stats['load'][k]:,} |" for k, v in stats["per_stage"].items()]
    lines += ["", "| Check code | Findings |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in s["by_code"].items()]
    if design:
        lines += ["", "| Design lint | Message |", "|---|---|"] + [f"| `{f['code']}` | {f['message']} |" for f in design]
    lines += ["", f"Not keystones, as the milestone lock cannot wrap them (locked-recipes R4): {len(stats['unwrappable'])}"]
    if stats["unwrappable"]:
        lines += ["", "| Item | Role | Why |", "|---|---|---|"]
        lines += [f"| `{row['item']}` | {', '.join(row['reasons'])} | {row['why']} |" for row in stats["unwrappable"]]
    lines += ["", f"Originals replaced by a staged equivalent (staged-equivalents.json): {len(stats['equivalents'])}"]
    if stats["equivalents"]:
        lines += ["", "| Recipe | Item | Milestone |", "|---|---|---|"]
        lines += [f"| `{row['recipe']}` | `{row['item']}` | `{row['milestone']}` |" for row in stats["equivalents"]]
    if comparison:
        lines += ["", f"Hand tree comparison: {comparison['also_gated']} of {comparison['hand_unlocks']} hand-made "
                      f"unlocks of the same mods are keystones here (recall {comparison['recall']})."]
    if stats.get("cross_mod"):
        lines += ["", "Cross-mod alternatives (spec 029), priced on base routes (L_base) and with every alternative "
                      "open by the stage (L_best):", ""]
        lines += ["| Stage | Components asked | L_base | L_best | Component saving | Stage saving |", "|---|---|---|---|---|---|"]
        for st in stats["cross_mod"]["stages"]:
            pct = (lambda v: f"{v:.0%}" if v is not None else "")
            lines.append(f"| {st['stage']} | {', '.join(f'{k} x{v}' for k, v in st['components'].items())} | {st['l_base']} | "
                         f"{st['l_best']} | {pct(st['component_saving'])} | {pct(st['stage_saving'])} |")
        lines += ["", "| Alternative | Gain | Opens at stage |", "|---|---|---|"]
        lines += [f"| `{a['recipe']}` | {a.get('gain')} | {a.get('opens') or 'never'} |" for a in stats["cross_mod"]["alternatives"]]
    lines += ["", "Verdict: " + ("clean" if not problems else "; ".join(problems))]
    return "\n".join(lines)


def write_json(path: pathlib.Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def write_pinned(graph: dict, params: Params, args: argparse.Namespace) -> int:
    try:
        model = generate_pinned(graph, params, json.loads(args.pin.read_text(encoding="utf-8")))
    except ValueError as error:
        print(f"progression_gen: {error}", file=sys.stderr)
        return 2
    checks = progression_check.build(model, graph)
    write_json(args.output, model)
    if args.checks:
        write_json(args.checks, checks)
    problems = verdict(checks)
    per_stage = collections.Counter(m["stage"] for m in model["milestones"])
    print(f"{len(model['milestones'])} pinned milestones, {' / '.join(str(per_stage[s['number']]) for s in model['stages'])} "
          f"per stage. Verdict: {'clean' if not problems else '; '.join(problems)}")
    return 1 if problems else 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("graph", type=pathlib.Path, help="output of recipe_graph.py compact")
    parser.add_argument("-o", "--output", type=pathlib.Path, required=True, help="proposal snapshot JSON")
    parser.add_argument("--checks", type=pathlib.Path, help="editor checks of the proposal (progression_check.py)")
    parser.add_argument("--report", type=pathlib.Path, help="Markdown summary")
    parser.add_argument("--register", type=pathlib.Path, help="Markdown page of excluded or partial mods")
    parser.add_argument("--design", type=pathlib.Path, help="design lint inputs per milestone and stage (sidecar JSON)")
    parser.add_argument("--throughput", type=pathlib.Path, help="throughput register: items per minute per item")
    parser.add_argument("--compare", type=pathlib.Path, help="a snapshot to compare with, e.g. the converted hand tree")
    parser.add_argument("--design-lint", type=pathlib.Path, help="Python file with extra design rules: rules(model)")
    parser.add_argument("--tags", type=pathlib.Path, help="mod tags file (arffornia.progression-mod-tags/1)")
    parser.add_argument("--tutorial", type=pathlib.Path,
                        help="stage 1 tutorial file (arffornia.progression-tutorial/1); without it stage 1 is per mod")
    parser.add_argument("--pin", type=pathlib.Path,
                        help=f"hand-made order ({PIN_FORMAT}): build exactly its milestones instead of proposing some; "
                             "only --checks, --tags and --tutorial apply")
    parser.add_argument("--checklist", type=pathlib.Path,
                        help="with --compare: JSON of each hand graph against the proposal, Markdown next to it")
    parser.add_argument("--names", type=pathlib.Path,
                        help="curated milestone names file (arffornia.progression-names/1); mechanical names otherwise")
    parser.add_argument("--basics", type=pathlib.Path,
                        help='JSON {"<stage>": {"basics": ["arffornia:<item>", ...], "flagship": "arffornia:<item>"}}: '
                             'the Arffornia basics and flagship of each stage (the older {"<stage>": [...]} still reads)')
    defaults = Params()
    parser.add_argument("--stage-weights", default=",".join(f"{w:g}" for w in defaults.stage_weights),
                        help="relative milestone share per stage; their count is the number of stages")
    parser.add_argument("--no-spine", action="store_true", help="do not chain the milestones of a graph within a stage")
    for name in ("magic_from", "max_unlocks", "shared_min", "max_per_mod", "max_per_big_mod", "big_mod",
                 "basics_per_milestone"):
        parser.add_argument("--" + name.replace("_", "-"), type=int, default=getattr(defaults, name))
    for name in ("weight_tier", "weight_reach", "load_base", "load_growth", "module_share"):
        parser.add_argument("--" + name.replace("_", "-"), type=float, default=getattr(defaults, name))
    parser.add_argument("--exclude", default="", help="comma-separated namespaces that get no graph")
    parser.add_argument("--emit-029", action="store_true",
                        help="write the spec 029 fields (machines, components, milestone machines, graph categories); "
                             "only once the website and launcher readers accept them")
    parser.add_argument("--catalogue", type=pathlib.Path, default=rg.CATALOGUE, help="machine catalogue (spec 029)")
    args = parser.parse_args(argv)
    if args.pin:
        kept = {"graph", "output", "pin", "checks", "tags", "tutorial"}
        ignored = sorted(k for k, v in vars(args).items() if k not in kept and v != parser.get_default(k))
        if ignored:
            parser.error("--pin does not take " + ", ".join("--" + k.replace("_", "-") for k in ignored))

    mod_tags = json.loads(args.tags.read_text(encoding="utf-8")) if args.tags else {}
    tags = mod_tags.get("mods", {})
    try:
        basics, flagships = load_basics(json.loads(args.basics.read_text(encoding="utf-8"))) if args.basics else ({}, {})
        tutorial, tutorial_module = (load_tutorial(json.loads(args.tutorial.read_text(encoding="utf-8")))
                                     if args.tutorial else ((), []))
    except ValueError as error:
        print(f"progression_gen: {error}", file=sys.stderr)
        return 2
    names = json.loads(args.names.read_text(encoding="utf-8"))["milestones"] if args.names else {}
    params = Params(stage_weights=tuple(float(w) for w in args.stage_weights.split(",")), tutorial=tuple(tutorial),
                    spine=not args.no_spine, magic_from=args.magic_from, max_unlocks=args.max_unlocks,
                    shared_min=args.shared_min, max_per_mod=args.max_per_mod, max_per_big_mod=args.max_per_big_mod,
                    big_mod=args.big_mod, tags={mod: tuple(t) for mod, t in tags.items()},
                    mod_names=mod_tags.get("names", {}), weight_tier=args.weight_tier,
                    weight_reach=args.weight_reach, load_base=args.load_base, load_growth=args.load_growth,
                    module_share=args.module_share, basics_per_milestone=args.basics_per_milestone,
                    basics=basics, flagships=flagships, tutorial_module=tuple(tutorial_module), names=names,
                    exclude=frozenset(x for x in args.exclude.split(",") if x),
                    categories=mod_tags, catalogue=rg.load_catalogue(args.catalogue), emit_029=args.emit_029)
    graph = rg.load_graph(args.graph)
    if args.pin:
        return write_pinned(graph, params, args)
    try:
        model, stats, gen = generate(graph, params, source=f"progression_gen.py {args.graph.name}")
    except ValueError as error:
        print(f"progression_gen: {error}", file=sys.stderr)
        return 2
    write_json(args.output, model)
    checks = progression_check.build(model, graph)
    if args.checks:
        write_json(args.checks, checks)
    if args.design:
        args.design.write_text(json.dumps(design_fields(gen, model), indent=1) + "\n", encoding="utf-8")
    if args.throughput:
        args.throughput.write_text(json.dumps(throughput(gen), indent=1) + "\n", encoding="utf-8")
    if args.register:
        args.register.write_text(register_markdown(register(gen, model)) + "\n", encoding="utf-8")
    reference = json.loads(args.compare.read_text(encoding="utf-8")) if args.compare else None
    comparison = compare(model, reference) if reference else None
    problems = verdict(checks)
    lint = design_lint(model, args.design_lint, graph) + names_lint(model, stats["names"])
    text = report(stats, checks, problems, lint, comparison)
    if reference and args.checklist:
        data = checklist(gen, model, reference)
        args.checklist.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        args.checklist.with_suffix(".md").write_text(checklist_markdown(data) + "\n", encoding="utf-8")
        text += "\n\n" + "\n".join(checklist_table(data))
    if args.report:
        args.report.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
