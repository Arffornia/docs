#!/usr/bin/env python3
"""Progression graph generator, deterministic part (spec 017, initiative #28). Stdlib only.

  python3 scripts/progression_gen.py <graph.json> -o proposal.json [--checks checks.json]
      [--report report.md] [--compare model.json] [--stages 11] [--max-unlocks 4] ...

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
NUMBERED = re.compile(r"^(?:t|tier|mk|lvl|level)(\d+)$")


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
    max_per_big_mod: int = 0
    big_mod: int = 80
    weight_tier: float = 3.0
    weight_reach: float = 0.5
    load_base: float = 3000
    load_growth: float = 2.3
    module_share: float = 0.5
    basics_per_milestone: int = 2
    basics: dict[int, list[str]] = field(default_factory=dict)
    exclude: frozenset[str] = frozenset()
    tags: dict[str, tuple[str, ...]] = field(default_factory=dict)

    @property
    def stages(self) -> int:
        return len(self.stage_weights)

    def load(self, stage: int) -> float:
        """Items delivered over a whole stage, milestones and Noyau module together (Brian, 28 Nov 2026)."""
        return self.load_base * self.load_growth ** (stage - 1)


@dataclass
class Keystone:
    item: str
    mod: str
    reasons: list[str]
    bans: list[str]
    recipe: str = ""
    ingredients: list[tuple[str, int]] = field(default_factory=list)
    depth: int = 0
    reach: int = 0
    tier: int = 0
    family: str = ""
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


def routes(pack: rg.Pack) -> tuple[list[int], list[frozenset[int]]]:
    """With every recipe enabled: the depth of each item (recipe steps on its shallowest route, -1 when out of
    reach) and the gated items that route goes through, the item itself included."""
    n, empty = len(pack.ids), frozenset()
    depth, keys = [-1] * n, [empty] * n
    missing = [len(s) for s in pack.slots]
    satisfied = bytearray(pack.n_slots)
    recipe_depth, recipe_keys = [0] * len(pack.slots), [empty] * len(pack.slots)
    heap = [(0, x, -1) for x in pack.world]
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
        ritual_mods = {mod_of(t) for t in self.types if MAGIC_TYPE.search(t.split(":", 1)[-1])}
        self.untagged = sorted(ritual_mods - set(params.tags))
        self.tags = {mod: tuple(sorted(tags)) for mod, tags in params.tags.items()}
        self.tags.update((mod, ("magic",)) for mod in self.untagged)
        self.magic = {mod for mod, tags in self.tags.items() if "magic" in tags}
        self.producers: dict[str, list[list]] = collections.defaultdict(list)
        for row in graph["recipes"]:
            for out in row[2]:
                for o in self.alts[out[0]]:
                    self.producers[o].append(row)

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
        ladders: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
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
            tier, family = tier_and_family(x)
            if tier >= 1:
                ladders[(mod, family)].append(x)
            candidates[x] = Keystone(x, mod, reasons, sorted({row[3] for row in rows}))
        for (mod, _), steps in ladders.items():
            for x in steps:
                candidates[x].reasons.append("tier")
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
        found = {x: k for x, k in candidates.items() if k.reasons}
        by_mod: dict[str, list[Keystone]] = collections.defaultdict(list)
        for k in found.values():
            by_mod[k.mod].append(k)
        kept = {}
        for mod, rows in by_mod.items():
            rows.sort(key=lambda k: (-bool(k.tutorial), -("machine" in k.reasons), -len(builds[k.item]), k.item))
            limit = self.params.max_per_mod
            if self.params.max_per_big_mod and len(rows) > self.params.big_mod:
                limit = self.params.max_per_big_mod
            kept.update((k.item, k) for k in rows[:limit])
            for rank, k in enumerate(rows[limit:], start=limit + 1):
                self.why_not[k.item] = (f"cut by the cap: rank {rank} of {len(rows)} keystones of {mod}, cap {limit} "
                                        f"(machines first, then by blocks built: it builds {len(builds[k.item])})")
            self.capped[mod] = (min(len(rows), limit), len(rows))
        self._choose_recipes(kept, base)
        for x, k in kept.items():
            if not k.ingredients:
                self.why_not[x] = "no recipe to copy for the Crafter"
        return {x: k for x, k in kept.items() if k.ingredients}

    def _choose_recipes(self, keystones: dict[str, Keystone], base: rg.Pack) -> None:
        """The Crafter recipe of a keystone copies the ingredients of its shallowest original recipe."""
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
                                "unlocks": [unlock(k) for k in sorted(keystones.values(), key=lambda k: k.item)]}]}

    def score(self, keystones: dict[str, Keystone]) -> rg.Pack:
        """Drops keystones that gating makes unreachable, then fills depth, needs, reach, tier and score."""
        for _ in range(4):
            pack = rg.Pack(self.graph, self.gated_model(keystones))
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
        for k in sorted(keystones.values(), key=lambda k: (k.depth, k.item)):
            k.direct = k.needs - {n for j in k.needs for n in keystones[j].needs}
            k.layer = 1 + max((keystones[j].layer for j in k.direct), default=-1)
        self.pack, self.depth, self.keys = pack, depth, keys
        return pack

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
        for k in keystones.values():
            if k.tutorial:
                k.stage, k.why_stage = 1, [f"stage 1 tutorial, milestone {k.tutorial}"]
        families: dict[tuple[str, str], list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            families[(k.mod, k.family)].append(k)
        order = sorted(keystones.values(), key=lambda k: (k.depth, k.item))
        changed = True
        while changed:
            changed = False
            for k in order:
                if k.tutorial or not k.direct:
                    continue
                need = max((keystones[j] for j in k.direct), key=lambda j: (j.stage, j.item))
                if need.stage > k.stage:
                    k.stage, changed = need.stage, True
                    k.why_stage.append(f"needs {need.item} (stage {need.stage}): stage {k.stage}")
            for rows in families.values():
                rows.sort(key=lambda k: (k.tier, k.item))
                for lower, higher in zip(rows, rows[1:]):
                    if higher.tier > lower.tier and higher.stage < lower.stage and not higher.tutorial:
                        higher.stage, changed = lower.stage, True
                        higher.why_stage.append(f"lower tier {lower.item} is on stage {lower.stage}: stage {higher.stage}")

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
        groups: dict[tuple[str, int, int], list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            if not k.tutorial:
                groups[(k.mod, k.stage, k.layer)].append(k)
        out = []
        for (mod, _, _), members in sorted(groups.items()):
            members.sort(key=lambda k: (-k.reach, k.item))
            out += [(graph_key(mod), members[i:i + self.params.max_unlocks], None)
                    for i in range(0, len(members), self.params.max_unlocks)]
        return tutorial + sorted(out, key=lambda row: min(k.layer for k in row[1]))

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

        chunk_of = {key: chunk for key, _, chunk in rows}
        self.by_mod: dict[str, list[int]] = collections.defaultdict(list)
        for i, x in enumerate(self.pack.ids):
            self.by_mod[mod_of(x)].append(i)
        seen_in_stage: collections.Counter = collections.Counter()
        out, graphs = [], {}
        for key, graph, chunk in rows:
            pick = picked_by.get(key)
            lead = keystones[pick["unlocks"][0]] if pick else chunk[0]
            stage = chunk[0].stage
            graphs.setdefault(graph, (None if graph == TUTORIAL else lead.mod, lead.item))
            basics = self.params.basics.get(stage, [])
            picked = [basics[(seen_in_stage[stage] + i) % len(basics)]
                      for i in range(min(self.params.basics_per_milestone, len(basics)))]
            seen_in_stage[stage] += 1
            allowed = {self.pack.index[(rg.ITEM, k.item)] for a in ancestors[key] for k in chunk_of[a]}
            if pick and pick.get("deliver"):
                deliver = list(dict.fromkeys(picked + pick["deliver"]))
            else:
                intermediate = self._intermediate(chunk, allowed, lead.mod)
                deliver = list(dict.fromkeys(picked + ([intermediate] if intermediate else [])))
            out.append({
                "key": key,
                "graph": graph,
                "stage": stage,
                "title": pick["title"] if pick else {"en": title(lead.item) + (f" and {len(chunk) - 1} more" if len(chunk) > 1 else "")},
                "description": {lang: (text + " " if text else "") + "Unlocks " + ", ".join(k.item for k in chunk) + "."
                                for lang, text in ((pick or {}).get("teaches") or {"en": ""}).items()},
                "requires": sorted(requires[key]),
                "validation": {"type": "deliver", "items": [{"item": x, "count": 1} for x in deliver]} if deliver else None,
                "unlocks": [unlock(k) for k in chunk],
                "effort": None,
                "power": {"score": round(max(k.score for k in chunk), 2), "depth": max(k.depth for k in chunk),
                          "reach": sum(k.reach for k in chunk), "tier": max(k.tier for k in chunk),
                          "keystones": {k.item: k.reasons for k in chunk}},
                "source": "tool",
            })
        self._counts(out)
        self.graph_names: dict[str, str] = {}
        graph_rows = []
        for graph, (mod, icon) in sorted(graphs.items()):
            name = "Tutorial" if graph == TUTORIAL else mod.replace("_", " ").title()
            tags = list(self.tags.get(mod, ())) if mod else []
            branch = "neutral" if graph == TUTORIAL else "magic" if "magic" in tags else "tech"
            graph_rows.append({"key": graph, "name": {"en": name}, "mod_id": mod, "branch": branch, "tags": tags,
                               "icon_item": icon})
            self.graph_names[graph] = name
        return out, graph_rows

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

        own = [(pack.ids[i] in ingredients, bool(pack.uses[i]), depth[i], pack.ids[i])
               for i in self.by_mod.get(mod, ()) if ok(i)]
        if own:
            return max(own)[3]
        other = [(depth[pack.index[(rg.ITEM, x)]], x) for x in ingredients
                 if (rg.ITEM, x) in pack.index and ok(pack.index[(rg.ITEM, x)], 0)]
        return max(other)[1] if other else ""

    def _counts(self, milestones: list[dict]) -> None:
        """Splits each stage's milestone load over its deliveries by weight: mass-producible items get large
        counts, assembled ones a quarter of that, items made by hand or ritual steps a sliver."""
        by_stage: dict[int, list[dict]] = collections.defaultdict(list)
        for m in milestones:
            by_stage[m["stage"]] += (m["validation"] or {}).get("items", [])
        for stage, rows in by_stage.items():
            share = 1 - self.params.module_share if self.params.basics.get(stage) else 1
            weights = [self._weight(r["item"]) for r in rows]
            total = sum(weights)
            for r, w in zip(rows, weights):
                r["count"] = nice(self.params.load(stage) * share * w / total)
                if w == WEIGHT_HAND:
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


def nice(value: float) -> int:
    """At least 1; two significant digits above 100, so counts read like 3,000 or 120,000, not 2,987."""
    value = max(1, round(value))
    if value < 100:
        return value
    scale = 10 ** (len(str(value)) - 2)
    return round(value / scale) * scale


def unlock(k: Keystone) -> dict:
    ingredients = [{"item": name, "count": count} for name, count in k.ingredients]
    ingredients += [None] * (9 - len(ingredients))
    return {"item": k.item, "gate_mode": "machine", "recipes_to_ban": k.bans,
            "recipe": {"type": f"arffornia:{progression.slug(k.item)}_recipe", "ingredients": ingredients,
                       "result": [{"item": k.item, "count": 1}], "energy": 0, "time": 0},
            "shop_price": None}


def graph_key(mod: str) -> str:
    return progression.slug(mod)


def title(item: str) -> str:
    return item.split(":", 1)[1].split("/")[-1].replace("_", " ").title()


def modules(params: Params) -> dict[int, list[dict]]:
    """Fixed counts, never scaled by team size: the module's share of the stage load, split over the basics."""
    out = {}
    for stage, basics in params.basics.items():
        if basics and 1 <= stage <= params.stages:
            each = nice(params.load(stage) * params.module_share / len(basics))
            out[stage] = [{"item": b, "count": each} for b in basics]
    return out


