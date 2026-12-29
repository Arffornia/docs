#!/usr/bin/env python3
"""Compares the mods of the small pack with each other, on its recipe dump and its pinned tree.

  python3 scripts/balance.py <graph.json> <model.json> [--markdown <file>] [--update-baseline]

The rules, their thresholds, the figures no recipe gives and the exceptions stand in
docs/specs/017-progression-model/balance.json. Failures known the day a rule was written stand in
balance-baseline.json, which may only shrink: a new failure, a worse one and an entry that no longer fails all stop
the check. --update-baseline drops and lowers entries, it never adds one."""
from __future__ import annotations

import argparse
import collections
import fnmatch
import heapq
import json
import math
import pathlib
import re
import statistics
import sys
from dataclasses import dataclass
from typing import Dict, Tuple

import recipe_graph as rg

SPEC = pathlib.Path(__file__).resolve().parents[1] / "docs/specs/017-progression-model"
INF = math.inf
VANILLA = "minecraft"
TOLERANCE = 1.02


@dataclass(frozen=True)
class Finding:
    rule: int
    subject: str
    measure: float
    text: str

    @property
    def key(self) -> str:
        return f"{self.rule} {self.subject}"


@dataclass(frozen=True)
class Slot:
    options: tuple[int, ...]
    count: float


@dataclass(frozen=True)
class Recipe:
    id: str
    type: str
    slots: tuple[Slot, ...]
    outputs: dict[int, float]
    machine: tuple[int, ...]
    owner: str | None
    seconds: float
    by_hand: bool
    # A chemical slot counts one tick of a recipe that runs this many.
    chemical_ticks: int = 1


# A recipe and the option taken in each slot.
Route = Tuple[Recipe, Tuple[int, ...]]


@dataclass(frozen=True)
class Loop:
    """Recipes that together give back more of `item` than they take, once all but endless goods are paid back."""
    recipes: tuple[str, ...]
    leak: str
    ratio: float
    text: str


class Tree:
    """The recipes with their counts, and what each goal opens. What is in reach comes from `recipe_graph.Pack`."""

    def __init__(self, graph: dict, model: dict, data: dict) -> None:
        self.data = data
        self.pack = rg.Pack(graph, model, unwrapped_equivalents=False, mod_locks=True, base_only=True)
        self.goals: dict[str, dict] = {m["key"]: m for m in model["milestones"]}
        self.stages: dict[int, dict] = {s["number"]: s for s in model["stages"]}
        self.last = max(self.stages)
        self.tags = graph.get("tags", {})
        self.recipes = self._recipes(graph)
        self._loops: list[Loop] | None = None
        self._solved: dict[frozenset[str], tuple[list[float], dict[int, Route]]] = {}

    def _recipes(self, graph: dict) -> list[Recipe]:
        effort = self.data["effort"]
        canon, members, _ = rg.merge_fluids(graph["entries"])
        alts = [tuple(dict.fromkeys(y for x in options for y in members.get(x, (canon[x],)))) for options in graph["alts"]]
        rows = {row[3]: row for row in [*graph.get("equivalent_originals", []), *graph["recipes"]]}
        unused = set(self.pack.unused_equivalents)
        rows.update({row[3]: row for row in graph.get("equivalent_originals", []) if row[3] in unused})
        durations = graph.get("durations", {})
        found = []
        for recipe_id, owner in zip(self.pack.recipe_ids, self.pack.owner):
            row = rows.get(recipe_id)
            if row is None:
                continue
            type_, machine, _ = graph["types"][row[0]]
            slots = [Slot(alts[s[0]], s[1]) for s in row[1] if alts[s[0]]]
            if type_ in effort["first_input_only"]:
                slots = slots[:1]
            if type_ == "create:sequenced_assembly":
                slots = [s for s in slots if not {self.pack.ids[o] for o in s.options} & set(effort["assembly_stations"])]
            made: dict[int, float] = collections.Counter()
            for o in row[2]:
                for i in alts[o[0]][:1]:
                    made[i] += o[1] * (o[3] if len(o) > 3 else 1)
            if recipe_id in effort["random_results"]:
                first = next(iter(made))
                made = {first: made[first] * effort["random_results"][recipe_id]["chance"]}
            ticks = durations.get(recipe_id)
            by_hand = type_ in effort["by_hand"]
            seconds = ticks / 20 if ticks else effort["machine_seconds"].get(recipe_id, effort["machine_seconds"].get(
                type_, effort["default_machine_seconds"]))
            found.append(Recipe(recipe_id, type_, tuple(slots), dict(made), tuple(machine), owner,
                                0 if by_hand else seconds, by_hand, graph.get("chemical_ticks", {}).get(recipe_id, 1)))
        return found

    def name(self, item: int) -> str:
        return self.pack.ids[item]

    def item(self, id_: str) -> int:
        if (rg.ITEM, id_) not in self.pack.index:
            raise SystemExit(f"balance: {id_} is not in the pack")
        return self.pack.index[(rg.ITEM, id_)]

    def matching(self, pattern: str) -> list[int]:
        found = [i for (kind, id_), i in self.pack.index.items() if kind == rg.ITEM and fnmatch.fnmatchcase(id_, pattern)]
        if not found:
            raise SystemExit(f"balance: no item of the pack matches {pattern}")
        return found

    def up_to(self, stage: int) -> frozenset[str]:
        return frozenset(k for k, g in self.goals.items() if g["stage"] <= stage) | rg.stage_tokens(stage)

    def before(self, key: str) -> frozenset[str]:
        """The goals certainly done when a team works on `key`: its ancestors, and what the earlier stages asked."""
        stage = self.goals[key]["stage"]
        return self.pack.ancestors[key] | self.up_to(stage - 1) | rg.stage_tokens(stage)

    def stage_of(self, item: int) -> int | None:
        return next((n for n in sorted(self.stages) if self.pack.reach(self.up_to(n))[item]), None)

    def goal_of(self, item: int) -> str | None:
        return min(self.pack.gated.get(item, ()), key=lambda k: self.goals[k]["stage"], default=None)

    def deliveries(self, key: str) -> dict[int, float]:
        asked: dict[int, float] = collections.Counter()
        for i in self.goals[key]["validation"]["items"]:
            asked[self.item(i["item"])] += i["count"]
        return asked

    def open_recipes(self, done: frozenset[str]) -> list[Recipe]:
        avail = self.pack.reach(done)
        return [r for r in self.recipes if (r.owner is None or r.owner in done)
                and (not r.machine or any(avail[m] for m in r.machine))
                and all(any(avail[o] for o in s.options) for s in r.slots)]


