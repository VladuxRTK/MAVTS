#!/usr/bin/env python
"""YouTube-Objects summary per model: J averaged over videos and over classes (the usual protocol), mean +- std
over seeds, plus per-class J of the class-averaged score.

    python scripts/yto_table.py --runs runs_protocol runs_resnet18 > stats/YTO_TABLE.md
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", default=["runs_protocol"])
    ap.add_argument("--source", default="xeval_ytobj_w4")
    args = ap.parse_args()
    rows = defaultdict(lambda: {"video": [], "class": [], "per_class": defaultdict(list), "n": None})
    for runs in args.runs:
        for f in sorted(Path(runs).glob(f"*/{args.source}.json")):
            m = re.match(r"(.*)_s(\d+)$", f.parent.name)
            if not m:
                continue
            r = json.loads(f.read_text())
            per = {k: v["J"]["mean"] for k, v in r["per_sequence"].items() if v.get("n_frames", 1) > 0}
            groups = defaultdict(list)
            for k, v in per.items():
                groups[k.split("__", 1)[0]].append(v)
            row = rows[m.group(1)]
            row["video"].append(np.mean(list(per.values())))
            row["class"].append(np.mean([np.mean(v) for v in groups.values()]))
            for g, v in groups.items():
                row["per_class"][g].append(np.mean(v))
            row["n"] = len(per)
    if not rows:
        raise SystemExit(f"no {args.source}.json found")
    classes = sorted({g for r in rows.values() for g in r["per_class"]})
    print(f"# YouTube-Objects, region similarity J x100 ({args.source}), mean +- std over seeds\n")
    print("| model | videos | J (video mean) | J (class mean) | " + " | ".join(classes) + " |")
    print("|---|---|---|---|" + "---|" * len(classes))
    for name in sorted(rows, key=lambda k: -np.mean(rows[k]["class"])):
        r = rows[name]
        cells = [f"{100 * np.mean(r['per_class'][c]):.1f}" for c in classes]
        print(f"| {name} | {r['n']} | {100 * np.mean(r['video']):.1f} +- {100 * np.std(r['video']):.1f} | "
              f"{100 * np.mean(r['class']):.1f} +- {100 * np.std(r['class']):.1f} | " + " | ".join(cells) + " |")


if __name__ == "__main__":
    main()
