#!/usr/bin/env python
"""Copy the small result files of all runs into results/ so that they can be committed to git.
Every number in the paper can be recomputed from these files with compare.py / make_tables.py.

Per run: config.yaml, params.json, log.csv, eval_last.json, xeval_*.json  (no checkpoints, no predictions)
Global : stats/, bench/, bench_w4/, results_*.md/json

    python scripts/collect_results.py --runs runs_protocol runs_resnet18 --out results
"""
import argparse
import shutil
from pathlib import Path

RUN_FILES = ["config.yaml", "params.json", "log.csv", "eval_last.json", "xeval_*.json"]
GLOBAL = ["stats", "bench", "bench_w4", "results_*.md", "results_*.json"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", default=["runs_protocol", "runs_resnet18"])
    ap.add_argument("--out", default="results")
    args = ap.parse_args()
    out = Path(args.out)
    n_files = n_bytes = 0
    for runs in args.runs:
        for run in sorted(p for p in Path(runs).iterdir() if p.is_dir()):
            for pat in RUN_FILES:
                for f in run.glob(pat):
                    dst = out / runs / run.name / f.name
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, dst); n_files += 1; n_bytes += f.stat().st_size
    for pat in GLOBAL:
        for src in Path(".").glob(pat):
            dst = out / src.name
            if src.is_dir():
                shutil.copytree(src, dst, dirs_exist_ok=True)
                fs = [f for f in src.rglob("*") if f.is_file()]
            else:
                shutil.copy2(src, dst); fs = [src]
            n_files += len(fs); n_bytes += sum(f.stat().st_size for f in fs)
    print(f"{n_files} files, {n_bytes / 2**20:.1f} MB -> {out}/")


if __name__ == "__main__":
    main()
