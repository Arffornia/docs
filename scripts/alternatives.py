#!/usr/bin/env python3
"""Cross-mod alternative recipes (spec 029): raw cost, gains, opening stages, breadth and the alternative lints.

  python3 scripts/alternatives.py <graph.json> [--model snapshot.json] [--tags mod-tags.json]
                                  [--catalogue machines.json] [-o report.json] [--markdown report.md]

<graph.json> is recipe_graph.py compact output: its `routes` carry the recipe fields of spec 029 (route, drive,
process, role). Without --model, the lints that need stages (opening stages, breadth, base_forces_mod,
alt_earlier_than_base, FE-only machines) are skipped and said so. Stdlib, plus scipy for `alt_loop`.
Exit code 1 on an error finding.
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import re
import sys
from dataclasses import dataclass

import recipe_graph as rg

FORMAT = "arffornia.alternatives/1"
BYPRODUCT_FLOOR = 0.25
FREE = frozenset({"minecraft:water", "minecraft:lava", "minecraft:flowing_water", "minecraft:flowing_lava"})
NEUTRAL_DRIVES = frozenset({"drive:firebox"})
GAIN_CAP = 2.0
GAIN_FLOOR, SKIP_STEP_FLOOR = 1.10, 1.00
TIERS = {1: (1.15, 1.50), 2: (1.50, 2.00)}
SKIP_STEP_BAND = (1.00, 1.50)
GAIN_TOLERANCE = 0.10
CHAIN_WARNING, CHAIN_ERROR = 3.0, 4.0
BREADTH_BAND = (0.10, 0.40)
STAGE_SHARE_MIN = 0.05
MAX_ALTERNATIVES, MAX_PER_MOD = 3, 1
LOOP_EPSILON = 1e-6
EPSILON = 1e-9
MAX_DEPTH = 8
MAX_OUTPUTS = 4
# A byproduct never pays for more than half of a craft: in a full pack, recycling and ore lines credit each other
# around cycles until every price reaches the floor of 0.
CREDIT_CAP = 0.5
# Grown resources that make other items (Mystical Agriculture essence): multiplier recipes by spec 029.
GROWN = re.compile(r"^mysticalagriculture:.*_essence$")
WHYS = ("better_material", "byproduct_use", "skip_step", "spare_drive", "abundant_input")
ROLES = {
    "structure": ("tech", "decoration", "exploration"),
    "motion": ("tech", "energy", "logistics", "transport"),
    "energy": ("energy", "tech", "magic"),
    "control": ("tech", "storage", "logistics"),
    "storage": ("storage",),
    "binding": ("magic", "agriculture", "food"),
    "organic": ("agriculture", "food", "magic"),
    "heat": ("energy", "tech", "magic", "agriculture"),
    "optics": ("tech", "storage", "magic"),
}
# Tag kinds that name a resource family (`c:ingots/iron`), with the family units one item holds.
FAMILY_KINDS = {"ingots": 1.0, "raw_materials": 1.0, "ores": 1.0, "dusts": 1.0, "gems": 1.0,
                "crushed_raw_materials": 1.0, "nuggets": 1 / 9, "storage_blocks": 9.0}


def finding(severity: str, code: str, message: str, subject: str, **extra) -> dict:
    return {"severity": severity, "code": code, "message": message, "subject": subject,
            **{k: v for k, v in extra.items() if v is not None}}


@dataclass
class Recipe:
    id: str
    inputs: list[tuple[tuple[int, ...], float]]
    outputs: list[tuple[int, float]]
    chance: bool
    multiplier: bool = False


class Book:
    """The compact graph as priced recipes: canonical items (fluids merged with their tags), amounts per craft."""

    def __init__(self, graph: dict):
        entries = graph["entries"]
        canon, members, _ = rg.merge_fluids(entries)
        self.ids = [e[0] for e in entries]
        self.kinds = [e[1] for e in entries]
        self.index = {(e[1], e[0]): canon[i] for i, e in enumerate(entries)}
        alts = [tuple(dict.fromkeys(y for x in a for y in members.get(x, (canon[x],)))) for a in graph["alts"]]
        self.free = {i for i, id_ in enumerate(self.ids) if id_ in FREE or id_.startswith(rg.DRIVE_PREFIX)}
        world = rg.tagged_world_items(graph) | set(rg.WORLD_ITEMS)
        self.world = {i for i, id_ in enumerate(self.ids) if id_ in world and self.kinds[i] == rg.ITEM}
        family = families(graph.get("tags", {}))
        self.recipes: list[Recipe] = []
        for _, ins, outs, rid in graph["recipes"]:
            inputs = [(alts[s[0]], float(s[1])) for s in ins if alts[s[0]]]
            outputs, chance = [], False
            for o in outs:
                if alts[o[0]]:
                    p = o[3] if len(o) > 3 else 1.0
                    chance |= p < 1
                    outputs.append((alts[o[0]][0], float(o[1]) * p))
            recipe = Recipe(rid, inputs, outputs, chance)
            recipe.multiplier = self._multiplies(recipe, family, rid in graph.get("routes", {}))
            self.recipes.append(recipe)
        self.by_id = {r.id: r for r in self.recipes}
        # The output a recipe is for: an Arffornia machine recipe's component, else its first output.
        self.main: dict[str, int] = {}
        for rid, route in graph.get("routes", {}).items():
            x = self.item(main_result(route) or "")
            if x is not None:
                self.main[rid] = x

    def main_of(self, r: Recipe) -> int:
        return self.main.get(r.id, r.outputs[0][0] if r.outputs else -1)

    def unit(self, x: int) -> float:
        """The price of one unit of a raw resource: 1 per item, 1 per 1,000 mB of a fluid."""
        return 1.0 if self.kinds[x] == rg.ITEM else 0.001

    def item(self, id_: str) -> int | None:
        if id_.startswith("#"):
            return self.index.get((rg.FLUID, id_))
        return self.index.get((rg.ITEM, id_), self.index.get((rg.FLUID, id_)))

    def _multiplies(self, recipe: Recipe, family: dict[str, tuple[str, float]], is_machine_route: bool) -> bool:
        """Spec 029 multiplier recipes: they return more of a resource family than they take (ore doubling,
        budding growth), or more of an item than they consume. An Arffornia component made with essence is not one."""
        if not is_machine_route and any(GROWN.match(self.ids[x]) for options, _ in recipe.inputs for x in options):
            return True
        taken, given = collections.Counter(), collections.Counter()
        for options, amount in recipe.inputs:
            found = next((family[self.ids[x]] for x in options if self.ids[x] in family), None)
            if found:
                taken[found[0]] += amount * found[1]
        for x, amount in recipe.outputs:
            if self.ids[x] in family:
                name, weight = family[self.ids[x]]
                given[name] += amount * weight
        if any(given[name] > taken[name] + EPSILON for name in taken if taken[name] > 0):
            return True
        consumed = collections.Counter()
        for options, amount in recipe.inputs:
            if len(options) == 1:
                consumed[options[0]] += amount
        return any(consumed[x] and amount > consumed[x] + EPSILON for x, amount in recipe.outputs)


def families(tags: dict) -> dict[str, tuple[str, float]]:
    out: dict[str, tuple[str, float]] = {}
    for tag in sorted(tags):
        parts = tag.split(":", 1)[-1].split("/")
        if len(parts) == 2 and parts[0] in FAMILY_KINDS:
            for member in tags[tag]:
                out.setdefault(member, (parts[1], FAMILY_KINDS[parts[0]]))
    return out


class Costs:
    """Raw cost `R` of spec 029 over the recipes of `book` not in `exclude`. A raw item (no recipe, or a world
    resource: ores, raw drops, logs, crops) costs 1 (1 per 1,000 mB); water, lava and drives cost 0; a made item the
    cheapest of its recipes' inputs less the credit of their other outputs, per item made, floored at 0. The walk
    stops at depth 8 or on a cycle, where the item counts as raw. An Arffornia component inside another one is priced
    by a walk of its own, and no walk reuses what another one cut, so a price does not depend on what was asked before.
    Multiplier recipes count only with `multipliers`.
    A recipe with more than `MAX_OUTPUTS` outputs is a lossy read of a multi-step recipe (sequenced assembly, loot)
    and prices nothing."""

    def __init__(self, book: Book, exclude: frozenset[str] = frozenset(), multipliers: bool = False):
        self.book = book
        self.active = [r for r in book.recipes if r.id not in exclude and (multipliers or not r.multiplier)
                       and len({x for x, _ in r.outputs}) <= MAX_OUTPUTS]
        self.producers: dict[int, list[Recipe]] = collections.defaultdict(list)
        for r in self.active:
            for x in dict.fromkeys(x for x, _ in r.outputs):
                self.producers[x].append(r)
        self.made_on_purpose = {book.main_of(r) for r in self.active}
        self.prices: dict[int, float] = {}
        self._asked: set[int] = set()
        self._met: dict[int, set[int]] = {}
        self._meets: set[int] = set()
        self.memo: dict[int, float] = {}
        self._local: dict[int, float] = {}
        self._stack: set[int] = set()

    def _raw(self, x: int) -> bool:
        return x not in self.producers or x in self.book.world

    def value(self, x: int) -> float:
        return self._component(x)[0]

    def _component(self, x: int) -> tuple[float, bool]:
        """The price of `x` by its own walk, and whether that walk met an item already being priced. A price is kept
        with the components its walk met, and is not reused while one of them is being priced."""
        if x not in self.prices or self._met[x] & self._asked:
            outer = self.memo, self._local, self._stack, self._meets
            self.memo, self._local, self._stack, self._meets = {}, {}, set(), set()
            self._asked.add(x)
            try:
                price = self._r(x, 0)[0]
            finally:
                self._asked.discard(x)
                meets = self._meets
                self.memo, self._local, self._stack, self._meets = outer
            if meets & self._asked:
                self._meets |= meets
                return price, True
            self.prices[x], self._met[x] = price, meets
        self._meets |= self._met[x]
        return self.prices[x], False

    def _r(self, x: int, depth: int) -> tuple[float, bool]:
        if x in self.book.free:
            return 0.0, False
        if x in self.memo:
            return self.memo[x], False
        if self._raw(x):
            return self.book.unit(x), False
        if x in self._stack or depth >= MAX_DEPTH:
            return self.book.unit(x), True
        if x in self._local:
            return self._local[x], True
        if depth and self.book.ids[x].startswith("arffornia:"):
            self._meets.add(x)
            if x in self._asked:
                return self.book.unit(x), True
            return self._component(x)
        self._stack.add(x)
        best, cut = math.inf, False
        for r in self.producers[x]:
            value, c = self._recipe(r, x, depth)
            cut |= c
            best = min(best, value)
        self._stack.discard(x)
        if math.isinf(best):
            best = self.book.unit(x)
        if cut:
            self._local[x] = best
        else:
            self.memo[x] = best
        return best, cut

    def _recipe(self, r: Recipe, x: int, depth: int) -> tuple[float, bool]:
        cost, cut = 0.0, False
        for options, amount in r.inputs:
            best = math.inf
            for o in options:
                v, c = self._r(o, depth + 1)
                cut |= c
                best = min(best, v)
            cost += amount * best
        made = collections.Counter()
        for y, amount in r.outputs:
            made[y] += amount
        if made[x] <= 0:
            return math.inf, cut
        if x != self.book.main_of(r):
            # Spec 029: an item only ever made as a byproduct is priced at the floor, not by splitting the craft; one
            # that some recipe makes on purpose is priced by those recipes.
            return (math.inf if x in self.made_on_purpose else BYPRODUCT_FLOOR * self.book.unit(x)), cut
        credits = 0.0
        for y, amount in made.items():
            if y == x or y in self.book.free:
                continue
            if any(p is not r for p in self.producers.get(y, ())) or y in self.book.world:
                v, c = self._r(y, depth + 1)
                cut |= c
            else:
                v = BYPRODUCT_FLOOR * self.book.unit(y)
            credits += amount * v
        return max(0.0, (cost - min(credits, CREDIT_CAP * cost)) / made[x]), cut

    def recipe(self, recipe_id: str, item: int) -> float:
        """`R` of `item` made by one recipe, whatever the cheapest route is."""
        r = self.book.by_id.get(recipe_id)
        if r is None:
            return math.inf
        self.memo, self._local, self._stack, self._asked = {}, {}, {item}, {item}
        try:
            return self._recipe(r, item, 0)[0]
        finally:
            self._stack, self._asked, self._meets = set(), set(), set()

    def of(self, id_: str) -> float:
        x = self.book.item(id_)
        return self.value(x) if x is not None else 1.0


def main_result(route: dict) -> str | None:
    """The component a route makes: its first Arffornia output (item or fluid), else its first item."""
    keys = [r.get("item") or r.get("fluid") for r in route["results"]]
    return next((k for k in keys if k and k.startswith("arffornia:")), next((r["item"] for r in route["results"] if r.get("item")), None))


def output_count(route: dict, item: str) -> float:
    return sum(r.get("count", r.get("amount", 1)) for r in route["results"] if (r.get("item") or r.get("fluid")) == item) or 1


def input_key(entry: dict) -> str | None:
    return entry.get("item") or entry.get("fluid")


class Context:
    def __init__(self, graph: dict, model: dict | None, mod_tags: dict | None, catalogue: dict):
        self.graph, self.model, self.catalogue = graph, model, catalogue
        self.machines = catalogue.get("machines", {})
        self.routes: dict[str, dict] = graph.get("routes", {})
        self.alternatives = {rid: r for rid, r in self.routes.items() if r.get("kind") == "alternative"}
        self.tags = graph.get("tags", {})
        self.fluid_names: dict[str, set[str]] = collections.defaultdict(set)
        for id_, kind in graph["entries"]:
            if kind != rg.ITEM and not id_.startswith("#"):
                self.fluid_names[id_.rsplit("/", 1)[-1].split(":")[-1]].add(id_.split(":")[0])
        self.mod_categories = categories_of_mods(mod_tags) if mod_tags else {}
        self.decided = {(d["item"], i) for d in catalogue.get("decided_inputs", []) for i in d["inputs"]}

    def neutral(self, entry: dict) -> bool:
        """Vanilla, Arffornia, or a tag with such a member. A fluid tag no fluid of the pack matches comes from some
        other mod: not neutral."""
        key = input_key(entry)
        if self.mods(key):
            return False
        return not (entry.get("fluid") and key.startswith("#") and not self.fluid_names.get(key.rsplit("/", 1)[-1].split(":")[-1]))

    def mods(self, key: str | None) -> list[str]:
        return rg.input_mods(key, self.tags, self.fluid_names) if key else []

    def currencies(self, route: dict) -> set[str]:
        """What a recipe spends besides vanilla and Arffornia items: each mod item, each mod-only tag or fluid tag,
        and a drive other than the firebox."""
        out = set()
        for entry in route["inputs"]:
            key = input_key(entry)
            if self.neutral(entry):
                continue
            mods = self.mods(key)
            out.add(f"tag:{key}" if key.startswith("#") else f"mod:{mods[0]}")
        if route.get("drive") and route["drive"] not in NEUTRAL_DRIVES:
            out.add(route["drive"])
        return out

    def families(self, route: dict) -> set[str]:
        fam = families(self.tags)
        out = set()
        for entry in route["inputs"]:
            key = input_key(entry) or ""
            if key.startswith("#"):
                parts = key[1:].split(":", 1)[-1].split("/")
                if len(parts) == 2:
                    out.add(parts[1])
            elif key in fam:
                out.add(fam[key][0])
        return out


def categories_of_mods(mod_tags: dict) -> dict[str, list[str]]:
    """Display categories of each mod (spec 029): the categories whose tags meet the mod's, in priority order, its
    `primary` first."""
    categories = mod_tags.get("categories", {})
    primary = mod_tags.get("primary", {})
    out = {}
    for mod, tags in mod_tags.get("mods", {}).items():
        found = [name for name, c in categories.items() if set(c["tags"]) & set(tags)]
        if mod in primary:
            found = [primary[mod]] + [c for c in found if c != primary[mod]]
        out[mod] = found
    return out


def opening_stages(graph: dict, model: dict, ids: list[str]) -> tuple[dict[str, int], int | None]:
    """The first stage where each recipe of `ids` runs with every milestone of that stage and earlier done (its
    inputs, its drive and its machine all reachable), and the first stage where FE generators of two or more mods
    are (the stage FE becomes a neutral drive)."""
    pack = rg.Pack(graph, model, mod_locks=True)
    where = {rid: i for i, rid in enumerate(pack.recipe_ids)}
    stages = sorted({m["stage"] for m in model["milestones"]} | {s["number"] for s in model.get("stages", [])}) or [1]
    fe_rows = [(i, rid.split("/")[-1].split(":")[0]) for i, rid in enumerate(pack.recipe_ids)
               if rid.startswith(f"{rg.DRIVE_TYPE}/fe/")]
    opens: dict[str, int] = {}
    fe_stage = None
    for n in stages:
        done = frozenset(m["key"] for m in model["milestones"] if m["stage"] <= n) | rg.stage_tokens(n)
        avail = pack.reach(done)

        def runs(i: int) -> bool:
            owner = pack.owner[i]
            return (owner is None or owner in done) and all(any(avail[a] for a in slot) for slot in pack.slots[i])

        for rid in ids:
            if rid not in opens and rid in where and runs(where[rid]):
                opens[rid] = n
        if fe_stage is None and len({mod for i, mod in fe_rows if runs(i)}) >= 2:
            fe_stage = n
    return opens, fe_stage


def first_milestones(graph: dict, model: dict, opens: dict[str, int], ids: list[str]) -> dict[str, str]:
    """The earliest milestone of its opening stage whose completion makes each alternative runnable; none when it runs
    as soon as the stage opens, or when it needs two milestones together."""
    pack = rg.Pack(graph, model, mod_locks=True)
    where = {rid: i for i, rid in enumerate(pack.recipe_ids)}
    anc = pack.ancestors
    out = {}
    for rid in ids:
        if rid not in opens or rid not in where:
            continue
        n, i = opens[rid], where[rid]
        before = frozenset(m["key"] for m in model["milestones"] if m["stage"] < n) | rg.stage_tokens(n)
        owner = pack.owner[i]

        def runs(done: frozenset[str]) -> bool:
            avail = pack.reach(done)
            return (owner is None or owner in done) and all(any(avail[a] for a in slot) for slot in pack.slots[i])

        if runs(before):
            continue
        in_stage = sorted((m["key"] for m in model["milestones"] if m["stage"] == n), key=lambda k: (len(anc[k]), k))
        first = next((k for k in in_stage if runs(before | {k} | anc[k])), None)
        if first:
            out[rid] = first
    return out


def asked_per_stage(model: dict) -> dict[int, collections.Counter]:
    asked: dict[int, collections.Counter] = collections.defaultdict(collections.Counter)
    for m in model["milestones"]:
        for i in (m.get("validation") or {}).get("items", []) if (m.get("validation") or {}).get("type") == "deliver" else []:
            asked[m["stage"]][i["item"]] += i["count"]
    for stage in model.get("stages", []):
        for i in stage.get("module") or []:
            asked[stage["number"]][i["item"]] += i["count"]
    return asked


def component_stages(model: dict) -> dict[str, int]:
    out: dict[str, int] = {}
    for stage, counter in sorted(asked_per_stage(model).items()):
        for item in counter:
            out.setdefault(item, stage)
    return out


def open_mods(model: dict) -> dict[int, set[str]]:
    mod_of = {g["key"]: g.get("mod_id") for g in model["graphs"]}
    first: dict[str, int] = {}
    for m in model["milestones"]:
        mod = mod_of.get(m["graph"])
        if mod:
            first[mod] = min(first.get(mod, m["stage"]), m["stage"])
    stages = sorted({m["stage"] for m in model["milestones"]} | {s["number"] for s in model.get("stages", [])})
    return {n: {mod for mod, s in first.items() if s <= n} for n in stages}


def tarjan(n_nodes: int, edges: list[list[int]]) -> list[int]:
    """Strongly connected component of each node (iterative Tarjan)."""
    index, low, comp = [-1] * n_nodes, [0] * n_nodes, [-1] * n_nodes
    on_stack = [False] * n_nodes
    stack: list[int] = []
    counter, comps = 0, 0
    for root in range(n_nodes):
        if index[root] != -1:
            continue
        work = [(root, 0)]
        while work:
            v, i = work.pop()
            if i == 0:
                index[v] = low[v] = counter
                counter += 1
                stack.append(v)
                on_stack[v] = True
            recurse = False
            for j in range(i, len(edges[v])):
                w = edges[v][j]
                if index[w] == -1:
                    work.append((v, j + 1))
                    work.append((w, 0))
                    recurse = True
                    break
                if on_stack[w]:
                    low[v] = min(low[v], index[w])
            if recurse:
                continue
            if low[v] == index[v]:
                while True:
                    w = stack.pop()
                    on_stack[w] = False
                    comp[w] = comps
                    if w == v:
                        break
                comps += 1
            if work:
                u = work[-1][0]
                low[u] = min(low[u], low[v])
    return comp


def loops(book: Book, alternatives: set[str]) -> list[dict]:
    """`alt_loop`: per strongly connected component of the recipe graph that holds an alternative, the linear
    program of spec 029. Run counts in [0, 1]; free sources may be consumed; every other item's net production must
    stay at or above 0; the total net production is maximised. Above 1e-6, the recipes that run form a loop."""
    n_items = len(book.ids)
    slot_sets: dict[tuple[int, ...], int] = {}
    edges: list[list[int]] = [[] for _ in range(n_items)]

    def node() -> int:
        edges.append([])
        return len(edges) - 1

    recipe_node = {}
    for r in book.recipes:
        rn = node()
        recipe_node[r.id] = rn
        for options, _ in r.inputs:
            if options not in slot_sets:
                slot_sets[options] = node()
                for x in options:
                    edges[x].append(slot_sets[options])
            edges[slot_sets[options]].append(rn)
        for x, _ in r.outputs:
            edges[rn].append(x)
    comp = tarjan(len(edges), edges)
    sizes = collections.Counter(comp)
    out = []
    seen: set[int] = set()
    for rid in sorted(alternatives):
        rn = recipe_node.get(rid)
        if rn is None or sizes[comp[rn]] < 2 or comp[rn] in seen:
            continue
        seen.add(comp[rn])
        c = comp[rn]
        members = [r for r in book.recipes if comp[recipe_node[r.id]] == c]
        inside = {x for x in range(n_items) if comp[x] == c}
        value, looped = _positive_loop(book, members, inside)
        # A loop the pack already has without its alternatives is not theirs to fix.
        before, _ = _positive_loop(book, [r for r in members if r.id not in alternatives], inside)
        if value > before + LOOP_EPSILON:
            out.append(finding("error", "alt_loop", "these recipes make items from nothing but free sources: "
                               + ", ".join(looped), rid, recipes=looped))
    return out


def _positive_loop(book: Book, recipes: list[Recipe], inside: set[int]) -> tuple[float, list[str]]:
    from scipy.optimize import linprog  # docs dev shell and requirements.txt; only needed when a cycle holds an alternative
    from scipy.sparse import lil_matrix

    # One column per recipe (its runs), then one per item of the cycle a tag slot may take, tied to the recipe's runs.
    net: list[dict[int, float]] = []
    choices: list[tuple[int, float, list[int]]] = []
    for j, r in enumerate(recipes):
        row: dict[int, float] = collections.defaultdict(float)
        for x, amount in r.outputs:
            if x not in book.free:
                row[x] += amount * book.unit(x)
        for options, amount in r.inputs:
            if any(o in book.free for o in options):
                continue
            usable = [o for o in options if o in inside] or [options[0]]
            if len(usable) == 1:
                row[usable[0]] -= amount * book.unit(usable[0])
            else:
                choices.append((j, amount, usable))
        net.append(row)
    ties: list[tuple[int, float, range]] = []
    for j, amount, usable in choices:
        ties.append((j, amount, range(len(net), len(net) + len(usable))))
        net += [{o: -book.unit(o)} for o in usable]
    items = sorted({x for row in net for x in row})
    if not recipes or not items:
        return 0.0, []
    where = {x: i for i, x in enumerate(items)}
    a = lil_matrix((len(items), len(net)))
    cost = [0.0] * len(net)
    for j, row in enumerate(net):
        for x, v in row.items():
            a[where[x], j] = -v
            cost[j] -= v
    tie = lil_matrix((len(ties), len(net)))
    for i, (j, amount, columns) in enumerate(ties):
        tie[i, j] = -amount
        for k in columns:
            tie[i, k] = 1.0
    result = linprog(cost, A_ub=a.tocsr(), b_ub=[0.0] * len(items), A_eq=tie.tocsr() if ties else None,
                     b_eq=[0.0] * len(ties) if ties else None,
                     bounds=[(0, 1)] * len(recipes) + [(0, None)] * (len(net) - len(recipes)), method="highs")
    if result.status != 0:
        raise RuntimeError(f"alt_loop: the solver did not finish ({result.message})")
    if -result.fun <= LOOP_EPSILON:
        return 0.0, []
    return -result.fun, sorted(r.id for r, x in zip(recipes, result.x) if x > EPSILON)


def analyse(graph: dict, model: dict | None = None, mod_tags: dict | None = None, catalogue: dict | None = None) -> dict:
    catalogue = rg.load_catalogue() if catalogue is None else catalogue
    ctx = Context(graph, model, mod_tags, catalogue)
    book = Book(graph)
    findings: list[dict] = []
    skipped: list[str] = []
    alt_ids = frozenset(ctx.alternatives)
    base_costs = Costs(book, exclude=alt_ids)
    cheap_costs = Costs(book, exclude=alt_ids, multipliers=True) if alt_ids else base_costs
    best_costs = Costs(book) if alt_ids else base_costs

    opens: dict[str, int] = {}
    fe_stage = None
    first: dict[str, str] = {}
    if model is not None:
        opens, fe_stage = opening_stages(graph, model, sorted(ctx.routes))
        first = first_milestones(graph, model, opens, sorted(ctx.alternatives))
    else:
        skipped.append("stages: no model (opening stages, breadth, base_forces_mod, alt_earlier_than_base, FE-only machines)")

    findings += machine_findings(ctx, book, fe_stage, model is not None, opens)
    if model is not None:
        findings += controller_findings(ctx, graph, model)
        findings += decided_input_findings(ctx, book)
    rows = []
    for rid, route in sorted(ctx.routes.items()):
        process = route.get("process")
        machine = ctx.machines.get(route.get("machine") or "")
        if process and machine and process not in machine.get("processes", []):
            findings.append(finding("warning", "machine_process_mismatch",
                                    f"process {process} is not a station of {route['machine']} ({', '.join(machine['processes'])})", rid))
        if route.get("kind") == "alternative":
            row, found = alternative_findings(ctx, book, rid, route, base_costs, cheap_costs, opens, first)
            rows.append(row)
            findings += found
        else:
            findings += base_findings(ctx, rid, route, opens, fe_stage, model)
    findings += crowding(ctx)
    findings += chain_gains(ctx, book, base_costs, best_costs, model)
    if alt_ids:
        findings += loops(book, set(alt_ids))
    stages = breadth(ctx, book, base_costs, opens, model) if model is not None and alt_ids else []
    for s in stages:
        findings += s.pop("findings")
    order = {"error": 0, "warning": 1, "info": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["code"], f["subject"], f["message"]))
    counts = collections.Counter(f["severity"] for f in findings)
    return {"format": FORMAT, "alternatives": rows, "stages": stages, "fe_neutral_stage": fe_stage,
            "opening_stages": dict(sorted(opens.items())), "skipped": skipped,
            "summary": {"routes": len(ctx.routes), "alternatives": len(rows), "error": counts["error"],
                        "warning": counts["warning"], "info": counts["info"],
                        "by_code": dict(sorted(collections.Counter(f["code"] for f in findings).items()))},
            "findings": findings}


def machine_findings(ctx: Context, book: Book, fe_stage: int | None, with_model: bool,
                     opens: dict[str, int] | None = None) -> list[dict]:
    """M1: every catalogue machine's controller is in the dump (with a model: the full pack), every machine of a recipe is in the catalogue, and a
    machine runs on a neutral drive: the firebox, FE once FE is neutral, or no drive at all (a passive structure). The
    stage of a machine is the earliest stage its recipes open, else its catalogue stage."""
    out = [finding("error", "machine_unmapped", f"{m} runs recipes but is not in the machine catalogue", m)
           for m in ctx.graph.get("unmapped_machines", [])]
    opens = opens or {}
    first_open: dict[str, int] = {}
    for rid, route in ctx.routes.items():
        if route.get("machine") and rid in opens:
            first_open[route["machine"]] = min(first_open.get(route["machine"], opens[rid]), opens[rid])
    for m, spec in sorted(ctx.machines.items()):
        controller = spec["controller"]
        used = m in {r.get("machine") for r in ctx.routes.values()}
        if (used or with_model) and book.item(controller) is None:
            out.append(finding("error", "machine_unmapped", f"controller {controller} of {m} is not in the dump", m))
        drives = set(spec.get("drives", []))
        if not drives or "firebox" in drives:
            continue
        if "fe" not in drives:
            out.append(finding("error", "machine_forces_mod", f"{m} takes only {', '.join(sorted(drives))}: no neutral drive", m))
            continue
        if not with_model:
            continue
        stage = first_open.get(m, spec.get("stage"))
        if stage is None:
            out.append(finding("info", "machine_stage_unset", f"{m} needs FE or another mod's drive, has no recipe in "
                                                              "the dump and no stage yet: not checked", m))
            continue
        if not fe_neutral_at(stage, fe_stage):
            out.append(finding("error", "machine_forces_mod",
                               f"{m} needs FE or another mod's drive at stage {stage}, and FE is neutral only after "
                               f"stage {fe_stage}", m, stage=stage))
    return out


def controller_findings(ctx: Context, graph: dict, model: dict) -> list[dict]:
    """M1: the controller of a machine is makeable without alternatives by the end of its catalogue stage."""
    pack = rg.Pack(graph, model, mod_locks=True, base_only=True)
    out = []
    reached: dict[int, list] = {}
    for m, spec in sorted(ctx.machines.items()):
        stage, x = spec.get("stage"), pack.index.get((rg.ITEM, spec["controller"]))
        if stage is None or x is None:
            continue
        if stage not in reached:
            reached[stage] = pack.reach(frozenset(k["key"] for k in model["milestones"] if k["stage"] <= stage)
                                        | rg.stage_tokens(stage))
        if not reached[stage][x]:
            out.append(finding("error", "machine_forces_mod",
                               f"controller {spec['controller']} of {m} cannot be made by the end of stage {stage}, "
                               "its catalogue stage, without alternatives", m, stage=stage))
    return out


def decided_input_findings(ctx: Context, book: Book) -> list[dict]:
    """Every id of the catalogue's `decided_inputs` is an item or a filled tag of the full pack."""
    out = []
    for d in ctx.catalogue.get("decided_inputs", []):
        for key in [d["item"], *d["inputs"]]:
            if not (key.startswith("#") and ctx.tags.get(key[1:])) and book.item(key) is None:
                out.append(finding("error", "decided_input_unknown", f"decided input {key} is not in the dump", d["item"]))
    return out