# --- Rule 1 ----------------------------------------------------------------------------------------------------------

def yields(tree: Tree, stage: int, product: int, mod: str) -> dict[int, tuple[float, bool]]:
    """How many `product` one unit of each item gives through the machines of `mod` and vanilla ones at best, and
    whether the mod did any of the work. A recipe with a second item is left out: its yield is not the ore's alone."""
    is_item = {i for (kind, _), i in tree.pack.index.items() if kind == rg.ITEM}
    recipes = []
    for r in tree.open_recipes(tree.up_to(stage)):
        owner = r.type.partition(":")[0]
        solid = [s for s in r.slots if any(o in is_item for o in s.options)]
        main = solid or r.slots[:0]
        if not solid:
            main = [s for s in r.slots if any(tree.pack.ids[o].partition(":")[0] == mod for o in s.options)]
        if owner in (mod, VANILLA) and r.type != "minecraft:crafting" and len(main) == 1 and main[0].count:
            recipes.append((r, main[0], owner == mod))
    best: dict[int, tuple[float, bool]] = {product: (1.0, False)}
    for _ in range(20):
        changed = False
        for r, slot, by_mod in recipes:
            parts = [(best[o][0] * n, best[o][1]) for o, n in r.outputs.items() if o in best]
            if not parts:
                continue
            value = (sum(p[0] for p in parts) / slot.count, by_mod or any(p[1] for p in parts))
            for option in slot.options:
                old = best.get(option, (0.0, False))
                if option != product and (value[0] > old[0] * 1.0001 or (value[1] and not old[1] and value[0] > old[0] * 0.9999)):
                    best[option] = value
                    changed = True
        if not changed:
            return best
    raise SystemExit(f"balance: a loop of {mod} makes {tree.name(product)} out of nothing at stage {stage}")


def ore_yields(tree: Tree, stage: int) -> dict[tuple[str, str, str], dict[str, float]]:
    """(tag, source, product) -> the yield each mod reaches at that stage. A mod with no machine for it is left out."""
    found: dict[tuple[str, str, str], dict[str, float]] = collections.defaultdict(dict)
    for product, tags in tree.data["ores"].items():
        for mod in tree.data["mods"]:
            value = yields(tree, stage, tree.item(product), mod)
            for tag in tags:
                for source in tree.tags[tag]:
                    amount, worked = value.get(tree.item(source), (0.0, False))
                    if worked:
                        found[(tag, source, product)][mod] = amount
    return found


