#!/usr/bin/env python
"""Pre-compute optical flow (RAFT, torchvision) for every sequence of a dataset in
DAVIS layout. Writes <out>/<seq>/<frame>.npy = float16 (4,H,W):
[backward t->t-1 (u,v), forward t->t+1 (u,v)] in pixels of the stored size.

  python scripts/compute_flow.py --root /data/DAVIS --out /data/DAVIS/Flow
  # then train with --set data.flow_root=/data/DAVIS/Flow model.scan=trajectory

RAFT-large pretrained weights are downloaded by torchvision on first use. The
time per frame pair is saved in <out>/_timing.json: when reporting FPS for the
trajectory variant, ADD the flow time (benchmark.py --flow-timing <that file>).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def load_raft(name: str, pretrained: bool, device):
    from torchvision.models.optical_flow import Raft_Large_Weights, Raft_Small_Weights, raft_large, raft_small
    if name == "raft_large":
        m = raft_large(weights=Raft_Large_Weights.DEFAULT if pretrained else None)
    else:
        m = raft_small(weights=Raft_Small_Weights.DEFAULT if pretrained else None)
    return m.to(device).eval()


def load_frames(paths, size_hw):
    H, W = size_hw
    arr = [np.asarray(Image.open(p).convert("RGB").resize((W, H), Image.BILINEAR), dtype=np.float32) / 255.0
           for p in paths]
    x = torch.from_numpy(np.stack(arr)).permute(0, 3, 1, 2)
    return x * 2 - 1                                         # RAFT expects [-1, 1]


@torch.no_grad()
def flow_pairs(model, a, b, batch, iters):
    out = []
    for i in range(0, len(a), batch):
        out.append(model(a[i:i + batch], b[i:i + batch], num_flow_updates=iters)[-1].float().cpu())
    return torch.cat(out) if out else torch.zeros(0, 2, *a.shape[-2:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", default=None, help="default: <root>/Flow")
    ap.add_argument("--res", default="480p")
    ap.add_argument("--size", nargs=2, type=int, default=[240, 432], help="H W (multiples of 8)")
    ap.add_argument("--model", default="raft_large", choices=["raft_large", "raft_small"])
    ap.add_argument("--iters", type=int, default=12)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--sequences", nargs="*", default=None, help="default: all folders in JPEGImages[/<res>]")
    ap.add_argument("--no-pretrained", action="store_true", help="random weights (tests only!)")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = ap.parse_args()

    H, W = args.size
    assert H % 8 == 0 and W % 8 == 0 and min(H, W) >= 128, "RAFT needs H, W divisible by 8 and >= 128"
    root = Path(args.root)
    out = Path(args.out) if args.out else root / "Flow"
    device = torch.device(args.device)
    model = load_raft(args.model, not args.no_pretrained, device)
    from mavts.data.davis import media_dir, natural_key
    jdir = media_dir(root, "JPEGImages", args.res)
    seqs = args.sequences or sorted(p.name for p in jdir.iterdir() if p.is_dir())

    n_pairs, t_total = 0, 0.0
    for si, name in enumerate(seqs):
        frames = sorted((jdir / name).glob("*.jpg"), key=natural_key)   # same order as the loader
        d = out / name
        if not args.overwrite and d.is_dir() and len(list(d.glob("*.npy"))) == len(frames):
            print(f"[{si + 1}/{len(seqs)}] {name}: exists, skip"); continue
        d.mkdir(parents=True, exist_ok=True)
        x = load_frames(frames, (H, W)).to(device)
        if device.type == "cuda":
            torch.cuda.synchronize()
        t0 = time.perf_counter()
        bwd = flow_pairs(model, x[1:], x[:-1], args.batch, args.iters)   # t -> t-1, for t >= 1
        fwd = flow_pairs(model, x[:-1], x[1:], args.batch, args.iters)   # t -> t+1, for t <= T-2
        if device.type == "cuda":
            torch.cuda.synchronize()
        dt = time.perf_counter() - t0
        n_pairs += 2 * (len(frames) - 1); t_total += dt
        zero = torch.zeros(1, 2, H, W)
        bwd = torch.cat([zero, bwd]); fwd = torch.cat([fwd, zero])
        for f, b_, f_ in zip(frames, bwd, fwd):
            np.save(d / f"{f.stem}.npy", torch.cat([b_, f_]).numpy().astype(np.float16))
        print(f"[{si + 1}/{len(seqs)}] {name}: {len(frames)} frames, {dt:.1f}s", flush=True)

    if n_pairs:
        timing = {"model": args.model, "iters": args.iters, "size_hw": [H, W], "batch": args.batch,
                  "ms_per_pair": 1000 * t_total / n_pairs,
                  "device": torch.cuda.get_device_name() if device.type == "cuda" else "cpu",
                  "pretrained": not args.no_pretrained}
        (out / "_timing.json").write_text(json.dumps(timing, indent=2))
        print(timing)


if __name__ == "__main__":
    main()