def fe_neutral_at(stage: int | None, fe_stage: int | None) -> bool:
    """FE is neutral at a stage only when two mods' generators run with every earlier stage done: a player who
    starts that stage already has it. `fe_stage` is the first stage that reaches them by its end."""
    return stage is not None and fe_stage is not None and stage > fe_stage


def base_findings(ctx: Context, rid: str, route: dict, opens: dict[str, int], fe_stage: int | None,
                  model: dict | None) -> list[dict]:
    out = []
    drive = route.get("drive")
    stage = opens.get(rid)
    fe_neutral = drive == "drive:fe" and fe_neutral_at(stage, fe_stage)
    if drive and drive not in NEUTRAL_DRIVES and not fe_neutral:
        out.append(finding("error", "base_needs_drive", f"base recipe needs {drive}: only alternatives may ask for a drive", rid))
    if model is None:
        return out
    item = main_result(route)
    stage = component_stages(model).get(item, stage)
    if stage is None:
        return out
    open_now = open_mods(model).get(stage, set())
    for entry in route["inputs"]:
        key = input_key(entry)
        mods = ctx.mods(key)
        if mods and not set(mods) & open_now and (item, key) not in ctx.decided:
            out.append(finding("warning", "base_forces_mod",
                               f"base input {key} comes from {', '.join(mods)}, not open at stage {stage} and not a decided input",
                               rid, item=key, stage=stage))
    return out