def generate(graph: dict, params: Params, source: str = "") -> tuple[dict, dict, Generator]:
    gen = Generator(graph, params)
    keystones = gen.candidates()
    gen.score(keystones)
    gen.place(keystones)
    milestones, graphs = gen.milestones(keystones)
    module = modules(params)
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
        "load": {str(n): sum(i["count"] for m in milestones if m["stage"] == n for i in (m["validation"] or {}).get("items", []))
                 + sum(i["count"] for i in module.get(n, [])) for n in range(1, params.stages + 1)},
    }
    gen.keystones = keystones
    return model, stats, gen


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
        elif rituals:
            shape = "ritual"
        elif "machine" in reasons:
            shape = "power" if POWER_WORDS.search(names) else "new_machine"
        elif reasons == {"tier"}:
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
        elif reasons == {"tier"}:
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


DESIGN_RULES = [flat_effort, graph_share]


def design_lint(model: dict, extra: pathlib.Path | None = None) -> list[dict]:
    """Pacing and design rules run on the proposal after the checks. `extra` is a Python file that defines
    `rules(model) -> list[finding]`, for rules written outside this script (initiative #28 design lint)."""
    rules = list(DESIGN_RULES)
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
            reasons.append(f"{gen.capped[mod][0]} of {gen.capped[mod][1]} keystones kept (--max-per-mod)")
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
                 "unknown_item", "leak", "missing_link", "unlock_unusable", "no_validation"):
        if by_code.get(code):
            problems.append(f"{code}: {by_code[code]}")
    stage_errors = [n for n, st in checks["stages"].items() if st["badge"] == "error"]
    if stage_errors:
        problems.append(f"stages below their threshold: {', '.join(stage_errors)}")
    return problems


