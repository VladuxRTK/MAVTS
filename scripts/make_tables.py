#!/usr/bin/env python
"""Aggregate runs (mean ± std over seeds) into Markdown + LaTeX tables.

  python scripts/make_tables.py --runs runs --which last --bench bench
Every number in the paper's results tables should be copied from this output.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

COLS = [("J_mean", "$\\mathcal{J}$\\,$\\uparrow$", 100), ("F_mean", "$\\mathcal{F}$\\,$\\uparrow$", 100),
        ("JF_mean", "$\\mathcal{J}\\&\\mathcal{F}$\\,$\\uparrow$", 100),
        ("J_recall", "$\\mathcal{J}_R$\\,$\\uparrow$", 100), ("J_decay", "$\\mathcal{J}_D$\\,$\\downarrow$", 100),
        ("flicker_err", "Flicker err\\,$\\downarrow$", 100), ("T_self", "$T_{self}$", 100)]


def _ms(v):
    v = np.asarray(v) * 100
    return f"{v.mean():.1f} ± {v.std(ddof=1):.1f}" if len(v) > 1 else f"{v.mean():.1f}"


def cross_tables(runs_dir: Path):
    """Tables from scripts/eval_all.py outputs (xeval_<tag>.json): cross-dataset + robustness."""
    data = defaultdict(lambda: defaultdict(list))   # tag -> variant -> [agg per seed]
    for f in sorted(runs_dir.glob("*/xeval_*.json")):
        r = json.loads(f.read_text())
        data[r["tag"]][re.sub(r"_s\d+$", "", f.parent.name)].append(r["aggregate"])
    if not data:
        return None
    main_tags = [t for t in data if "_" not in t or not re.search(r"_(clip\d+|zeroflow|altflow)(_w\d+)?$", t)]
    rob_tags = [t for t in data if t not in main_tags]
    out = {}
    for title, tags in (("Cross-dataset", main_tags), ("Robustness (DAVIS16)", rob_tags)):
        if not tags:
            continue
        cols = []
        for t in tags:
            a0 = next(iter(data[t].values()))[0]
            if "J_class_mean" in a0:
                cols += [(t, "J_class_mean", f"{t} J(class)"), (t, "J_mean", f"{t} J(seq)")]
            elif np.isfinite(a0.get("F_mean", np.nan)):
                cols += [(t, "JF_mean", f"{t} J&F")]
            else:
                cols += [(t, "J_mean", f"{t} J")]
        variants = sorted({v for t in tags for v in data[t]})
        lines = [f"### {title} (×100, mean ± std over seeds)", "",
                 "| variant | " + " | ".join(c[2] for c in cols) + " |", "|---" * (len(cols) + 1) + "|"]
        tex = ["\\begin{tabular}{l " + "c " * len(cols) + "}", "\\toprule",
               "Variant & " + " & ".join(c[2].replace("&", "\\&").replace("_", "-") for c in cols) + " \\\\",
               "\\midrule"]
        for v in variants:
            cells = [(_ms([a[k] for a in data[t][v]]) if v in data[t] else "–") for t, k, _ in cols]
            lines.append(f"| {v} | " + " | ".join(cells) + " |")
            tex.append(v.replace("_", "-") + " & " + " & ".join(c.replace("±", "$\\pm$") for c in cells) + " \\\\")
            out.setdefault(v, {}).update({c[2]: cells[i] for i, c in enumerate(cols)})
        tex += ["\\bottomrule", "\\end{tabular}"]
        print("\n".join(lines)); print(); print("\n".join(tex)); print()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--which", default="last", choices=["last", "best"])
    ap.add_argument("--source", default=None,
                    help="file stem for the main table instead of eval_<which>, e.g. xeval_davis16_w4")
    ap.add_argument("--bench", default=None, help="directory with benchmark.py json outputs")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    groups = defaultdict(list)
    stem = args.source or f"eval_{args.which}"
    for f in sorted(Path(args.runs).glob(f"*/{stem}.json")):
        run = f.parent
        cfg = yaml.safe_load((run / "config.yaml").read_text())
        name = re.sub(r"_s\d+$", "", run.name)
        r = json.loads(f.read_text())
        params = r["params"]["total"] if "params" in r else json.loads((run / "params.json").read_text())["total"]
        groups[name].append({"agg": r["aggregate"], "params": params, "cfg": cfg, "run": run.name})
    if not groups:
        raise SystemExit(f"no {args.runs}/*/{stem}.json found")

    bench = {}
    if args.bench:
        for f in Path(args.bench).glob("*.json"):
            b = json.loads(f.read_text())
            bench[f"{b['mixer']}_{b['scan']}" + ("_flowin" if b.get("flow_input") else "")] = b

    md = ["| variant | seeds | params | " + " | ".join(c[0] for c in COLS) + " | FPS | mem (MB) |",
          "|" + "---|" * (len(COLS) + 5)]
    tex = ["\\begin{tabular}{l r " + "c " * (len(COLS) + 2) + "}", "\\toprule",
           "Variant & Params & " + " & ".join(c[1] for c in COLS) + " & FPS & Mem (MB) \\\\", "\\midrule"]
    summary = {}
    for name, runs in sorted(groups.items()):
        vals = {k: np.array([r["agg"][k] for r in runs]) * s for k, _, s in COLS}
        n = len(runs)
        cells = []
        for k, _, _ in COLS:
            v = vals[k]
            cells.append(f"{v.mean():.1f} ± {v.std(ddof=1):.1f}" if n > 1 else f"{v.mean():.1f}")
        b = bench.get(name, {})
        # flow-based variants: FPS includes optical-flow time when benchmark.py got --flow-timing
        fps = f"{b.get('fps_incl_flow', b['fps']):.1f}" + ("*" if b.get("needs_flow") and "fps_incl_flow" not in b else "") \
            if b else "–"
        mem = f"{b['peak_mem_MB']:.0f}" if b.get("peak_mem_MB") else "–"
        params = f"{runs[0]['params'] / 1e3:.0f}K"
        md.append(f"| {name} | {n} | {params} | " + " | ".join(cells) + f" | {fps} | {mem} |")
        tex.append(f"{name.replace('_', '-')} & {params} & " + " & ".join(c.replace('±', '$\\pm$') for c in cells)
                   + f" & {fps} & {mem} \\\\")
        summary[name] = {"seeds": [r["run"] for r in runs], "params": runs[0]["params"],
                         **{k: {"mean": float(vals[k].mean()), "std": float(vals[k].std(ddof=1)) if n > 1 else None}
                            for k, _, _ in COLS}}
    tex += ["\\bottomrule", "\\end{tabular}"]
    print("\n".join(md)); print(); print("\n".join(tex))
    print("\n(values ×100; std = sample std over seeds; split = DAVIS16 val; checkpoint =", args.which,
          "; source =", stem + ")")
    print("(FPS of flow-based variants includes optical flow; '*' = flow time NOT included -- rerun benchmark)")
    print()
    cross = cross_tables(Path(args.runs))
    if cross:
        summary["_cross_dataset"] = cross
    if args.out:
        Path(args.out).write_text(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