def rule_one(tree: Tree) -> list[Finding]:
    limits, strengths = tree.data["thresholds"], tree.data["strengths"]
    worst: dict[str, Finding] = {}
    for stage in sorted(tree.stages):
        for (tag, source, product), by_mod in ore_yields(tree, stage).items():
            if len(by_mod) < 2:
                continue
            (first, top), (second, next_) = sorted(by_mod.items(), key=lambda kv: -kv[1])[:2]
            allowed = limits["declared_strength"] if "ore yield" in strengths.get(first, {}).get("needs", []) else limits["same_product"]
            ratio = top / next_
            subject = f"{tag}, {first} over {second}"
            if ratio > allowed * 1.001 and (subject not in worst or ratio > worst[subject].measure):
                worst[subject] = Finding(1, subject, ratio, f"one {source} gives {top:.2f} {product} with {first} and {next_:.2f} with "
                                        f"{second} at stage {stage}: {ratio:.2f} times, {allowed:g} allowed")
    return list(worst.values())


# --- Rules 2 and 3 ---------------------------------------------------------------------------------------------------

def options_of(tree: Tree, need: dict) -> list[tuple[int, dict]]:
    return [(item, option) for option in need["options"] for pattern in option["items"] for item in tree.matching(pattern)]


def points_of(tree: Tree, item: int, option: dict, done: frozenset[str]) -> dict[str, float]:
    points = {"value": option["value"], **option.get("points", {})}
    if option.get("costs"):
        points["cheap"] = -minutes(tree, {tree.item(i): n for i, n in option["costs"].items()}, done)
    return points


def rule_two(tree: Tree) -> list[Finding]:
    """An earlier machine at least as good on every point leaves nothing to the one a goal gives."""
    found = []
    for need in tree.data["needs"]:
        options = options_of(tree, need)
        for item, option in options:
            goal = tree.goal_of(item)
            if goal is None:
                continue
            done = tree.before(goal)
            avail = tree.pack.reach(done)
            mine = points_of(tree, item, option, done | {goal})
            for i, o in options:
                if o is option or not avail[i]:
                    continue
                theirs = points_of(tree, i, o, done)
                if all(theirs.get(point, 0 if value >= 0 else -INF) >= value for point, value in mine.items()):
                    found.append(Finding(2, f"{tree.name(item)} vs {tree.name(i)}", o["value"] / option["value"],
                                         f"{tree.name(item)}, earned with {goal}, gives {option['value']:g} {need['unit']}; {tree.name(i)}, open "
                                         f"before, gives {o['value']:g} and is no worse on any other point"))
    return found


def rule_three(tree: Tree) -> list[Finding]:
    found = []
    for need in tree.data["needs"]:
        options = options_of(tree, need)
        for option in need["options"]:
            for pattern in option["items"]:
                free = [(tree.stage_of(i), tree.name(i)) for i in tree.matching(pattern) if tree.goal_of(i) is None]
                free = sorted((s, n) for s, n in free if s is not None)
                if not free:
                    continue
                stage = free[0][0]
                beaten = [(option["value"] / o["value"], tree.name(i), tree.goal_of(i)) for i, o in options
                          if tree.goal_of(i) and tree.goals[tree.goal_of(i)]["stage"] >= stage]
                beaten = [b for b in beaten if b[0] >= tree.data["thresholds"]["free_beats_locked"]]
                if beaten:
                    ratio, rival, goal = max(beaten)
                    found.append(Finding(3, f"{pattern} ({need['id']})", ratio,
                                         f"{pattern} is craftable at stage {stage} without a goal of its own and gives {option['value']:g} "
                                         f"{need['unit']}, {ratio:.1f} times {rival}, the reward of {goal}"))
    return found


# --- Rule 4 ----------------------------------------------------------------------------------------------------------