def report(stats: dict, checks: dict, problems: list[str], design: list[dict], comparison: dict | None) -> str:
    s = checks["summary"]
    lines = ["| | Count |", "|---|---|",
             f"| Mods with a graph | {stats['mods']}, {stats['magic_mods']} of them tagged magic |",
             f"| Tags | {', '.join(f'{t} {n}' for t, n in stats['tags'].items())} |",
             f"| Mods with a graph and no entry in the tags file | {', '.join(stats['untagged']) or 'none'} |",
             f"| Keystones gated | {stats['keystones']} |",
             f"| Milestones proposed | {stats['milestones']} |",
             f"| Milestones with a cross-graph link | {stats['cross_graph_links']} |",
             f"| Badges: ok / warning / error | {s['ok']} / {s['warning']} / {s['error']} |", ""]
    lines += ["| Keystone reason | Count |", "|---|---|"] + [f"| {k} | {v} |" for k, v in stats["by_reason"].items()]
    lines += ["", "| Stage | Milestones | Items delivered |", "|---|---|---|"]
    lines += [f"| {k} | {v} | {stats['load'][k]:,} |" for k, v in stats["per_stage"].items()]
    lines += ["", "| Check code | Findings |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in s["by_code"].items()]
    if design:
        lines += ["", "| Design lint | Message |", "|---|---|"] + [f"| `{f['code']}` | {f['message']} |" for f in design]
    if comparison:
        lines += ["", f"Hand tree comparison: {comparison['also_gated']} of {comparison['hand_unlocks']} hand-made "
                      f"unlocks of the same mods are keystones here (recall {comparison['recall']})."]
    lines += ["", "Verdict: " + ("clean" if not problems else "; ".join(problems))]
    return "\n".join(lines)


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
    parser.add_argument("--checklist", type=pathlib.Path,
                        help="with --compare: JSON of each hand graph against the proposal, Markdown next to it")
    parser.add_argument("--basics", type=pathlib.Path,
                        help='JSON {"<stage>": ["arffornia:<item>", ...]}: the Arffornia basics of each stage')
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
    args = parser.parse_args(argv)

    basics = json.loads(args.basics.read_text(encoding="utf-8")) if args.basics else {}
    tags = json.loads(args.tags.read_text(encoding="utf-8"))["mods"] if args.tags else {}
    tutorial = json.loads(args.tutorial.read_text(encoding="utf-8"))["milestones"] if args.tutorial else []
    params = Params(stage_weights=tuple(float(w) for w in args.stage_weights.split(",")), tutorial=tuple(tutorial),
                    spine=not args.no_spine, magic_from=args.magic_from, max_unlocks=args.max_unlocks,
                    shared_min=args.shared_min, max_per_mod=args.max_per_mod, max_per_big_mod=args.max_per_big_mod,
                    big_mod=args.big_mod, tags={mod: tuple(t) for mod, t in tags.items()}, weight_tier=args.weight_tier,
                    weight_reach=args.weight_reach, load_base=args.load_base, load_growth=args.load_growth,
                    module_share=args.module_share, basics_per_milestone=args.basics_per_milestone,
                    basics={int(k): v for k, v in basics.items()},
                    exclude=frozenset(x for x in args.exclude.split(",") if x))
    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    try:
        model, stats, gen = generate(graph, params, source=f"progression_gen.py {args.graph.name}")
    except ValueError as error:
        print(f"progression_gen: {error}", file=sys.stderr)
        return 2
    args.output.write_text(json.dumps(model, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    checks = progression_check.build(model, graph)
    if args.checks:
        args.checks.write_text(json.dumps(checks, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.design:
        args.design.write_text(json.dumps(design_fields(gen, model), indent=1) + "\n", encoding="utf-8")
    if args.throughput:
        args.throughput.write_text(json.dumps(throughput(gen), indent=1) + "\n", encoding="utf-8")
    if args.register:
        args.register.write_text(register_markdown(register(gen, model)) + "\n", encoding="utf-8")
    reference = json.loads(args.compare.read_text(encoding="utf-8")) if args.compare else None
    comparison = compare(model, reference) if reference else None
    problems = verdict(checks)
    text = report(stats, checks, problems, design_lint(model, args.design_lint), comparison)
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
