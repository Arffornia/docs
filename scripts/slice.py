#!/usr/bin/env python3
"""Judges the two completability reports of a progression model, with and without the alternative recipes (docs#183).

  python3 scripts/slice.py <check.json> <base-only check.json>

Fails unless every milestone, unlock and module passes both ways, and no locked item leaks."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys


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
    parser.add_argument("full", type=pathlib.Path)
    parser.add_argument("base_only", type=pathlib.Path)
    args = parser.parse_args(argv)
    ok, text = verdict(json.loads(args.full.read_text(encoding="utf-8")),
                       json.loads(args.base_only.read_text(encoding="utf-8")))
    print(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