def solve(tree: Tree, done: frozenset[str]) -> tuple[list[float], dict[int, Route]]:
    """The cheapest way to each item, in seconds of work, with the recipes `done` opened and their machines standing."""
    if done in tree._solved:
        return tree._solved[done]
    effort, index = tree.data["effort"], tree.pack.index
    world = {tree.item(i): 3600 / n for i, n in effort["cave_per_hour"].items() if (rg.ITEM, i) in index}
    world.update({tree.item(i): float(s) for i, s in effort["surface_seconds"].items() if (rg.ITEM, i) in index})
    leaks = {loop.leak for loop in gaining_loops(tree)}
    recipes = [r for r in tree.open_recipes(done) if not unpacks(tree, r)]
    made = {o for r in recipes for o in r.outputs}
    for i in tree.pack.world:
        # An ore is mined for its drop, which `cave_per_hour` prices, and a drowned's copper ingot is no way to get copper.
        if not tree.name(i).endswith("_ore") and i not in made:
            world.setdefault(i, float(effort["world_default_seconds"]))
    # What a mob or a crop gives has no recipe row. A resource crop has none either, and is left out: the ore sets the price.
    avail = tree.pack.reach(done)
    for recipe_id, outputs in zip(tree.pack.recipe_ids, tree.pack.outputs):
        if recipe_id.startswith("source:"):
            for i in outputs:
                if avail[i]:
                    world.setdefault(i, float(effort["world_default_seconds"]))
    kept = kept_items(tree)
    fluids = {i for (kind, _), i in index.items() if kind != rg.ITEM}
    # Cheapest first, and a settled item never moves again: a route can then not go through the item it makes, even where
    # a loop of the pack gives back more than it takes.
    cost = [INF] * len(tree.pack.ids)
    best: dict[int, Route] = {}
    settled = bytearray(len(tree.pack.ids))
    queue: list[tuple[float, int]] = []

    def offer(item: int, price: float, route: Route | None) -> None:
        if not settled[item] and price < cost[item]:
            cost[item] = price
            if route:
                best[item] = route
            heapq.heappush(queue, (price, item))

    for i, seconds in world.items():
        offer(i, 0.001 if i in fluids else seconds, None)
    uses: dict[int, list[Recipe]] = collections.defaultdict(list)
    for r in recipes:
        if r.id not in leaks:
            for o in {o for slot in r.slots for o in slot.options}:
                uses[o].append(r)
        if not r.slots:
            raise SystemExit(f"balance: {r.id} takes nothing")
    # A gaining loop sets no price: its leak only serves once all the rest is settled, for what nothing else makes. One
    # leak at a time, so that what it opens is priced without the others first.
    held = [r for r in recipes if r.id in leaks]
    while queue or held:
        if queue:
            _, item = heapq.heappop(queue)
            if settled[item]:
                continue
            settled[item] = 1
            ready = uses[item]
        else:
            ready = [r for r in held if all(any(settled[o] for o in slot.options) for slot in r.slots)][:1]
            if not ready:
                break
            held.remove(ready[0])
        for r in ready:
            chosen = [min((o for o in slot.options if settled[o]), key=lambda o: cost[o], default=None) for slot in r.slots]
            if None in chosen:
                continue
            spent = effort["craft_seconds"] if r.by_hand else 1 + r.seconds * 0.4
            spent += sum(cost[o] * (0.02 if o in kept else slot.count) for o, slot in zip(chosen, r.slots))
            for output, count in r.outputs.items():
                if count:
                    offer(output, spent / count, (r, tuple(chosen)))
    tree._solved[done] = cost, best
    return cost, best


def kept_items(tree: Tree) -> set[int]:
    return {i for pattern in tree.data["effort"]["kept"] for i in tree.matching(pattern)}


def unpacks(tree: Tree, r: Recipe) -> bool:
    """A block opened back into nine makes no material, and a recipe that eats raw blocks rounds every bill up to nine."""
    names = [tree.name(o) for s in r.slots for o in s.options]
    return any("raw_" in n and n.endswith("_block") or ":block_raw_" in n for n in names) or (
        len(r.slots) == 1 and len(r.outputs) == 1 and next(iter(r.outputs.values())) == 9 and "nugget" not in tree.name(next(iter(r.outputs))))


@dataclass
class Bill:
    raw: dict[int, float]
    busy: dict[str, float]
    crafts: float
    made: dict[int, str]


