from __future__ import annotations

import copy
import json
import os
import random
from contextlib import nullcontext
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
import yaml
from PIL import Image

from .metrics import aggregate, evaluate_sequence


# ------------------------------------------------------------------ config
def _deep_update(d: dict, u: dict) -> dict:
    for k, v in u.items():
        if isinstance(v, dict) and isinstance(d.get(k), dict):
            _deep_update(d[k], v)
        else:
            d[k] = v
    return d


def load_config(path: str | None, overrides: list[str] | None = None) -> dict:
    base_path = Path(__file__).resolve().parent.parent / "configs" / "base.yaml"
    cfg = yaml.safe_load(base_path.read_text())
    if path and Path(path).resolve() != base_path:
        _deep_update(cfg, yaml.safe_load(Path(path).read_text()) or {})
    for ov in overrides or []:
        key, val = ov.split("=", 1)
        node = cfg
        parts = key.split(".")
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = yaml.safe_load(val)
    return cfg


def run_name(cfg: dict) -> str:
    m = cfg["model"]
    name = f"{m['mixer']}_{m['scan']}" + ("_flowin" if m.get("flow_input") else "") \
        + ("_varT" if cfg["train"].get("var_clip") else "") \
        + (f"_{m['backbone']}" if m.get("backbone", "none") != "none" else "")
    return cfg["train"].get("run_name") or f"{name}_s{cfg['train']['seed']}"


def flow_root_for(cfg: dict):
    """data.flow_root if the model needs flow, else None (avoid loading flow for nothing)."""
    m = cfg["model"]
    if m.get("scan") in ("trajectory", "dualtraj") or m.get("flow_input"):
        fr = cfg["data"].get("flow_root")
        if not fr:
            raise ValueError("model.scan=trajectory / model.flow_input need data.flow_root "
                             "(run scripts/compute_flow.py)")
        return fr
    return None


def seed_everything(seed: int):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def amp_context(device: torch.device, dtype: str | None):
    if device.type != "cuda" or not dtype or dtype == "none":
        return nullcontext()
    return torch.autocast("cuda", dtype={"bf16": torch.bfloat16, "fp16": torch.float16}[dtype])


def dump_json(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)


# ------------------------------------------------------------------ inference
@torch.no_grad()
def predict_sequence(model, frames: torch.Tensor, out_hw, device, clip_len=8, overlap=2, amp=None, flow=None):
    """frames: (T,3,h,w) normalised; flow: optional (T,2,h,w) backward flow.
    Returns logits (T,H0,W0) float32 on CPU.

    The video is processed in windows of ``clip_len`` frames; consecutive windows
    overlap by ``overlap`` frames and the overlapping frames are taken from the later
    window only after they had ``overlap`` frames of temporal context."""
    T = frames.shape[0]
    out = torch.empty((T, *out_hw), dtype=torch.float32)
    step = max(clip_len - overlap, 1)
    start = 0
    while True:
        end = min(start + clip_len, T)
        s0 = max(end - clip_len, 0)               # full-length last window
        x = frames[s0:end].unsqueeze(0).to(device, non_blocking=True)
        fl = None if flow is None else flow[s0:end].unsqueeze(0).to(device, non_blocking=True)
        with amp_context(device, amp):
            logit = model(x, fl)[0, :, 0].float()     # (t,h,w)
        logit = F.interpolate(logit[:, None], size=out_hw, mode="bilinear", align_corners=False)[:, 0]
        keep_from = start if start == 0 else start + overlap
        keep_from = max(keep_from, s0)
        out[keep_from:end] = logit[keep_from - s0:].cpu()
        if end >= T:
            break
        start += step
    return out


@torch.no_grad()
def evaluate_model(model, dataset, device, clip_len=8, overlap=2, amp=None, exclude_first_last=False,
                   save_png_dir=None, max_sequences=None, verbose=False, compute_f=True, group_sep=None,
                   zero_flow=False):
    model.eval()
    per_seq = {}
    n = len(dataset) if max_sequences is None else min(max_sequences, len(dataset))
    for i in range(n):
        item = dataset[i]
        gts = item["masks"]
        flow = item.get("flow")
        if zero_flow and flow is not None:
            flow = torch.zeros_like(flow)
        logits = predict_sequence(model, item["frames"], gts.shape[1:], device, clip_len, overlap, amp, flow)
        preds = (logits > 0).numpy()
        per_seq[item["name"]] = evaluate_sequence(preds, gts, item["valid"], exclude_first_last, compute_f=compute_f)
        if save_png_dir:
            d = Path(save_png_dir) / item["name"]
            d.mkdir(parents=True, exist_ok=True)
            for p, fn in zip(preds, item["frame_names"]):
                Image.fromarray(p.astype(np.uint8) * 255).save(d / f"{fn}.png")
        if verbose:
            r = per_seq[item["name"]]
            print(f"  {item['name']:<20s} J={r['J']['mean']:.3f} F={r['F']['mean']:.3f} "
                  f"flicker={r['flicker_err']:.3f}", flush=True)
    return per_seq, aggregate(per_seq, group_sep)


def strip_per_frame(per_seq: dict) -> dict:
    out = copy.deepcopy(per_seq)
    for v in out.values():
        v.pop("J_per_frame", None)
        v.pop("F_per_frame", None)
    return out
