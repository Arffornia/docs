#!/usr/bin/env python3
"""Playable slice tools (docs#183): cut a progression model down to a slice, and check a dump with the Arffornia
recipes of an Arffornia_Mods checkout instead of the ones the dump's server had.

  python3 scripts/slice.py overlay <Mods data/arffornia/recipe dirs> [--data <Mods data dirs>] --dump <dump-dir> -o arffornia-recipes.jsonl
  python3 scripts/slice.py dump <dump-dir> --arffornia arffornia-recipes.jsonl -o <new dump dir>
  python3 scripts/slice.py cut <model.json> --slice slice.json -o slice-model.json
  python3 scripts/slice.py verdict <check.json> <base-only check.json>

`overlay` evaluates each recipe's `neoforge:conditions` against the dump's mods and tags, as the game does at load.
`dump` writes a dump whose `arffornia:` recipes are exactly those lines, so a recipe the Mods branch removed is gone.
`cut` keeps the slice's graphs up to its last full stage plus the named preview milestones; `recipe_graph.py check
--mods` then proves the cut model with only the slice's mods installed. `verdict` fails unless every milestone,
unlock and module passes both with and without the alternative recipes, and no locked item leaks."""
from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import sys

SLICE_FORMAT = "arffornia.slice/1"
GRID = {"minecraft:crafting_shaped", "minecraft:crafting_shapeless"}


def condition_holds(condition: dict, mods: set[str], tags: dict[str, list[str]]) -> bool:
    kind = condition.get("type")
    if kind == "neoforge:mod_loaded":
        return condition["modid"] in mods
    if kind == "neoforge:tag_empty":
        return not tags.get(condition["tag"])
    if kind == "neoforge:not":
        return not condition_holds(condition["value"], mods, tags)
    if kind == "neoforge:and":
        return all(condition_holds(c, mods, tags) for c in condition["values"])
    if kind == "neoforge:or":
        return any(condition_holds(c, mods, tags) for c in condition["values"])
    if kind in ("neoforge:true", "neoforge:false"):
        return kind == "neoforge:true"
    raise ValueError(f"unknown recipe condition {kind}")


def members(ingredient, tags: dict[str, list[str]]) -> list[str]:
    options = ingredient if isinstance(ingredient, list) else [ingredient]
    return [x for o in options for x in (tags.get(o["tag"], []) if "tag" in o else [o["item"]])]


def dump_row(recipe_id: str, recipe: dict, tags: dict[str, list[str]]) -> dict:
    """A recipe file as a line of the dump's `recipes.jsonl`: `recipe_graph.py compact` reads grid recipes from the
    expanded `ingredients` and every other type from `json`."""
    kind = recipe["type"]
    if kind == "minecraft:crafting_shapeless":
        ingredients = [members(i, tags) for i in recipe["ingredients"]]
    elif kind == "minecraft:crafting_shaped":
        ingredients = [members(recipe["key"][c], tags) for line in recipe["pattern"] for c in line if c != " "]
    else:
        ingredients = []
    if "result" in recipe and isinstance(recipe["result"], dict):
        result = {"item": recipe["result"]["id"], "count": recipe["result"].get("count", 1)}
    elif recipe.get("results"):
        first = recipe["results"][0]
        result = {"item": first["id"], "count": first.get("count", 1)}
    else:
        result = None
    row = {"id": recipe_id, "type": "minecraft:crafting" if kind in GRID else kind, "serializer": kind,
           "ingredients": ingredients, "json": {k: v for k, v in recipe.items() if k != "neoforge:conditions"}}
    if result:
        row["result"] = result
    return row


