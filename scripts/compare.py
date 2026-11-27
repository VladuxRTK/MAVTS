#!/usr/bin/env python
"""Is variant A really better than the reference? Paired statistics across sequences.

For each variant: per-sequence score averaged over seeds, then paired against the
reference on the same sequences:
  * mean difference (×100) with 95% bootstrap CI (resampling sequences)
  * Wilcoxon signed-rank p-value, Holm-corrected over all comparisons
  * wins / losses over sequences
  * seed-level difference: mean ± std of (variant - reference) aggregate per seed
    (seed i of A vs seed i of the reference)
Optionally per DAVIS attribute (--attributes), see README.

  python scripts/compare.py --runs runs_protocol --ref mamba_spatiotemporal
  python scripts/compare.py --runs runs_protocol --ref mamba_spatiotemporal --source xeval_fbms
  python scripts/compare.py ... --attributes /data/DAVIS/db_info.yml
"""
from __future__ import annotations

import argparse
import json
import re
import zlib
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml
from scipy.stats import wilcoxon


def seq_score(r: dict, metric: str) -> float:
    J, F = r["J"]["mean"], r["F"]["mean"]
    if metric == "F":
        return F
    if metric == "J" or (metric == "auto" and not np.isfinite(F if F is not None else np.nan)):
        return J
    return (J + F) / 2


def load(runs: Path, source: str, metric: str):
    """variant -> seed -> {seq: score}"""
    out = defaultdict(dict)
    fname = f"{source}.json"
    for f in sorted(runs.glob(f"*/{fname}")):
        m = re.match(r"(.*)_s(\d+)$", f.parent.name)
        if not m:
            continue
        r = json.loads(f.read_text())
        out[m.group(1)][int(m.group(2))] = {k: seq_score(v, metric) for k, v in r["per_sequence"].items()
                                            if v.get("n_frames", 1) > 0}
    return out


def holm(p: list[float]) -> list[float]:
    order = np.argsort(p)
    adj = np.empty(len(p))
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(p) - rank) * p[i]))
        adj[i] = run
    return adj.tolist()


def load_attributes(path: Path) -> dict:
    """Accepts {sequences: [{name, attributes: [...]}, ...]} (DAVIS db_info.yml style),
    {name: [attrs]} mappings, or a text file 'name ATTR1 ATTR2 ...' per line."""
    txt = path.read_text()
    try:
        d = yaml.safe_load(txt)
    except Exception:
        d = None
    if isinstance(d, dict) and "sequences" in d:
        return {s["name"]: list(s.get("attributes") or []) for s in d["sequences"]}
    if isinstance(d, dict):
        return {k: list(v or []) for k, v in d.items()}
    out = {}
    for line in txt.splitlines():
        parts = line.replace(",", " ").split()
        if parts:
            out[parts[0]] = parts[1:]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--ref", required=True, help="reference variant, e.g. mamba_spatiotemporal")
    ap.add_argument("--source", default="eval_last", help="eval_last | xeval_<tag> (file stem in each run)")
    ap.add_argument("--metric", default="auto", choices=["auto", "JF", "J", "F"])
    ap.add_argument("--n-boot", type=int, default=10000)
    ap.add_argument("--attributes", default=None)
    ap.add_argument("--variants", nargs="*", default=None,
                    help="restrict the comparison family (default: every variant found). The Holm family is "
                         "exactly this list, so use the SAME list for every table of the paper.")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    data = load(Path(args.runs), args.source, args.metric)
    if args.ref not in data:
        raise SystemExit(f"reference '{args.ref}' not found; variants: {sorted(data)}")
    # One bootstrap stream per (reference, variant) pair, seeded from their names: the CI of a comparison
    # no longer depends on which other variants are in the run (previously one shared stream was consumed
    # in list order, so adding a variant shifted the CIs of the others in the first decimal).
    def rng_for(v):
        return np.random.default_rng(zlib.crc32(f"{args.ref}|{v}|{args.metric}".encode()))
    if args.variants:
        missing = [v for v in args.variants if v not in data]
        if missing:
            raise SystemExit(f"variants not found: {missing}; available: {sorted(data)}")

    def seed_avg(v):
        seqs = set.intersection(*[set(d) for d in data[v].values()])
        return {s: float(np.mean([d[s] for d in data[v].values()])) for s in seqs}

    ref = seed_avg(args.ref)
    rows, pvals = [], []
    for v in sorted(args.variants or data):
        if v == args.ref:
            continue
        cur = seed_avg(v)
        seqs = sorted(set(cur) & set(ref))
        d = np.array([cur[s] - ref[s] for s in seqs])
        boots = rng_for(v).choice(d, size=(args.n_boot, len(d)), replace=True).mean(1)
        lo, hi = np.percentile(boots, [2.5, 97.5])
        try:
            p = float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
        except ValueError:
            p = 1.0
        common = sorted(set(data[v]) & set(data[args.ref]))
        sd = [np.mean(list(data[v][s].values())) - np.mean(list(data[args.ref][s].values())) for s in common]
        rows.append({"variant": v, "n_seq": len(seqs), "delta": d.mean() * 100, "ci": (lo * 100, hi * 100),
                     "p": p, "wins": int((d > 0).sum()), "losses": int((d < 0).sum()),
                     "seed_delta": (np.mean(sd) * 100, np.std(sd, ddof=1) * 100 if len(sd) > 1 else float("nan")),
                     "n_seed_pairs": len(common)})
        pvals.append(p)
    for r, pa in zip(rows, holm(pvals) if pvals else []):
        r["p_holm"] = pa

    print(f"reference: {args.ref}   source: {args.source}   metric: {args.metric}   (Δ in points ×100)   "
          f"Holm family: {len(rows)} comparisons\n")
    print("| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        sig = " *" if r["p_holm"] < 0.05 and r["ci"][0] * r["ci"][1] > 0 else ""
        print(f"| {r['variant']} | {r['delta']:+.2f}{sig} | [{r['ci'][0]:+.2f}, {r['ci'][1]:+.2f}] | {r['p']:.3g} | "
              f"{r['p_holm']:.3g} | {r['wins']}/{r['losses']} | {r['seed_delta'][0]:+.2f} ± {r['seed_delta'][1]:.2f} "
              f"({r['n_seed_pairs']}) |")
    print("\n* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small "
          "differences are usually NOT significant -- report that honestly.")

    if args.attributes:
        attrs = load_attributes(Path(args.attributes))
        all_attr = sorted({a for v in attrs.values() for a in v})
        print(f"\nPer-attribute mean score (×100, seed-averaged) on sequences having the attribute:\n")
        print("| variant | " + " | ".join(f"{a} (n={sum(a in attrs.get(s, []) for s in ref)})" for a in all_attr) + " |")
        print("|---" * (len(all_attr) + 1) + "|")
        for v in sorted(data):
            cur = seed_avg(v)
            cells = []
            for a in all_attr:
                ss = [s for s in cur if a in attrs.get(s, [])]
                cells.append(f"{np.mean([cur[s] for s in ss]) * 100:.1f}" if ss else "–")
            print(f"| {v}{' (ref)' if v == args.ref else ''} | " + " | ".join(cells) + " |")
        missing = [s for s in ref if s not in attrs]
        if missing:
            print(f"\n(no attributes for: {missing})")
    if args.out:
        Path(args.out).write_text(json.dumps(rows, indent=2, default=float))


if __name__ == "__main__":
    main()
