#!/usr/bin/env python
"""Parameters, FLOPs-free speed and memory benchmark. Every number in the paper's
efficiency table must come from this script (run on the GPU named in the paper).

  python benchmark.py --set model.mixer=mamba --clip-len 8 --out bench/mamba.json
  python benchmark.py --ckpt runs/mamba_spatiotemporal_s0/last.pt
"""
from __future__ import annotations

import argparse
import json
import platform
import time

import torch

from mavts.models.mavts import build_model, param_breakdown
from mavts.utils import amp_context, dump_json, load_config


def count_macs(model, x, fl) -> float:
    """Multiply-accumulate operations of one forward pass, counted with hooks.
    Conv / Linear layers: exact. Mamba layers are counted analytically per token (their CUDA kernels do
    not go through nn.Module calls): in_proj d*2E, depth-wise conv E*k, x_proj E*(r+2n), dt_proj r*E,
    selective scan ~3*E*n (state decay, input injection, read-out), out_proj E*d, with E = expand*d.
    Window attention: 2 * tokens * window * dim for the two matrix products. Normalisation, activations,
    interpolation and the permutation gather/scatter are not counted (standard practice)."""
    import torch.nn as nn
    from mavts.models.mavts import SeqWindowAttentionMixer, WindowAttentionMixer
    total = [0.0]
    hooks = []

    def conv_hook(m, inp, out):
        k = 1
        for v in m.kernel_size:
            k *= v
        total[0] += out.numel() / m.out_channels * m.out_channels * (m.in_channels // m.groups) * k

    def lin_hook(m, inp, out):
        total[0] += out.numel() / m.out_features * m.out_features * m.in_features

    def mamba_hook(m, inp, out):
        Bn, L, d = inp[0].shape
        E, n, k = m.A_log.shape[0], m.A_log.shape[1], m.conv1d.kernel_size[0]
        sel = (E * (m.dt_proj.in_features + 2 * n) + m.dt_proj.in_features * E) if hasattr(m, "x_proj") else 0
        total[0] += Bn * L * (d * 2 * E + E * k + sel + 3 * E * n + E * d)   # sel = 0 for MambaLTI

    def attn_hook(m, inp, out):
        tok = inp[0]
        n_tok = tok.numel() / tok.shape[-1]
        win = (m.w * m.w * (tok.shape[1] if getattr(m, "scan", "") == "spatiotemporal" else 1)
               if isinstance(m, WindowAttentionMixer) else m.w)
        total[0] += 2 * n_tok * win * tok.shape[-1]

    mamba_children = set()
    for mod in model.modules():
        if type(mod).__name__ in ("Mamba", "MambaRef", "MambaLTI"):
            hooks.append(mod.register_forward_hook(mamba_hook))
            mamba_children.update(id(c) for c in mod.modules() if c is not mod)
    for mod in model.modules():
        if id(mod) in mamba_children:
            continue
        if isinstance(mod, (nn.Conv1d, nn.Conv2d, nn.Conv3d)):
            hooks.append(mod.register_forward_hook(conv_hook))
        elif isinstance(mod, nn.Linear):
            hooks.append(mod.register_forward_hook(lin_hook))
        elif isinstance(mod, (WindowAttentionMixer, SeqWindowAttentionMixer)):
            hooks.append(mod.register_forward_hook(attn_hook))
    with torch.no_grad():
        model(x, fl)
    for h in hooks:
        h.remove()
    return total[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/base.yaml")
    ap.add_argument("--set", nargs="*", default=[])
    ap.add_argument("--ckpt", default=None, help="take the model config from a checkpoint")
    ap.add_argument("--clip-len", type=int, default=8)
    ap.add_argument("--batch", type=int, default=1)
    ap.add_argument("--warmup", type=int, default=10)
    ap.add_argument("--iters", type=int, default=50)
    ap.add_argument("--amp", default="bf16")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--out", default=None)
    ap.add_argument("--flow-timing", default=None,
                    help="_timing.json from compute_flow.py; its per-pair time is added for flow-based variants")
    args = ap.parse_args()

    cfg = torch.load(args.ckpt, map_location="cpu", weights_only=False)["cfg"] if args.ckpt \
        else load_config(args.config, args.set)
    device = torch.device(args.device)
    model = build_model(cfg["model"]).to(device).eval()
    H, W = cfg["data"]["size"]
    x = torch.randn(args.batch, args.clip_len, 3, H, W, device=device)
    fl = torch.randn(args.batch, args.clip_len, 2, H, W, device=device) * 3 if model.needs_flow else None

    pb = param_breakdown(model)
    pb["mixers_per_stage"] = [sum(p.numel() for p in m.parameters()) for m in model.mixers]

    macs = count_macs(model, x.float(), fl)
    amp = args.amp if device.type == "cuda" else None
    with torch.no_grad():
        for _ in range(args.warmup):
            with amp_context(device, amp):
                model(x, fl)
        if device.type == "cuda":
            torch.cuda.synchronize(); torch.cuda.reset_peak_memory_stats()
        t0 = time.perf_counter()
        for _ in range(args.iters):
            with amp_context(device, amp):
                model(x, fl)
        if device.type == "cuda":
            torch.cuda.synchronize()
        dt = time.perf_counter() - t0
    frames = args.iters * args.batch * args.clip_len
    res = {
        "mixer": cfg["model"]["mixer"], "scan": cfg["model"]["scan"], "input_hw": [H, W],
        "clip_len": args.clip_len, "batch": args.batch, "amp": amp,
        "fps": frames / dt, "ms_per_frame": 1000 * dt / frames,
        "peak_mem_MB": torch.cuda.max_memory_allocated() / 2 ** 20 if device.type == "cuda" else None,
        "params": pb,
        "GMACs_per_frame": macs / (args.batch * args.clip_len) / 1e9,   # segmentation network only (no flow network)
        "device": torch.cuda.get_device_name() if device.type == "cuda" else platform.processor(),
        "torch": torch.__version__,
        "needs_flow": model.needs_flow,
        "flow_input": bool(cfg["model"].get("flow_input", False)),
    }
    if model.needs_flow:
        if args.flow_timing:
            ft = json.loads(open(args.flow_timing).read())
            ms = res["ms_per_frame"] + ft["ms_per_pair"]      # one backward flow per frame at inference
            res.update({"flow_ms_per_frame": ft["ms_per_pair"], "flow_model": ft["model"],
                        "ms_per_frame_incl_flow": ms, "fps_incl_flow": 1000 / ms})
        else:
            print("WARNING: flow-based variant -- FPS EXCLUDES optical flow. Pass --flow-timing.")
    for k, v in res.items():
        print(f"{k:>12}: {v}")
    if args.out:
        dump_json(res, args.out)


if __name__ == "__main__":
    main()