def overlay(recipe_dirs: list[pathlib.Path] | pathlib.Path, dump: pathlib.Path) -> list[dict]:
    """The Arffornia recipes of a Mods checkout (its generated and hand-written `data/arffornia/recipe` folders) that
    load in the dump's pack, as dump lines, sorted by id."""
    recipe_dirs = [recipe_dirs] if isinstance(recipe_dirs, pathlib.Path) else recipe_dirs
    tags = json.loads((dump / "tags.json").read_text(encoding="utf-8"))
    mods = {json.loads(line)["id"].split(":", 1)[0] for line in (dump / "items.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()}
    rows = {}
    for recipe_dir in recipe_dirs:
        for path in recipe_dir.rglob("*.json"):
            recipe = json.loads(path.read_text(encoding="utf-8"))
            recipe_id = "arffornia:" + path.relative_to(recipe_dir).with_suffix("").as_posix()
            if recipe_id in rows:
                raise SystemExit(f"{recipe_id} is in two recipe folders")
            if all(condition_holds(c, mods, tags) for c in recipe.get("neoforge:conditions", [])):
                rows[recipe_id] = dump_row(recipe_id, recipe, tags)
    return [rows[k] for k in sorted(rows)]


def other_namespaces(data_dirs: list[pathlib.Path]) -> list[str]:
    """Ids of the recipes a Mods checkout ships outside `data/arffornia` (the stage 1 keystone locks at Create, AE2
    and Mekanism ids). `dump` keeps the dump's copy of those, so a change to one needs a new dump, not an overlay."""
    return sorted(f"{ns.name}:{path.relative_to(ns / 'recipe').with_suffix('').as_posix()}"
                  for data in data_dirs if data.is_dir() for ns in data.iterdir()
                  if ns.name != "arffornia" and (ns / "recipe").is_dir() for path in (ns / "recipe").rglob("*.json"))


def write_dump(dump: pathlib.Path, arffornia: list[dict], out: pathlib.Path) -> tuple[int, int]:
    """Copies `dump` to `out` with its `arffornia:` recipes replaced by `arffornia`. Returns (removed, added)."""
    out.mkdir(parents=True, exist_ok=True)
    for name in ("items.jsonl", "tags.json", "summary.json", "banned.jsonl"):
        if (dump / name).exists():
            shutil.copyfile(dump / name, out / name)
    removed = 0
    with (dump / "recipes.jsonl").open(encoding="utf-8") as src, (out / "recipes.jsonl").open("w", encoding="utf-8") as dst:
        for line in src:
            if not line.strip():
                continue
            if json.loads(line)["id"].startswith("arffornia:"):
                removed += 1
                continue
            dst.write(line if line.endswith("\n") else line + "\n")
        for row in arffornia:
            dst.write(json.dumps(row, separators=(",", ":")) + "\n")
    return removed, len(arffornia)


def load_slice(path: pathlib.Path) -> dict:
    spec = json.loads(path.read_text(encoding="utf-8"))
    if spec.get("format") != SLICE_FORMAT:
        raise SystemExit(f"{path}: format must be {SLICE_FORMAT}")
    return spec


def in_slice(item: str, mods: set[str]) -> bool:
    return item.lstrip("#").split(":", 1)[0] in mods | {"minecraft", "arffornia", "c"}


def cut(model: dict, spec: dict) -> dict:
    """The slice's milestones: every milestone of its graphs up to stage `full_stages`, plus the `preview` keys.
    Requirements on milestones outside the slice are dropped, and `links` adds the ones the slice needs because a mod
    outside it no longer makes an input earlier; stages past `full_stages` keep no Noyau module."""
    keys = {m["key"] for m in model["milestones"]}
    links = spec.get("links", {})
    unknown = sorted((set(spec.get("preview", [])) | set(links) | {k for ks in links.values() for k in ks}) - keys)
    if unknown:
        raise SystemExit(f"preview or linked milestones not in the model: {', '.join(unknown)}")
    full = spec["full_stages"]
    kept = [m for m in model["milestones"]
            if (m["graph"] in spec["graphs"] and m["stage"] <= full) or m["key"] in spec.get("preview", [])]
    names = {m["key"] for m in kept}
    mods = set(spec["mods"])
    off = sorted({f"{m['key']}: {i['item']}" for m in kept for i in (m.get("validation") or {}).get("items", [])
                  if not in_slice(i["item"], mods)})
    if off:
        raise SystemExit("slice milestones deliver items of mods outside the slice:\n  " + "\n  ".join(off))
    milestones = [{**m, "requires": [r for r in dict.fromkeys(m["requires"] + links.get(m["key"], [])) if r in names]}
                  for m in kept]
    last = max(m["stage"] for m in milestones)
    stages = []
    for stage in model.get("stages", []):
        if stage["number"] <= full:
            stages.append(stage)
        elif stage["number"] <= last:
            stages.append({**stage, "module": []})
    return {**model, "status": "draft", "source": f"{model.get('source') or 'model'}, cut to {spec.get('name')}",
            "stages": stages, "milestones": milestones,
            "graphs": [g for g in model.get("graphs", []) if g.get("key", g.get("id")) in {m["graph"] for m in milestones}]}


def failures(report: dict) -> list[str]:
    rows = [f"{m['key']}: {m['status']}" for m in report["milestones"] if m["status"] != "ok"]
    rows += [f"stage {m['stage']} module {m['item']}: {m['status']}" for m in report["modules"] if m["status"] != "ok"]
    rows += [f"{u['milestone']}: unlock {u['item']} unusable" for u in report["unusable_unlocks"]]
    rows += [f"{n['item']}: never craftable" for n in report["never_craftable"]]
    rows += [f"{x['item']}: craftable before its milestone" for x in report["leaks"]]
    return rows


def verdict(full: dict, base_only: dict) -> tuple[bool, str]:
    lines = []
    for name, report in (("with alternatives", full), ("base recipes only", base_only)):
        s = report["summary"]
        bad = failures(report)
        lines.append(f"{name}: {s['ok']}/{s['milestones']} milestones ok, "
                     f"{sum(m['status'] == 'ok' for m in report['modules'])}/{len(report['modules'])} modules ok"
                     + (f"; {len(bad)} failing: " + "; ".join(bad) if bad else ""))
    kept, known = full["alternatives"]["kept"], full["alternatives"]["known"]
    lines.append(f"alternatives that run in this pack: {len(kept)} of {known}"
                 + ("; both runs above check the same recipes" if known and not kept else ""))
    ok = not failures(full) and not failures(base_only)
    return ok, "\n".join(lines)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    o = sub.add_parser("overlay")
    o.add_argument("recipes", type=pathlib.Path, nargs="+",
                   help="Arffornia_Mods src/generated/resources/data/arffornia/recipe and src/main/resources/data/arffornia/recipe")
    o.add_argument("--data", type=pathlib.Path, nargs="*", default=[],
                   help="the checkout's data folders, to list its recipes outside data/arffornia that the dump keeps")
    o.add_argument("--dump", type=pathlib.Path, required=True)
    o.add_argument("-o", "--output", type=pathlib.Path, required=True)
    d = sub.add_parser("dump")
    d.add_argument("dump", type=pathlib.Path)
    d.add_argument("--arffornia", type=pathlib.Path, required=True, help="jsonl written by `overlay`")
    d.add_argument("-o", "--output", type=pathlib.Path, required=True)
    c = sub.add_parser("cut")
    c.add_argument("model", type=pathlib.Path)
    c.add_argument("--slice", type=pathlib.Path, required=True)
    c.add_argument("-o", "--output", type=pathlib.Path, required=True)
    m = sub.add_parser("mods")
    m.add_argument("--slice", type=pathlib.Path, required=True)
    v = sub.add_parser("verdict")
    v.add_argument("full", type=pathlib.Path)
    v.add_argument("base_only", type=pathlib.Path)
    args = parser.parse_args(argv)

    if args.command == "overlay":
        rows = overlay(args.recipes, args.dump)
        args.output.write_text("".join(json.dumps(r, separators=(",", ":"), sort_keys=True) + "\n" for r in rows),
                               encoding="utf-8")
        print(f"{len(rows)} Arffornia recipes load in {args.dump}")
        kept = other_namespaces(args.data)
        if kept:
            print(f"{len(kept)} recipes outside data/arffornia are not overlaid; the dump's copies stay: {', '.join(kept)}")
        return 0
    if args.command == "dump":
        rows = [json.loads(line) for line in args.arffornia.read_text(encoding="utf-8").splitlines() if line.strip()]
        removed, added = write_dump(args.dump, rows, args.output)
        print(f"{args.output}: {removed} Arffornia recipes of the dump replaced by {added}")
        return 0
    if args.command == "cut":
        model = cut(json.loads(args.model.read_text(encoding="utf-8")), load_slice(args.slice))
        args.output.write_text(json.dumps(model, indent=1) + "\n", encoding="utf-8")
        print(f"{len(model['milestones'])} slice milestones, stages {[s['number'] for s in model['stages']]}")
        return 0
    if args.command == "mods":
        print(",".join(load_slice(args.slice)["mods"]))
        return 0
    ok, text = verdict(json.loads(args.full.read_text(encoding="utf-8")),
                       json.loads(args.base_only.read_text(encoding="utf-8")))
    print(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
