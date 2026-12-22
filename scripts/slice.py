#!/usr/bin/env python3
"""Playable slice tools (docs#183): cut a progression model down to a slice and judge its two completability reports.

  python3 scripts/slice.py cut <model.json> --slice slice.json -o slice-model.json
  python3 scripts/slice.py verdict <check.json> <base-only check.json>

`cut` keeps the slice's graphs up to its last full stage plus the named preview milestones; `recipe_graph.py check`
then proves the cut model on a dump of the slice's own pack. `verdict` fails unless every milestone, unlock and module
passes both with and without the alternative recipes, and no locked item leaks."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

SLICE_FORMAT = "arffornia.slice/1"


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
    unknown_graphs = sorted(set(spec["graphs"]) - {m["graph"] for m in model["milestones"]})
    if unknown_graphs:
        raise SystemExit(f"slice graphs with no milestone in the model: {', '.join(unknown_graphs)}")
    if unknown:
        raise SystemExit(f"preview or linked milestones not in the model: {', '.join(unknown)}")
    full = spec["full_stages"]
    kept = [m for m in model["milestones"]
            if (m["graph"] in spec["graphs"] and m["stage"] <= full) or m["key"] in spec.get("preview", [])]
    names = {m["key"] for m in kept}
    outside = sorted((set(links) | {k for ks in links.values() for k in ks}) - names)
    if outside:
        raise SystemExit(f"linked milestones outside the slice: {', '.join(outside)}")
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
    if not rows and not report["milestones"]:
        rows.append("no milestone checked")
    if not report["modules"]:
        rows.append("no Noyau module checked")
    rows += [f"stage {m['stage']} module {m['item']}: {m['status']}" for m in report["modules"] if m["status"] != "ok"]
    rows += [f"{u['milestone']}: unlock {u['item']} unusable" for u in report["unusable_unlocks"]]
    rows += [f"{n['item']}: never craftable" for n in report["never_craftable"]]
    rows += [f"{x['item']}: craftable before its milestone" for x in report["leaks"]]
    rows += [f"{b['milestone']}: requires {b['requires']} of a later stage" for b in report["backward_links"]]
    rows += [f"{u['milestone']}: {u['item']} by {u['recipe']}, {u['reason']}" for u in report["unwrapped_originals"]]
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
    c = sub.add_parser("cut")
    c.add_argument("model", type=pathlib.Path)
    c.add_argument("--slice", type=pathlib.Path, required=True)
    c.add_argument("-o", "--output", type=pathlib.Path, required=True)
    v = sub.add_parser("verdict")
    v.add_argument("full", type=pathlib.Path)
    v.add_argument("base_only", type=pathlib.Path)
    args = parser.parse_args(argv)

    if args.command == "cut":
        model = cut(json.loads(args.model.read_text(encoding="utf-8")), load_slice(args.slice))
        args.output.write_text(json.dumps(model, indent=1) + "\n", encoding="utf-8")
        print(f"{len(model['milestones'])} slice milestones, stages {[s['number'] for s in model['stages']]}")
        return 0
    ok, text = verdict(json.loads(args.full.read_text(encoding="utf-8")),
                       json.loads(args.base_only.read_text(encoding="utf-8")))
    print(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