def extra_currencies(ctx: Context, route: dict, base: dict) -> list[str]:
    return sorted(ctx.currencies(route) - ctx.currencies(base))


def alternative_findings(ctx: Context, book: Book, rid: str, route: dict, base_costs: Costs, cheap_costs: Costs,
                         opens: dict[str, int], first: dict[str, str]) -> tuple[dict, list[dict]]:
    out: list[dict] = []
    item = main_result(route)
    row = {"recipe": rid, "base": route.get("base"), "machine": route.get("machine"), "item": item,
           "opens": opens.get(rid), "first_milestone": first.get(rid), "mods": route.get("mods", [])}
    if route.get("machine") is None:
        out.append(finding("error", "alt_handcraft",
                           f"an alternative must run in an Arffornia machine, not as {route.get('type', 'a hand recipe')}", rid))
        return row, out
    base_id = route.get("base")
    base = ctx.routes.get(base_id or "")
    if base is None or base.get("kind") == "alternative" or base.get("machine") != route["machine"] \
            or main_result(base) != item:
        out.append(finding("error", "alt_only_route",
                           f"names {base_id or 'no base'}, which is not a base recipe of {item} in {route['machine']}", rid,
                           item=item))
        return row, out
    if route.get("why") not in WHYS:
        out.append(finding("warning", "alt_why_missing", f"route.why must be one of {', '.join(WHYS)}", rid))
    for entry in route["inputs"]:
        key = input_key(entry)
        mods = ctx.mods(key)
        if not ctx.neutral(entry) and not entry.get("role"):
            out.append(finding("warning", "alt_why_missing", f"input {key} from {', '.join(mods) or 'another mod'} has no role",
                               rid, item=key))
        elif mods and entry.get("role") and ctx.mod_categories:
            allowed = set(ROLES.get(entry["role"], ()))
            cats = {c for m in mods for c in ctx.mod_categories.get(m, [])}
            if not cats & allowed:
                out.append(finding("warning", "ingredient_role_mismatch",
                                   f"role {entry['role']} of {key} wants {', '.join(sorted(allowed))}; "
                                   f"{', '.join(mods)} is {', '.join(sorted(cats)) or 'untagged'}", rid, item=key))
    x = book.item(item)
    r_base = base_costs.recipe(base_id, x) if x is not None else math.inf
    r_alt = base_costs.recipe(rid, x) if x is not None else math.inf
    gain = r_base / r_alt if r_alt > 0 and not math.isinf(r_alt) else math.inf
    cheap_alt = cheap_costs.recipe(rid, x) if x is not None else math.inf
    cheap = cheap_costs.recipe(base_id, x) / cheap_alt if cheap_alt > 0 and not math.isinf(cheap_alt) else math.inf
    extra = extra_currencies(ctx, route, base)
    skip_step = route.get("why") == "skip_step"
    low, high = SKIP_STEP_BAND if skip_step else TIERS[2 if len(extra) >= 2 else 1]
    floor = SKIP_STEP_FLOOR if skip_step else GAIN_FLOOR
    row.update({"raw_cost_base": rounded(r_base), "raw_cost": rounded(r_alt), "gain": rounded(gain),
                "cheap_filler_gain": rounded(cheap), "authored_gain": route.get("gain"), "extra_currencies": extra,
                "band": [low, high], "why": route.get("why"),
                "saving": None if math.isinf(gain) or gain <= 0 else round(1 - 1 / gain, 2)})
    if gain > GAIN_CAP + EPSILON:
        out.append(finding("error", "alt_gain_band", f"gain {fmt(gain)} is above the {GAIN_CAP} cap", rid, gain=rounded(gain)))
    elif gain < floor - EPSILON:
        out.append(finding("warning", "alt_gain_band", f"gain {fmt(gain)} is below {floor}: not worth a setup", rid,
                           gain=rounded(gain)))
    elif not low - EPSILON <= gain <= high + EPSILON:
        out.append(finding("warning", "alt_gain_tier",
                           f"gain {fmt(gain)} is outside {low} to {high} for {len(extra)} extra currencies"
                           f"{' (skip_step)' if skip_step else ''}", rid, gain=rounded(gain)))
    authored = route.get("gain")
    if not isinstance(authored, (int, float)):
        out.append(finding("warning", "alt_gain_mismatch", f"route.gain is missing; computed {fmt(gain)}", rid))
    elif math.isinf(gain) or abs(authored - gain) > GAIN_TOLERANCE + EPSILON:
        out.append(finding("warning", "alt_gain_mismatch", f"route.gain {authored} is not within {GAIN_TOLERANCE} of {fmt(gain)}",
                           rid, gain=rounded(gain)))
    if cheap > GAIN_CAP + EPSILON:
        out.append(finding("warning", "alt_cheap_filler",
                           f"gain {fmt(cheap)} with the pack's cheapest fillers, duplicators included, is above {GAIN_CAP}", rid,
                           gain=rounded(cheap)))
    out_alt, out_base = output_count(route, item), output_count(base, item)
    for field in ("time", "energy"):
        if route[field] / out_alt < base[field] / out_base - EPSILON:
            out.append(finding("error", "alt_speed",
                               f"{field} per item {fmt(route[field] / out_alt)} is below the base's {fmt(base[field] / out_base)}", rid))
    if any(r.get("chance", 1) < 1 for r in route["results"]) or (book.by_id.get(rid) and book.by_id[rid].chance):
        out.append(finding("error", "alt_random_output", "an alternative has no chance outputs", rid))
    if not extra and ctx.currencies(route) | {route["machine"]} | ctx.families(route) \
            <= ctx.currencies(base) | {base["machine"]} | ctx.families(base):
        out.append(finding("warning", "alt_same_currency",
                           "spends nothing the base does not: same mods, drive, machine and resource families", rid))
    if opens and rid not in opens:
        out.append(finding("warning", "alt_never_runs", "no stage of the tree makes all its inputs", rid))
    if rid in opens and base_id in opens and opens[rid] < opens[base_id]:
        out.append(finding("warning", "alt_earlier_than_base",
                           f"opens at stage {opens[rid]}, before its base (stage {opens[base_id]})", rid))
    return row, out


