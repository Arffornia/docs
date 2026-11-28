#!/usr/bin/env python3
"""Progression graph generator, deterministic part (spec 017, initiative #28). Stdlib only.

  python3 scripts/progression_gen.py <graph.json> -o proposal.json [--checks checks.json]
      [--report report.md] [--compare model.json] [--stages 11] [--max-unlocks 4] ...

Reads the compact recipe graph of `recipe_graph.py compact`, finds the keystones of every mod (its
machines and the assembled items that build machines and blocks), scores their power, places them
on stages and groups them into milestones, one graph per mod. Writes a draft snapshot that follows
progression-model.schema.json, then runs the editor checks of progression_check.py on it (lint of
spec 017 and completability). Design: docs/specs/017-progression-model/generator.md.
Exit code 1 when the proposal has an error badge, a leak or a cycle.
"""
from __future__ import annotations

import argparse
import collections
import heapq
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


@dataclass
class Params:
    stages: int = 11
    max_unlocks: int = 4
    shared_min: int = 3
    max_per_mod: int = 40
    deliver_items: int = 3
    deliver_count: int = 8
    weight_tier: float = 3.0
    weight_reach: float = 0.5
    exclude: frozenset[str] = frozenset()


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
        # Grown essences and block drops come from sources a recipe ban cannot remove.
        world |= {x for r, rid in enumerate(base.recipe_ids) if rid.startswith(("grow:", "source:"))
                  for x in base.outputs[r]}
        builds: dict[str, set[str]] = collections.defaultdict(set)
        for type_idx, inputs, outputs, _ in self.graph["recipes"]:
            if self.types[type_idx] not in ASSEMBLY_TYPES:
                continue
            made = {o for out in outputs for o in self.alts[out[0]] if o in self.blocks and not self.excluded(mod_of(o))}
            for slot in inputs:
                alternatives = self.alts[slot[0]]
                if len(alternatives) == 1 and slot[2] == rg.ITEM:
                    builds[alternatives[0]] |= made - {alternatives[0]}
        candidates: dict[str, Keystone] = {}
        ladders: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
        for x, rows in self.producers.items():
            mod = mod_of(x)
            idx = base.index.get((rg.ITEM, x))
            if (self.excluded(mod) or idx is None or idx in world or not start[idx] or rg.NEVER_WORLD.search(x)
                    or any(self.types[row[0]] not in ASSEMBLY_TYPES for row in rows)):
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
        found = {x: k for x, k in candidates.items() if k.reasons}
        by_mod: dict[str, list[Keystone]] = collections.defaultdict(list)
        for k in found.values():
            by_mod[k.mod].append(k)
        kept = {}
        for mod, rows in by_mod.items():
            rows.sort(key=lambda k: (-("machine" in k.reasons), -len(builds[k.item]), k.item))
            kept.update((k.item, k) for k in rows[:self.params.max_per_mod])
        self._choose_recipes(kept, base)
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
        """Stage by power quantile, then never before what it needs, never before a lower tier of its family."""
        ranked = sorted(keystones.values(), key=lambda k: (k.score, k.item))
        for rank, k in enumerate(ranked):
            k.stage = 1 + rank * self.params.stages // max(1, len(ranked))
        families: dict[tuple[str, str], list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            families[(k.mod, k.family)].append(k)
        order = sorted(keystones.values(), key=lambda k: (k.depth, k.item))
        changed = True
        while changed:
            changed = False
            for k in order:
                floor = max((keystones[j].stage for j in k.direct), default=1)
                if floor > k.stage:
                    k.stage, changed = floor, True
            for rows in families.values():
                rows.sort(key=lambda k: (k.tier, k.item))
                for lower, higher in zip(rows, rows[1:]):
                    if higher.tier > lower.tier and higher.stage < lower.stage:
                        higher.stage, changed = lower.stage, True

    def milestones(self, keystones: dict[str, Keystone]) -> tuple[list[dict], list[dict]]:
        groups: dict[tuple[str, int, int], list[Keystone]] = collections.defaultdict(list)
        for k in keystones.values():
            groups[(k.mod, k.stage, k.layer)].append(k)
        owner: dict[str, str] = {}
        rows: list[tuple[str, list[Keystone]]] = []
        used: set[str] = set()
        for (mod, _, _), members in sorted(groups.items()):
            members.sort(key=lambda k: (-k.reach, k.item))
            for start in range(0, len(members), self.params.max_unlocks):
                chunk = members[start:start + self.params.max_unlocks]
                base = f"{graph_key(mod)}/{progression.slug(chunk[0].item.split(':', 1)[1].split('/')[-1])}"[:120]
                key, n = base, 2
                while key in used:
                    key, n = f"{base}_{n}", n + 1
                used.add(key)
                owner.update((k.item, key) for k in chunk)
                rows.append((key, chunk))

        requires: dict[str, set[str]] = {key: {owner[j] for k in chunk for j in k.direct} - {key} for key, chunk in rows}
        ancestors: dict[str, set[str]] = {}
        for key, chunk in sorted(rows, key=lambda r: (r[1][0].layer, r[0])):
            ancestors[key] = set().union(*({p} | ancestors[p] for p in requires[key]))
            requires[key] = {p for p in requires[key] if not any(p in ancestors[q] for q in requires[key] if q != p)}

        out, graphs = [], {}
        for key, chunk in rows:
            lead = chunk[0]
            graphs.setdefault(lead.mod, lead.item)
            mine = {k.item for k in chunk}
            deliver = self._deliveries(chunk, mine)
            out.append({
                "key": key,
                "graph": graph_key(lead.mod),
                "stage": lead.stage,
                "title": {"en": title(lead.item) + (f" and {len(chunk) - 1} more" if len(chunk) > 1 else "")},
                "description": {"en": "Unlocks " + ", ".join(k.item for k in chunk) + "."},
                "requires": sorted(requires[key]),
                "validation": {"type": "deliver", "items": [{"item": x, "count": self.params.deliver_count}
                                                            for x in deliver]} if deliver else None,
                "unlocks": [unlock(k) for k in chunk],
                "effort": max(k.depth for k in chunk),
                "power": {"score": round(max(k.score for k in chunk), 2), "depth": max(k.depth for k in chunk),
                          "reach": sum(k.reach for k in chunk), "tier": max(k.tier for k in chunk),
                          "keystones": {k.item: k.reasons for k in chunk}},
                "source": "tool",
            })
        graph_rows = [{"key": graph_key(mod), "name": {"en": mod.replace("_", " ").title()}, "mod_id": mod,
                       "branch": "neutral", "icon_item": icon} for mod, icon in sorted(graphs.items())]
        return out, graph_rows

    def _deliveries(self, chunk: list[Keystone], mine: set[str]) -> list[str]:
        """The deepest plain-item ingredients of the milestone's unlocks: proof the player can build them."""
        pack, depth = self.pack, self.depth
        allowed = {pack.index[(rg.ITEM, j)] for k in chunk for j in k.needs}
        options = set()
        for k in chunk:
            for name, _ in k.ingredients:
                if name.startswith("#"):
                    members = [m for m in self.graph["tags"].get(name[1:], []) if (rg.ITEM, m) in pack.index]
                    name = min(members, key=lambda m: (depth[pack.index[(rg.ITEM, m)]], m), default="")
                if (name and name not in mine and name != rg.CRAFTER
                        and self.keys[pack.index[(rg.ITEM, name)]] <= allowed):
                    options.add(name)
        ranked = sorted(options, key=lambda x: (-depth[pack.index[(rg.ITEM, x)]], x))
        return ranked[:self.params.deliver_items]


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


def generate(graph: dict, params: Params, source: str = "") -> tuple[dict, dict]:
    gen = Generator(graph, params)
    keystones = gen.candidates()
    gen.score(keystones)
    gen.place(keystones)
    milestones, graphs = gen.milestones(keystones)
    stages = [{"number": n, "name": {"en": f"Stage {n}"}, "threshold": progression.DEFAULT_THRESHOLD, "module": []}
              for n in range(1, params.stages + 1)]
    model = {"schema_version": 1, "version": 0, "status": "draft", "source": source,
             "stages": stages, "graphs": graphs or [{"key": "empty", "name": {"en": "Empty"}, "branch": "neutral"}],
             "milestones": milestones}
    stats = {
        "mods": len(graphs),
        "keystones": len(keystones),
        "milestones": len(milestones),
        "by_reason": dict(sorted(collections.Counter(r.split(":")[0] for k in keystones.values()
                                                     for r in k.reasons).items())),
        "per_stage": {str(n): sum(m["stage"] == n for m in milestones) for n in range(1, params.stages + 1)},
        "cross_graph_links": sum(any(p.split("/")[0] != m["graph"] for p in m["requires"]) for m in milestones),
    }
    return model, stats


def compare(proposal: dict, reference: dict) -> dict:
    """How many of the hand tree's unlocks the generator also gates, for the mods both cover."""
    proposed = {u["item"] for m in proposal["milestones"] for u in m["unlocks"]}
    mods = {g["mod_id"] for g in proposal["graphs"]}
    hand = {u["item"] for m in reference["milestones"] for u in m["unlocks"] if mod_of(u["item"]) in mods}
    return {"hand_unlocks": len(hand), "also_gated": len(hand & proposed),
            "recall": round(len(hand & proposed) / len(hand), 3) if hand else None}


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


def report(stats: dict, checks: dict, problems: list[str], comparison: dict | None) -> str:
    s = checks["summary"]
    lines = ["| | Count |", "|---|---|",
             f"| Mods with a graph | {stats['mods']} |",
             f"| Keystones gated | {stats['keystones']} |",
             f"| Milestones proposed | {stats['milestones']} |",
             f"| Milestones with a cross-graph link | {stats['cross_graph_links']} |",
             f"| Badges: ok / warning / error | {s['ok']} / {s['warning']} / {s['error']} |", ""]
    lines += ["| Keystone reason | Count |", "|---|---|"] + [f"| {k} | {v} |" for k, v in stats["by_reason"].items()]
    lines += ["", "| Stage | Milestones |", "|---|---|"] + [f"| {k} | {v} |" for k, v in stats["per_stage"].items()]
    lines += ["", "| Check code | Findings |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in s["by_code"].items()]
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
    parser.add_argument("--compare", type=pathlib.Path, help="a snapshot to compare with, e.g. the converted hand tree")
    defaults = Params()
    for name in ("stages", "max_unlocks", "shared_min", "max_per_mod", "deliver_items", "deliver_count"):
        parser.add_argument("--" + name.replace("_", "-"), type=int, default=getattr(defaults, name))
    for name in ("weight_tier", "weight_reach"):
        parser.add_argument("--" + name.replace("_", "-"), type=float, default=getattr(defaults, name))
    parser.add_argument("--exclude", default="", help="comma-separated namespaces that get no graph")
    args = parser.parse_args(argv)

    params = Params(stages=args.stages, max_unlocks=args.max_unlocks, shared_min=args.shared_min,
                    max_per_mod=args.max_per_mod, deliver_items=args.deliver_items, deliver_count=args.deliver_count,
                    weight_tier=args.weight_tier, weight_reach=args.weight_reach,
                    exclude=frozenset(x for x in args.exclude.split(",") if x))
    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    model, stats = generate(graph, params, source=f"progression_gen.py {args.graph.name}")
    args.output.write_text(json.dumps(model, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    checks = progression_check.build(model, graph)
    if args.checks:
        args.checks.write_text(json.dumps(checks, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    comparison = compare(model, json.loads(args.compare.read_text(encoding="utf-8"))) if args.compare else None
    problems = verdict(checks)
    text = report(stats, checks, problems, comparison)
    if args.report:
        args.report.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
