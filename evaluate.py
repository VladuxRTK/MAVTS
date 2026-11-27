#!/usr/bin/env python
"""Evaluate a checkpoint on DAVIS 2016 (or any dataset in the same layout).

  python evaluate.py --ckpt runs/mamba_spatiotemporal_s0/last.pt --save-png out/png
  # then, for the paper numbers, run the official DAVIS 2016 toolkit on out/png
"""
from __future__ import annotations

import argparse
from pathlib import Path

import torch

from mavts.data.davis import DavisEvalSequences
from mavts.models.mavts import build_model, param_breakdown
from mavts.utils import dump_json, evaluate_model, flow_root_for, strip_per_frame


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--root", default=None, help="dataset root (default: from checkpoint config)")
    ap.add_argument("--split", default="val")
    ap.add_argument("--sequences", nargs="*", default=None)
    ap.add_argument("--out", default=None, help="json output (default: next to ckpt)")
    ap.add_argument("--save-png", default=None, help="directory for binary 0/255 PNG predictions")
    ap.add_argument("--clip-len", type=int, default=None)
    ap.add_argument("--overlap", type=int, default=None)
    ap.add_argument("--exclude-first-last", action="store_true")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--mamba-impl", default=None, help="override model.mamba_impl (e.g. ref on CPU)")
    ap.add_argument("--flow-root", default=None, help="flow directory for this dataset (trajectory / flow_input)")
    args = ap.parse_args()

    ck = torch.load(args.ckpt, map_location="cpu", weights_only=False)
    cfg = ck["cfg"]
    if args.mamba_impl:
        cfg["model"]["mamba_impl"] = args.mamba_impl
    device = torch.device(args.device)
    model = build_model(cfg["model"]).to(device)
    model.load_state_dict(ck["model"])
    ec = cfg["eval"]
    if args.flow_root:
        cfg["data"]["flow_root"] = args.flow_root
    ds = DavisEvalSequences(args.root or cfg["data"]["root"], args.split, cfg["data"]["size"],
                            sequences=args.sequences, flow_root=flow_root_for(cfg))
    per_seq, res = evaluate_model(model, ds, device, args.clip_len or ec["clip_len"],
                                  args.overlap if args.overlap is not None else ec["overlap"],
                                  ec["amp"] if device.type == "cuda" else None,
                                  args.exclude_first_last or ec["exclude_first_last"],
                                  save_png_dir=args.save_png, verbose=True)
    out = Path(args.out) if args.out else Path(args.ckpt).with_name(f"eval_{Path(args.ckpt).stem}_{args.split}.json")
    dump_json({"aggregate": res, "checkpoint": str(args.ckpt), "epoch": ck.get("epoch"),
               "params": param_breakdown(model), "per_sequence": strip_per_frame(per_seq)}, out)
    print("\n" + "  ".join(f"{k}={v:.4f}" for k, v in res.items() if isinstance(v, float)))
    print(f"saved {out}")


if __name__ == "__main__":
    main()