def crowding(ctx: Context) -> list[dict]:
    by_item: dict[str, list[tuple[str, dict]]] = collections.defaultdict(list)
    for rid, route in ctx.alternatives.items():
        if route.get("machine"):
            by_item[main_result(route) or ""].append((rid, route))
    out = []
    for item, rows in sorted(by_item.items()):
        per_mod = collections.Counter(m for _, r in rows for m in r.get("mods", []))
        crowded = [m for m, n in per_mod.items() if n > MAX_PER_MOD]
        if len(rows) > MAX_ALTERNATIVES or crowded:
            out.append(finding("info", "alt_crowded", f"{len(rows)} alternatives"
                               + (f", several from {', '.join(sorted(crowded))}" if crowded else ""), item))
    return out


def components(ctx: Context, model: dict | None) -> list[str]:
    made = {main_result(r) for r in ctx.routes.values()} - {None}
    if model is None:
        return sorted(made)
    asked = {i for counter in asked_per_stage(model).values() for i in counter if i.startswith("arffornia:")}
    return sorted(asked | made)


def chain_gains(ctx: Context, book: Book, base: Costs, best: Costs, model: dict | None) -> list[dict]:
    out = []
    for item in components(ctx, model):
        r_base, r_best = base.of(item), best.of(item)
        if r_best <= 0 or r_base <= 0:
            continue
        gain = r_base / r_best
        if gain > CHAIN_ERROR + EPSILON:
            out.append(finding("error", "alt_chain_gain", f"chain gain {fmt(gain)} is above {CHAIN_ERROR}", item, gain=rounded(gain)))
        elif gain > CHAIN_WARNING + EPSILON:
            out.append(finding("warning", "alt_chain_gain", f"chain gain {fmt(gain)} is above {CHAIN_WARNING}", item,
                               gain=rounded(gain)))
    return out