def bill(tree: Tree, wanted: dict[int, float], done: frozenset[str]) -> Bill:
    cost, best = solve(tree, done)
    kept = kept_items(tree)
    spent = Bill(collections.Counter(), collections.Counter(), 0, {})
    spare: dict[int, float] = collections.Counter()
    todo = [(i, float(n)) for i, n in wanted.items()]
    while todo:
        item, count = todo.pop()
        used = min(spare[item], count)
        spare[item] -= used
        count -= used
        if count <= 1e-9:
            continue
        if cost[item] == INF:
            raise SystemExit(f"balance: {tree.name(item)} is out of reach")
        if item not in best:
            spent.raw[item] += count
            continue
        r, chosen = best[item]
        runs = math.ceil(count / r.outputs[item] - 1e-6)
        for output, n in r.outputs.items():
            spare[output] += n * runs
        spare[item] -= count
        spent.made[item] = r.id
        if r.by_hand:
            spent.crafts += runs
        else:
            spent.busy[r.type] += runs * r.seconds
        todo += [(option, slot.count * runs) for option, slot in zip(chosen, r.slots) if option not in kept]
    return spent


def minutes(tree: Tree, wanted: dict[int, float], done: frozenset[str]) -> float:
    """Minutes of one beginner for `wanted`, machines standing, searches and flights to a new biome left out."""
    effort = tree.data["effort"]
    spent = bill(tree, wanted, done)
    caves = {tree.name(i): n for i, n in spent.raw.items() if tree.name(i) in effort["cave_per_hour"]}
    cave = max((n / effort["cave_per_hour"][i] * 60 for i, n in caves.items()), default=0)
    fluids = {i for (kind, _), i in tree.pack.index.items() if kind != rg.ITEM}
    surface = sum(n * effort["surface_seconds"].get(tree.name(i), effort["world_default_seconds"]) / 60
                  for i, n in spent.raw.items() if tree.name(i) not in caves and i not in fluids)
    hands = (spent.crafts * effort["craft_seconds"] + len(spent.made) * effort["craft_overhead_seconds"]) / 60
    labour = (cave + surface + hands) * effort["wander"]
    slowest = max((s / 60 / effort["machines_owned"].get(t, 1) for t, s in spent.busy.items()), default=0)
    return labour + max(0.0, slowest - labour / 2) + effort["flight_minutes"]


def efforts(tree: Tree) -> dict[str, float]:
    return {key: minutes(tree, tree.deliveries(key), tree.before(key)) for key in tree.goals}


def rule_four(tree: Tree) -> list[Finding]:
    limits, found = tree.data["thresholds"], []
    spent = efforts(tree)
    for stage in sorted(tree.stages):
        group = {k: spent[k] for k, g in tree.goals.items() if g["stage"] == stage}
        median = statistics.median(group.values())
        for key, value in group.items():
            ratio = value / median
            if not limits["effort_low"] <= ratio <= limits["effort_high"]:
                found.append(Finding(4, f"{key} ({'long' if ratio > 1 else 'short'})", max(ratio, 1 / ratio), f"{key} takes {value:.0f} min, {ratio:.2f} times the median of stage {stage} "
                                     f"({median:.0f} min); {limits['effort_low']:g} to {limits['effort_high']:g} allowed"))
    return found


# --- Rules 5 to 7 ----------------------------------------------------------------------------------------------------

def used_by(tree: Tree, key: str) -> list[int]:
    """The stages whose deliveries or module cannot be made when every goal but `key` is done."""
    avail = tree.pack.reach(tree.up_to(tree.last) - {key})
    stages = {g["stage"] for k, g in tree.goals.items() if k != key and any(not avail[i] for i in tree.deliveries(k))}
    stages |= {n for n, s in tree.stages.items() if any(not avail[tree.item(i["item"])] for i in s["module"])}
    return sorted(stages)


def rule_five(tree: Tree) -> list[Finding]:
    ahead = tree.data["thresholds"]["reward_used_within_stages"]
    return [Finding(5, key, 1, f"no delivery or module of the next {ahead} stages needs what {key} opens")
            for key, goal in tree.goals.items() if not any(n <= goal["stage"] + ahead for n in used_by(tree, key))]


