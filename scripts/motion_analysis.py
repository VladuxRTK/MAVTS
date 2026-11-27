#!/usr/bin/env python
"""Exploratory analysis: does the per-sequence gain of a serialization depend on the motion in the sequence?
Turns the untested explanation of the FBMS result ("little / intermittent object motion") into a test.

For every sequence of DAVIS 2016 val and FBMS test, motion statistics are computed from the stored backward
flow (the flow used by the models) on the annotated frames, with the ground-truth mask:
    obj_rel   |mean flow on the object - median flow on the background|   (object motion relative to camera)
    camera    |median flow on the background|                               (camera motion)
    size      object area fraction
All motions are in % of the flow-image width per frame. The gain is (variant - reference), averaged over seeds,
at the main inference window. Reported: Spearman rho with a 95% bootstrap CI (sequences resampled), per dataset
and pooled. CPU only; can run while the GPU trains.

    python scripts/motion_analysis.py --runs runs_protocol --out stats/motion_analysis
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compare import load   # noqa: E402

SETS = {  # name: (score source, metric, annotation dir, flow dir)
    "DAVIS": ("xeval_davis16_w4", "auto", "/data/DAVIS/Annotations/480p", "/data/DAVIS/Flow"),
    "FBMS": ("xeval_fbms_w4", "J", "/data/FBMS/Annotations", "/data/FBMS/Flow"),
}


def motion_stats(ann_dir: Path, flow_dir: Path):
    rel, cam, size = [], [], []
    for m in sorted(ann_dir.glob("*.png")):
        fp = flow_dir / f"{m.stem}.npy"
        if not fp.is_file():
            continue
        f = np.load(fp).astype(np.float32)[0:2]                 # backward flow t -> t-1
        if not np.any(f):                                       # first frame: zero flow
            continue
        h, w = f.shape[1:]
        a = np.asarray(Image.open(m).convert("L").resize((w, h), Image.NEAREST)) > 0
        if a.sum() < 4 or (~a).sum() < 4:
            continue
        bg = np.median(f[:, ~a], axis=1)
        rel.append(100 * np.linalg.norm(f[:, a].mean(1) - bg) / w)
        cam.append(100 * np.linalg.norm(bg) / w)
        size.append(100 * a.mean())
    if not rel:
        return None
    return {"obj_rel": float(np.mean(rel)), "camera": float(np.mean(cam)), "size": float(np.mean(size)),
            "n_frames": len(rel)}


def spearman(x, y):
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y))
    return float(np.corrcoef(rx, ry)[0, 1])


def rho_ci(x, y, n_boot=10000, seed=0):
    x, y = np.asarray(x), np.asarray(y)
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(n_boot):
        i = rng.integers(0, len(x), len(x))
        if np.ptp(x[i]) > 0 and np.ptp(y[i]) > 0:
            bs.append(spearman(x[i], y[i]))
    return spearman(x, y), np.percentile(bs, 2.5), np.percentile(bs, 97.5)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs_protocol")
    ap.add_argument("--ref", default="mamba_spatiotemporal")
    ap.add_argument("--variants", nargs="*", default=["mamba_trajectory", "mamba_dualtraj", "mamba_bidir"])
    ap.add_argument("--out", default="stats/motion_analysis")
    args = ap.parse_args()
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)

    rows = []   # (dataset, seq, motion dict, {variant: gain})
    for ds, (src, metric, ann, flow) in SETS.items():
        data = load(Path(args.runs), src, metric)
        if args.ref not in data:
            print(f"{ds}: no results for {args.ref} in {src}, skipped"); continue
        avg = lambda v: {s: np.mean([data[v][k][s] for k in data[v]]) for s in data[v][next(iter(data[v]))]}
        ref = avg(args.ref)
        gains = {v: avg(v) for v in args.variants if v in data}
        for seq in sorted(ref):
            ms = motion_stats(Path(ann) / seq, Path(flow) / seq)
            if ms is None:
                print(f"  {ds}/{seq}: no usable annotated frames with flow"); continue
            rows.append((ds, seq, ms, {v: 100 * (g[seq] - ref[seq]) for v, g in gains.items() if seq in g}))

    lines = [f"# Gain vs motion (reference {args.ref}, main window W=4)\n",
             "Motion in % of image width per frame, averaged over annotated frames. Exploratory: "
             "Spearman rho, 95% bootstrap CI over sequences.\n"]
    lines.append("| dataset | n | median obj_rel | median camera | median size % |")
    lines.append("|---|---|---|---|---|")
    for ds in SETS:
        r = [x for x in rows if x[0] == ds]
        if r:
            med = lambda k: np.median([x[2][k] for x in r])
            lines.append(f"| {ds} | {len(r)} | {med('obj_rel'):.2f} | {med('camera'):.2f} | {med('size'):.1f} |")
    lines.append("\n| variant | feature | DAVIS rho [CI] | FBMS rho [CI] | pooled rho [CI] |")
    lines.append("|---|---|---|---|---|")
    for v in args.variants:
        for feat in ("obj_rel", "camera", "size"):
            cells = []
            for subset in ("DAVIS", "FBMS", None):
                r = [x for x in rows if (subset is None or x[0] == subset) and v in x[3]]
                if len(r) < 5:
                    cells.append("–"); continue
                rho, lo, hi = rho_ci([x[2][feat] for x in r], [x[3][v] for x in r])
                cells.append("–" if np.isnan(rho) else f"{rho:+.2f} [{lo:+.2f}, {hi:+.2f}]")
            lines.append(f"| {v} | {feat} | " + " | ".join(cells) + " |")
    text = "\n".join(lines)
    print(text)
    Path(f"{out}.md").write_text(text + "\n")
    Path(f"{out}.json").write_text(json.dumps(
        [{"dataset": d, "sequence": s, **m, **{f"gain_{k}": g for k, g in gs.items()}} for d, s, m, gs in rows],
        indent=1))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        feats = (("obj_rel", "object motion relative to camera (% width / frame)", True),
                 ("size", "object size (% of frame)", True))
        fig, axs = plt.subplots(len(feats), len(args.variants), figsize=(4.2 * len(args.variants), 3.5 * len(feats)),
                                sharey=True, squeeze=False)
        for row, (feat, label, logx) in enumerate(feats):
            for ax, v in zip(axs[row], args.variants):
                for ds, mk in (("DAVIS", "o"), ("FBMS", "^")):
                    r = [x for x in rows if x[0] == ds and v in x[3]]
                    ax.scatter([x[2][feat] for x in r], [x[3][v] for x in r], marker=mk, s=22, alpha=.8, label=ds)
                ax.axhline(0, lw=.8, color="k")
                if logx:
                    ax.set_xscale("log")
                ax.set_xlabel(label); ax.grid(alpha=.3)
                if row == 0:
                    ax.set_title(v.replace("mamba_", ""))
            axs[row][0].set_ylabel(f"gain over {args.ref.replace('mamba_', '')} (points)")
        axs[0][0].legend()
        fig.tight_layout(); fig.savefig(f"{out}.png", dpi=200)
        print(f"-> {out}.md, {out}.json, {out}.png")
    except Exception as e:   # plotting is optional
        print("plot skipped:", e)


if __name__ == "__main__":
    main()