def breadth(ctx: Context, book: Book, base: Costs, opens: dict[str, int], model: dict) -> list[dict]:
    """Per stage: the counts asked, `L_base` (no alternative) and `L_best` (every alternative open by then), over the
    Arffornia components and over every item asked, and the two breadth savings."""
    cache: dict[frozenset[str], Costs] = {}
    rows = []
    for n, asked in sorted(asked_per_stage(model).items()):
        closed = frozenset(rid for rid in ctx.alternatives if opens.get(rid, math.inf) > n)
        if closed not in cache:
            cache[closed] = Costs(book, exclude=closed)
        best = cache[closed]
        comp = {i: c for i, c in asked.items() if i.startswith("arffornia:")}
        l_base = sum(c * base.of(i) for i, c in comp.items())
        l_best = sum(c * best.of(i) for i, c in comp.items())
        w_base = sum(c * base.of(i) for i, c in asked.items())
        w_best = sum(c * best.of(i) for i, c in asked.items())
        saving = 1 - l_best / l_base if l_base else None
        share = 1 - w_best / w_base if w_base else None
        found = []
        if saving is not None:
            low = 0.0 if n == 1 else BREADTH_BAND[0]
            if not low - EPSILON <= saving <= BREADTH_BAND[1] + EPSILON:
                found.append(finding("warning", "breadth_reward_band",
                                     f"component breadth saving {saving:.0%} is outside {low:.0%} to {BREADTH_BAND[1]:.0%}",
                                     f"stage {n}", stage=n))
            if share is not None and share < STAGE_SHARE_MIN - EPSILON:
                found.append(finding("warning", "breadth_stage_share",
                                     f"whole-stage breadth saving {share:.1%} is below {STAGE_SHARE_MIN:.0%}", f"stage {n}", stage=n))
        rows.append({"stage": n, "components": dict(sorted(comp.items())), "l_base": rounded(l_base),
                     "l_best": rounded(l_best), "component_saving": rounded(saving), "stage_l_base": rounded(w_base),
                     "stage_l_best": rounded(w_best), "stage_saving": rounded(share),
                     "alternatives_open": sorted(set(ctx.alternatives) - closed), "findings": found})
    return rows