def without_mod(tree: Tree, mod: str) -> tuple[set[str], int]:
    """The goals a pack without the items of `mod` cannot finish, and the last stage it still opens."""
    spaces = tree.data["mods"][mod]["namespaces"]
    gone = {i for i, id_ in enumerate(tree.pack.ids) if id_.partition(":")[0] in spaces}
    pack = tree.pack
    saved = pack.outputs, pack.world, pack._cache, pack._base
    pack.outputs = [[o for o in outputs if o not in gone] for outputs in saved[0]]
    pack.world, pack._cache, pack._base = [i for i in saved[1] if i not in gone], {}, None
    try:
        done: set[str] = set()
        stage = 1
        while True:
            avail = pack.reach(frozenset(done) | rg.stage_tokens(stage))
            new = {k for k, g in tree.goals.items() if k not in done and g["stage"] <= stage and set(g["requires"]) <= done
                   and all(avail[i] for i in tree.deliveries(k))}
            if new:
                done |= new
                continue
            here = [k for k, g in tree.goals.items() if g["stage"] == stage]
            asked = math.ceil(tree.stages[stage]["threshold"] * len(here) - 1e-9)
            if stage == tree.last or len(done & set(here)) < asked or any(not avail[tree.item(i["item"])] for i in tree.stages[stage]["module"]):
                return set(tree.goals) - done, stage
            stage += 1
    finally:
        pack.outputs, pack.world, pack._cache, pack._base = saved


def mandatory_mods(tree: Tree) -> list[str]:
    return [mod for mod in tree.data["mods"] if without_mod(tree, mod)[1] < tree.last]


def rule_six(tree: Tree) -> list[Finding]:
    found = []
    for mod, info in tree.data["mods"].items():
        others = {k for k in without_mod(tree, mod)[0] if k.split("/")[0] not in (*info["namespaces"], mod)}
        if not others:
            found.append(Finding(6, mod, 1, f"no goal of another mod needs {mod}"))
    return found


def rule_seven(tree: Tree) -> list[Finding]:
    limit, mods = tree.data["thresholds"]["mandatory_mods"], mandatory_mods(tree)
    return [Finding(7, "mandatory mods", len(mods), f"{len(mods)} mods are needed to open the last stage, {limit} allowed: {', '.join(mods)}")] \
        if len(mods) > limit else []


# --- Rule 8 ----------------------------------------------------------------------------------------------------------

def gaining_loops(tree: Tree) -> list[Loop]:
    """Every loop of the pack, first with what grows back free to spend and what is mined paid back, then with only rock
    and water free. After each one its leak is taken out, until no mix of the recipes left gains anything."""
    if tree._loops is None:
        data, world = tree.data["loops"], tree.pack.world
        mined = named(tree, [*data["mined"], *tree.data["effort"]["cave_per_hour"]])
        endless = named(tree, data["endless"])
        recipes = sorted(tree.open_recipes(tree.up_to(tree.last)), key=lambda r: r.id)
        touched = collections.Counter(o for r in recipes for o in {*r.outputs, *(o for s in r.slots for o in s.options)})
        tree._loops = []
        for free, paid in (([i for i in world if i not in mined], mined), (sorted(endless), mined | (set(world) - endless))):
            flows = priced(tree, recipes, free, paid)
            while mix := gaining(flows):
                some = {r: flows[r] for r in mix}
                # A gain too small to show in one shared run still shows in the mix, and has to be taken out of it.
                while runs := gaining(some, shared=True) or gaining(some):
                    # What is left may still be two loops: keep the smallest one that gains.
                    for r in list(runs):
                        if r in runs:
                            runs = gaining({k: some[k] for k in runs if k != r}) or runs
                    loop = describe(tree, some, runs, touched)
                    tree._loops.append(loop)
                    recipes = [r for r in recipes if r.id != loop.leak]
                    del some[loop.leak], flows[loop.leak]
    return tree._loops


def named(tree: Tree, names: list[str]) -> set[int]:
    """The items and fluids of a list of ids and `#tags`. An id the pack does not have is left out."""
    ids = [x for n in names for x in (tree.tags.get(n[1:], []) if n.startswith("#") else [n])]
    return {tree.pack.index[(kind, i)] for i in ids for kind in (rg.ITEM, rg.FLUID) if (kind, i) in tree.pack.index}


# What a recipe takes from the loop, slot by slot, and what it puts back in it.
Flow = Tuple[Tuple[Slot, ...], Dict[int, float]]


