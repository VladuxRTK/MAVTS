"""Optical-flow utilities: storage format, resizing, composition, and the
trajectory scan permutation used by ``model.scan = trajectory | tube``.

Storage (written by scripts/compute_flow.py):
    <flow_root>/<seq>/<frame>.npy   float16 array (4, h, w)
        [0:2] backward flow  t -> t-1   (u, v)   zeros for the first frame
        [2:4] forward  flow  t -> t+1   (u, v)   zeros for the last frame
    Units: pixels of the stored resolution (h, w). A flow vector f at pixel p of
    frame t means "the content at p is found at p + f in the other frame".
"""
from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
import torch
import torch.nn.functional as F


# ----------------------------------------------------------------- numpy side
def load_flow(path) -> np.ndarray:
    return np.load(path).astype(np.float32)


def resize_flow(flow: np.ndarray, size_hw) -> np.ndarray:
    """flow (2,h,w) -> (2,H,W), vectors rescaled to the new pixel units."""
    h, w = flow.shape[1:]
    H, W = size_hw
    if (h, w) == (H, W):
        return flow.copy()
    u = cv2.resize(flow[0], (W, H), interpolation=cv2.INTER_LINEAR) * (W / w)
    v = cv2.resize(flow[1], (W, H), interpolation=cv2.INTER_LINEAR) * (H / h)
    return np.stack([u, v])


def warp_field(field: np.ndarray, flow: np.ndarray) -> np.ndarray:
    """Sample ``field`` (C,h,w) at p + flow(p) (bilinear, border replicate)."""
    h, w = flow.shape[1:]
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    mx, my = gx + flow[0], gy + flow[1]
    return np.stack([cv2.remap(c.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                     for c in field])


def chain_flows(steps: list[np.ndarray]) -> np.ndarray:
    """Compose per-step flows [f(a->a1), f(a1->a2), ...] into f(a->a_n)."""
    total = steps[0].copy()
    for f in steps[1:]:
        total = total + warp_field(f, total)
    return total


def clip_backward_flow(flow_files: list[Path | None], ids: list[int], hw) -> np.ndarray:
    """For a clip with original frame indices ``ids`` (any stride, possibly reversed),
    return (T,2,h,w) where element k is the flow from frame ids[k] to ids[k-1]
    (element 0 is zero). Gaps larger than one frame are bridged by composition."""
    cache: dict[int, np.ndarray] = {}

    def get(i):
        if i not in cache:
            cache[i] = load_flow(flow_files[i])
        return cache[i]

    h, w = hw
    out = [np.zeros((2, h, w), np.float32)]
    for k in range(1, len(ids)):
        a, b = ids[k], ids[k - 1]
        if a == b:
            out.append(np.zeros((2, h, w), np.float32))
            continue
        step = -1 if b < a else 1
        sl = slice(0, 2) if step == -1 else slice(2, 4)
        out.append(chain_flows([get(i)[sl] for i in range(a, b, step)]))
    return np.stack(out)


# ----------------------------------------------------------------- torch side
@torch.no_grad()
def trajectory_permutation(flow: torch.Tensor | None, B: int, T: int, h: int, w: int,
                           in_hw=None, device=None) -> torch.Tensor:
    """Permutation of the T*h*w tokens of a clip (t-major flat index t*h*w + y*w + x)
    that groups tokens lying on the same motion trajectory.

    Each token of frame t gets an *anchor* = its position in frame 0, found by
    following the backward flow t -> t-1 -> ... -> 0 (nearest sampling of the
    previous frame's anchor map). Tokens are sorted by (anchor raster index, t, own
    raster index). Every token appears exactly once, so this is a valid permutation
    for any flow (occlusions/disocclusions just attach to a neighbouring anchor).

    flow: (B,T,2,H,W) backward flow in input-pixel units, or None for the 'tube'
    order (zero motion: same pixel over time, then the next pixel).
    Returns LongTensor (B, T*h*w)."""
    device = device or (flow.device if flow is not None else "cpu")
    ys, xs = torch.meshgrid(torch.arange(h, device=device), torch.arange(w, device=device), indexing="ij")
    own = (ys * w + xs).reshape(-1)                                      # (hw,)
    if flow is None:
        anchors = own.expand(B, T, -1)
    else:
        H, W = in_hw
        f = F.adaptive_avg_pool2d(flow.flatten(0, 1).float(), (h, w)).reshape(B, T, 2, h, w)
        f = torch.stack([f[:, :, 0] * (w / W), f[:, :, 1] * (h / H)], 2)  # token units
        ax = xs.float().expand(B, h, w)
        ay = ys.float().expand(B, h, w)
        out = [torch.stack([ax, ay], 1)]
        for t in range(1, T):
            px = xs.float() + f[:, t, 0]
            py = ys.float() + f[:, t, 1]
            grid = torch.stack([2 * px / max(w - 1, 1) - 1, 2 * py / max(h - 1, 1) - 1], -1)
            prev = F.grid_sample(out[-1], grid, mode="nearest", padding_mode="border", align_corners=True)
            out.append(prev)
        A = torch.stack(out, 1)                                            # (B,T,2,h,w)
        axr = A[:, :, 0].round().clamp(0, w - 1).long()
        ayr = A[:, :, 1].round().clamp(0, h - 1).long()
        anchors = (ayr * w + axr).reshape(B, T, h * w)
    hw = h * w
    t_idx = torch.arange(T, device=device).view(1, T, 1)
    key = (anchors * T + t_idx) * hw + own.view(1, 1, hw)                 # unique per token
    return key.reshape(B, T * hw).argsort(dim=1)


@torch.no_grad()
def hstack_permutation(B: int, T: int, h: int, w: int, device=None) -> torch.Tensor:
    """Order of STDDNet (Chen et al., ICCV 2025): the frames are concatenated horizontally into an
    h x (T*w) map that is raster-scanned, i.e. tokens sorted by (row, frame, column). The same
    location in consecutive frames is w positions apart; no motion is used.
    Returns LongTensor (B, T*h*w) of indices into the t-major flat order."""
    t, y, x = torch.meshgrid(torch.arange(T, device=device), torch.arange(h, device=device),
                             torch.arange(w, device=device), indexing="ij")
    key = (y * T + t) * w + x
    return key.reshape(1, -1).argsort(dim=1).expand(B, -1)
