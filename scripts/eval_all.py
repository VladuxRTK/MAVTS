#!/usr/bin/env python
"""Cross-dataset + robustness evaluation of every finished run.

For each run in --runs and each dataset in config `eval_sets` (DAVIS16 val, FBMS,
YouTube-Objects, ...), evaluates <run>/<ckpt>.pt and writes
    <run>/xeval_<set>.json
--clip-len N: every job uses inference window N; tags get suffix _w<N> (xeval_davis16_w4.json ...).
With --robustness, also on the FIRST eval set (DAVIS16):
    xeval_<set>_clip4.json / _clip16.json      inference window length 4 / 16 (trained with 4)
    xeval_<set>_zeroflow.json                  flow models: flow replaced by zeros
    xeval_<set>_altflow.json                   flow models: other flow (e.g. RAFT-small), --alt-flow DIR

  python scripts/eval_all.py --runs runs_protocol --robustness --alt-flow /data/DAVIS/Flow_small
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mavts.data.davis import DavisEvalSequences          # noqa: E402
from mavts.models.mavts import build_model                # noqa: E402
from mavts.utils import dump_json, evaluate_model, load_config, strip_per_frame  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--config", default=None, help="config holding eval_sets (default configs/base.yaml)")
    ap.add_argument("--set", nargs="*", default=[], help="overrides, e.g. eval_sets.fbms.root=/x")
    ap.add_argument("--sets", nargs="*", default=None, help="subset of eval_sets names")
    ap.add_argument("--ckpt", default="last")
    ap.add_argument("--robustness", action="store_true")
    ap.add_argument("--alt-flow", default=None, help="alternative flow dir for the first eval set")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--mamba-impl", default=None)
    ap.add_argument("--clip-len", type=int, default=None,
                    help="inference window for all jobs (default: the run's eval.clip_len). Output tags get "
                         "suffix _w<N>, e.g. xeval_davis16_w4.json, xeval_fbms_w4.json, xeval_davis16_zeroflow_w4.json")
    ap.add_argument("--overlap", type=int, default=None, help="window overlap with --clip-len (default N//4, min 1)")
    args = ap.parse_args()
    sfx = f"_w{args.clip_len}" if args.clip_len else ""
    base_kw = {"clip_len": args.clip_len,
               "overlap": args.overlap if args.overlap is not None else max(1, args.clip_len // 4)} \
        if args.clip_len else {}

    cfg_e = load_config(args.config, args.set)
    sets = {k: v for k, v in cfg_e["eval_sets"].items() if args.sets is None or k in args.sets}
    present = {k: v for k, v in sets.items() if Path(v["root"]).is_dir()}
    for k in set(sets) - set(present):
        print(f"[skip set] {k}: {sets[k]['root']} not found")
    if not present:
        raise SystemExit("no eval set found")
    first = next(iter(present))
    device = torch.device(args.device)

    runs = sorted(p for p in Path(args.runs).iterdir() if (p / f"{args.ckpt}.pt").is_file())
    datasets: dict = {}
    for run in runs:
        ck = torch.load(run / f"{args.ckpt}.pt", map_location="cpu", weights_only=False)
        cfg = ck["cfg"]
        if args.mamba_impl:
            cfg["model"]["mamba_impl"] = args.mamba_impl
        model = build_model(cfg["model"]).to(device)
        model.load_state_dict(ck["model"])
        ec = cfg["eval"]
        amp = ec["amp"] if device.type == "cuda" else None
        size = tuple(cfg["data"]["size"])

        jobs = []   # (tag, set_name, set_cfg, eval kwargs)
        for name, sc in present.items():
            jobs.append((name + sfx, name, sc, dict(base_kw)))
        if args.robustness:
            sc = present[first]
            if not args.clip_len:   # window-length robustness only in the default call
                jobs += [(f"{first}_clip4", first, sc, {"clip_len": 4, "overlap": 1}),
                         (f"{first}_clip16", first, sc, {"clip_len": 16, "overlap": 4})]
            if model.needs_flow:
                jobs.append((f"{first}_zeroflow{sfx}", first, sc, {**base_kw, "zero_flow": True}))
                if args.alt_flow:
                    jobs.append((f"{first}_altflow{sfx}", first, dict(sc, flow_root=args.alt_flow), dict(base_kw)))

        for tag, set_name, sc, kw in jobs:
            out = run / f"xeval_{tag}.json"
            if out.exists() and not args.overwrite:
                print(f"{run.name:<40s} {tag:<18s} exists"); continue
            fr = sc.get("flow_root") if model.needs_flow else None
            if model.needs_flow and not (fr and Path(fr).is_dir()):
                print(f"{run.name:<40s} {tag:<18s} SKIP: needs flow, {fr} missing (compute_flow.py)"); continue
            key = (sc["root"], sc["split"], size, fr)
            if key not in datasets:
                datasets[key] = DavisEvalSequences(sc["root"], sc["split"], size, flow_root=fr)
            ds = datasets[key]
            per_seq, res = evaluate_model(
                model, ds, device, kw.get("clip_len", ec["clip_len"]), kw.get("overlap", ec["overlap"]), amp,
                ec["exclude_first_last"], compute_f=sc.get("metrics", "JF") == "JF",
                group_sep=sc.get("group_sep"), zero_flow=kw.get("zero_flow", False))
            dump_json({"aggregate": res, "set": set_name, "tag": tag, "eval_cfg": {**sc, **kw},
                       "checkpoint": str(run / f"{args.ckpt}.pt"), "epoch": ck.get("epoch"),
                       "per_sequence": strip_per_frame(per_seq)}, out)
            main_metric = res["JF_mean"] if sc.get("metrics", "JF") == "JF" else res["J_mean"]
            extra = f" J_class={res['J_class_mean']:.4f}" if "J_class_mean" in res else ""
            print(f"{run.name:<40s} {tag:<18s} {'JF' if sc.get('metrics','JF')=='JF' else 'J'}={main_metric:.4f}{extra}",
                  flush=True)
        del model
        if device.type == "cuda":
            torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
