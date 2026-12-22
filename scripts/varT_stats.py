#!/usr/bin/env python
"""Variable- vs fixed-clip-length training: each *_varT model against its fixed-length counterpart at W=4, 8, 16
(paired over DAVIS val sequences, seeds averaged), with Holm correction over the 9 comparisons.
    python scripts/varT_stats.py --runs runs_protocol > stats/varT_vs_fixed.md"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

PAIRS = [("mamba_trajectory", "mamba_trajectory_varT"), ("mamba_dualtraj", "mamba_dualtraj_varT"),
         ("mamba_spatiotemporal", "mamba_spatiotemporal_varT")]
SOURCES = [("xeval_davis16_w4", 4), ("xeval_davis16", 8), ("xeval_davis16_clip16", 16)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs_protocol")
    args = ap.parse_args()
    here = Path(__file__).resolve().parent
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for src, w in SOURCES:
            for ref, var in PAIRS:
                out = Path(tmp) / f"{src}_{var}.json"
                subprocess.run([sys.executable, str(here / "compare.py"), "--runs", args.runs, "--ref", ref,
                                "--source", src, "--variants", ref, var, "--out", str(out)],
                               check=True, stdout=subprocess.DEVNULL)
                d = json.loads(out.read_text())
                rows.append((w, ref, var, (d["rows"] if isinstance(d, dict) else d)[0]))
    p = np.array([r["p"] for *_, r in rows])
    holm, run = np.empty(len(p)), 0.0
    for k, i in enumerate(np.argsort(p)):
        run = max(run, (len(p) - k) * p[i]); holm[i] = min(1.0, run)
    print("| W | fixed | variable | delta | 95% CI | p | p (Holm, 9) | wins/losses | seed-level |")
    print("|---|---|---|---|---|---|---|---|---|")
    for (w, ref, var, r), h in zip(rows, holm):
        sig = "*" if h < 0.05 and (r["ci"][0] > 0 or r["ci"][1] < 0) else ""
        print(f"| {w} | {ref} | {var} | {r['delta']:+.2f}{sig} | [{r['ci'][0]:+.2f}, {r['ci'][1]:+.2f}] | {r['p']:.3g} | "
              f"{h:.3g} | {r['wins']}/{r['losses']} | {r['seed_delta'][0]:+.2f} ± {r['seed_delta'][1]:.2f} |")


if __name__ == "__main__":
    main()