def priced(tree: Tree, recipes: list[Recipe], sources: list[int], paid: set[int]) -> dict[str, Flow]:
    """The recipes without the goods `sources` give for free. A recipe that takes only free goods is a farm, no loop:
    washing gravel gives iron, and no iron went in."""
    free, kept, grew = set(sources), kept_items(tree), True
    chemicals = {i for (kind, _), i in tree.pack.index.items() if kind != rg.ITEM}
    ledgers = []
    for r in recipes:
        taken: dict[tuple[int, ...], float] = collections.Counter()
        for s in r.slots:
            taken[s.options] += s.count * (r.chemical_ticks if s.options[0] in chemicals else 1)
        given = dict(r.outputs)
        for options in [o for o in taken if len(o) == 1 and o[0] in given]:
            # Given back whole or in part, a catalyst: only what is lost is paid. More than was taken is a gain, kept as is.
            if given[options[0]] <= taken[options]:
                taken[options] -= given.pop(options[0])
        ledgers.append((r.id, [Slot(o, n) for o, n in taken.items() if n > 1e-9], given))

    def costs(slots: list[Slot]) -> tuple[Slot, ...]:
        return tuple(s for s in slots if not any(o in free or o in kept for o in s.options))

    while grew:
        grew = False
        for _, slots, given in ledgers:
            new = {o for o in given if o not in free and o not in paid}
            if new and not costs(slots):
                free |= new
                grew = True
    flows = {}
    for id_, slots, given in ledgers:
        taken, given = costs(slots), {o: n for o, n in given.items() if o not in free}
        if taken and given:
            flows[id_] = (taken, given)
    return flows


def gaining(flows: dict[str, Flow], shared: bool = False) -> dict[str, float]:
    """How often each recipe runs in the mix that gains most, {} when none gains: once each at most, which shows every
    loop at once, or one run `shared` by all, which keeps to the best loop. A linear program: no item may end below
    zero, and what is left over is the gain."""
    from scipy.optimize import linprog  # docs dev shell and requirements.txt
    from scipy.sparse import coo_matrix

    rows: dict[int, int] = {}
    cells, choices, columns, slots = [], [], len(flows), 0
    for column, (taken, given) in enumerate(flows.values()):
        cells += [(rows.setdefault(o, len(rows)), column, -n) for o, n in given.items()]
        for slot in taken:
            if len(slot.options) == 1:
                cells.append((rows.setdefault(slot.options[0], len(rows)), column, slot.count))
                continue
            choices.append((slots, column, -slot.count))
            for o in dict.fromkeys(slot.options):
                cells.append((rows.setdefault(o, len(rows)), columns, 1))
                choices.append((slots, columns, 1))
                columns += 1
            slots += 1
    if not cells:
        return {}

    def matrix(entries: list, height: int):
        y, x, value = zip(*entries)
        return coo_matrix((value, (y, x)), shape=(height, columns)).tocsr()

    net = matrix(cells, len(rows))
    one_run = [(len(rows), column, 1) for column in range(len(flows))]
    solved = linprog(net.sum(axis=0).A1, A_ub=matrix(cells + one_run, len(rows) + 1), b_ub=[0] * len(rows) + [1 if shared else len(flows)],
                     A_eq=matrix(choices, slots) if slots else None, b_eq=[0] * slots if slots else None,
                     bounds=[(0, 1)] * len(flows) + [(0, None)] * (columns - len(flows)), method="highs")
    if solved.status != 0:
        raise SystemExit(f"balance: the loop check did not solve: {solved.message}")
    if -solved.fun < 1e-6:
        return {}
    return {r: float(n) for r, n in zip(flows, solved.x) if n > 1e-9}


def describe(tree: Tree, flows: dict[str, Flow], runs: dict[str, float], touched: dict[int, int]) -> Loop:
    """The item that comes back in greater number, and the leak: the recipe whose product the fewest recipes touch,
    so the one whose loss costs the pack least."""
    made: dict[int, float] = collections.Counter()
    used: dict[int, float] = collections.Counter()
    for r, n in runs.items():
        for o, count in flows[r][1].items():
            made[o] += n * count
    for r, n in runs.items():
        for slot in flows[r][0]:
            used[max(slot.options, key=lambda o: made[o])] += n * slot.count
    leak = min(runs, key=lambda r: (min(touched[o] for o in flows[r][1]), r))
    more = [(made[o] / used[o], tree.name(o)) for o in used if made[o] - used[o] > 1e-9]
    if more:
        ratio, item = max(more)
        text = f"1 {item} comes back as {ratio:.4g}"
    else:
        extra, item = max((made[o] / runs[leak], tree.name(o)) for o in made if o not in used)
        ratio, text = 1 + extra, f"all comes back, with {extra:.4g} {item} on top at each turn,"
    return Loop(tuple(sorted(runs)), leak, ratio, text)