def rounded(value: float | None) -> float | None:
    if value is None:
        return None
    return None if math.isinf(value) else round(value, 4)


def fmt(value: float) -> str:
    return "infinite" if math.isinf(value) else f"{value:.2f}"


def markdown(report: dict) -> str:
    s = report["summary"]
    lines = [f"Routes: {s['routes']}, alternatives: {s['alternatives']}. Findings: {s['error']} error, "
             f"{s['warning']} warning, {s['info']} info.", ""]
    lines += [f"Skipped: {x}" for x in report["skipped"]]
    if report["alternatives"]:
        lines += ["", "| Alternative | Base | R base | R alt | Gain | Saving | Cheap filler | Extra currencies | Opens |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for a in report["alternatives"]:
            saving = f"{a['saving']:.0%}" if a.get("saving") is not None else ""
            lines.append(f"| `{a['recipe']}` | `{a['base']}` | {a.get('raw_cost_base', '')} | {a.get('raw_cost', '')} | "
                         f"{a.get('gain', '')} | {saving} | {a.get('cheap_filler_gain', '')} | "
                         f"{', '.join(a.get('extra_currencies', []))} | {a.get('opens') or ''} |")
    if report["stages"]:
        lines += ["", "| Stage | L_base | L_best | Component saving | Stage saving | Components asked |", "|---|---|---|---|---|---|"]
        for st in report["stages"]:
            pct = (lambda v: f"{v:.0%}" if v is not None else "")
            lines.append(f"| {st['stage']} | {st['l_base']} | {st['l_best']} | {pct(st['component_saving'])} | "
                         f"{pct(st['stage_saving'])} | {', '.join(f'{k} x{v}' for k, v in st['components'].items())} |")
    if report["findings"]:
        lines += ["", "| Severity | Code | Subject | Message |", "|---|---|---|---|"]
        lines += [f"| {f['severity']} | `{f['code']}` | `{f['subject']}` | {f['message']} |" for f in report["findings"]]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("graph", type=pathlib.Path, help="output of recipe_graph.py compact")
    parser.add_argument("--model", type=pathlib.Path, help="progression snapshot, for stages and breadth")
    parser.add_argument("--tags", type=pathlib.Path, help="mod tags file with categories (ingredient roles)")
    parser.add_argument("--catalogue", type=pathlib.Path, default=rg.CATALOGUE)
    parser.add_argument("-o", "--output", type=pathlib.Path)
    parser.add_argument("--markdown", type=pathlib.Path)
    args = parser.parse_args(argv)
    graph = rg.load_graph(args.graph)
    model = json.loads(args.model.read_text(encoding="utf-8")) if args.model else None
    tags = json.loads(args.tags.read_text(encoding="utf-8")) if args.tags else None
    report = analyse(graph, model, tags, rg.load_catalogue(args.catalogue))
    if args.output:
        args.output.write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    text = markdown(report)
    if args.markdown:
        args.markdown.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if report["summary"]["error"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