def rule_eight(tree: Tree) -> list[Finding]:
    """One finding for each leak, whichever way round the loop closes, and one for the same leak in every kind of wood."""
    woods = sorted((p.partition(":")[2][:-len("_planks")] for p in tree.tags.get("minecraft:planks", [])), key=len, reverse=True)
    any_wood = re.compile(rf"(?<![a-z])(?:{'|'.join(woods)})(?![a-z])") if woods else None
    found: dict[str, Finding] = {}
    for loop in gaining_loops(tree):
        subject = any_wood.sub("*", loop.leak) if any_wood else loop.leak
        if subject not in found or loop.ratio > found[subject].measure:
            found[subject] = Finding(8, subject, loop.ratio, f"{loop.text} through {', '.join(loop.recipes)}; "
                                     f"without {loop.leak} it no longer does")
    return list(found.values())


RULES = (rule_one, rule_two, rule_three, rule_four, rule_five, rule_six, rule_seven, rule_eight)


def judge(findings: list[Finding], exceptions: list[dict], baseline: dict[str, float]) -> list[str]:
    """What stops the check. An excused finding does not count, but its excuse has to be in use."""
    excused = {f"{e['rule']} {e['subject']}" for e in exceptions}
    open_ = {f.key: f for f in findings if f.key not in excused}
    problems = [f"new: rule {f.rule}: {f.text}" for k, f in open_.items() if k not in baseline]
    problems += [f"worse than the baseline ({baseline[k]:g}): rule {f.rule}: {f.text}" for k, f in open_.items()
                 if k in baseline and f.measure > baseline[k] * TOLERANCE]
    problems += [f"fixed, take it out of the baseline (--update-baseline): {k}" for k in baseline if k not in open_]
    problems += [f"exception no longer needed: {k}" for k in sorted(excused - {f.key for f in findings})]
    problems += [f"exception without a reason: {e['rule']} {e['subject']}" for e in exceptions if not e.get("reason", "").strip()]
    return problems


def shrunk(findings: list[Finding], baseline: dict[str, float]) -> dict[str, float]:
    now = {f.key: f.measure for f in findings}
    return {k: min(old, round(now[k], 2)) for k, old in baseline.items() if k in now}


def report(tree: Tree, findings: list[Finding]) -> str:
    lines = ["# Balance of the small pack", "", "| Rule | Failures |", "|---|---:|"]
    lines += [f"| {n}. {title} | {sum(f.rule == int(n) for f in findings)} |" for n, title in tree.data["rules"].items()]
    lines += ["", *(f"- Rule {f.rule}: {f.text}" for f in findings), "", "| Stage | Goal | Minutes | Of the median |", "|---:|---|---:|---:|"]
    spent = efforts(tree)
    for stage in sorted(tree.stages):
        group = {k: spent[k] for k, g in tree.goals.items() if g["stage"] == stage}
        median = statistics.median(group.values())
        lines += [f"| {stage} | {k} | {v:.0f} | {v / median:.2f} |" for k, v in sorted(group.items(), key=lambda kv: kv[1])]
    lines += ["", f"Mods needed to open the last stage: {', '.join(mandatory_mods(tree))}."]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("graph", type=pathlib.Path)
    parser.add_argument("model", type=pathlib.Path)
    parser.add_argument("--data", type=pathlib.Path, default=SPEC / "balance.json")
    parser.add_argument("--baseline", type=pathlib.Path, default=SPEC / "balance-baseline.json")
    parser.add_argument("--markdown", type=pathlib.Path)
    parser.add_argument("--update-baseline", action="store_true")
    args = parser.parse_args(argv)
    data = json.loads(args.data.read_text(encoding="utf-8"))
    tree = Tree(rg.load_graph(args.graph), json.loads(args.model.read_text(encoding="utf-8")), data)
    findings = [f for rule in RULES for f in rule(tree)]
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    if args.update_baseline:
        excused = {f"{e['rule']} {e['subject']}" for e in data["exceptions"]}
        baseline = shrunk([f for f in findings if f.key not in excused], baseline)
        args.baseline.write_text(json.dumps(baseline, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        args.markdown.write_text(report(tree, findings), encoding="utf-8")
    problems = judge(findings, data["exceptions"], baseline)
    print(f"balance: {len(findings)} failures of the {len(data['rules'])} rules, {len(data['exceptions'])} declared exceptions, "
          f"{len(baseline)} in the baseline")
    print("\n".join(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
