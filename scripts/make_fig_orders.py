#!/usr/bin/env python
"""Figure of the token serializations on a toy clip (paper, Figure 2).

The orders are computed with the permutation functions used in training (mavts/flow.py), on a clip of T=3 frames
with 4x6 tokens and a 2x2 object that moves two tokens to the right per frame. Each cell shows the position of the
token in the scanned sequence.

    python scripts/make_fig_orders.py --out ../paper/fig_orders.pdf
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mavts.flow import hstack_permutation, trajectory_permutation  # noqa: E402

T, H, W = 3, 4, 6
V = 2                                 # object speed (tokens per frame, to the right)
OBJ_ROWS, OBJ_X0 = (1, 2), 0          # object: rows 1-2, columns x0+V*t .. x0+V*t+1 in frame t
TRACK = (1, 0)                        # tracked object point: row 1, left column of the object


def object_mask():
    m = np.zeros((T, H, W), bool)
    for t in range(T):
        m[t, OBJ_ROWS[0]:OBJ_ROWS[1] + 1, OBJ_X0 + V * t:OBJ_X0 + V * t + 2] = True
    return m


def backward_flow():
    """Backward flow t -> t-1 in token units: -V in x on the object, 0 elsewhere; frame 0 has zero flow."""
    f = np.zeros((1, T, 2, H, W), np.float32)
    m = object_mask()
    for t in range(1, T):
        f[0, t, 0][m[t]] = -float(V)
    return torch.from_numpy(f)


def positions(perm: torch.Tensor) -> np.ndarray:
    """perm[k] = flat token index (t*H*W + y*W + x) at sequence position k  ->  position of every token."""
    perm = perm.reshape(-1).numpy()
    pos = np.empty_like(perm)
    pos[perm] = np.arange(perm.size)
    return pos.reshape(T, H, W)


def orders():
    n = T * H * W
    raster = np.arange(n).reshape(T, H, W)
    spatial = np.tile(np.arange(H * W).reshape(1, H, W), (T, 1, 1))
    tube = positions(trajectory_permutation(None, 1, T, H, W))
    traj = positions(trajectory_permutation(backward_flow(), 1, T, H, W, in_hw=(H, W)))
    hstack = positions(hstack_permutation(1, T, H, W))
    return [("(a) Spatial", spatial, True), ("(b) Raster (spatio-temporal)", raster, False),
            ("(c) Tube", tube, False), ("(d) Trajectory", traj, False),
            ("(e) Horizontal concatenation (STDDNet)", hstack, False)]


def anchors():
    f = backward_flow()
    ys, xs = np.mgrid[0:H, 0:W]
    a = [np.stack([xs, ys], 0).astype(float)]
    for t in range(1, T):
        px = np.clip(np.rint(xs + f[0, t, 0].numpy()), 0, W - 1).astype(int)
        py = np.clip(np.rint(ys + f[0, t, 1].numpy()), 0, H - 1).astype(int)
        a.append(a[-1][:, py, px])
    a = np.stack(a)                                        # T,2,H,W
    return (a[:, 1] * W + a[:, 0]).astype(int)            # anchor raster index


def tracked_cells():
    y, dx = TRACK
    return [(t, y, OBJ_X0 + V * t + dx) for t in range(T)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="fig_orders.pdf")
    args = ap.parse_args()

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, FancyArrowPatch

    plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42, "font.family": "serif", "font.serif": ["DejaVu Serif"], "mathtext.fontset": "cm",
                         "font.size": 8})
    mask = object_mask()
    track = tracked_cells()
    panels = orders()
    anc = anchors()
    panels.append(("(f) Anchors of the trajectory order", anc, None))

    gap = 0.7
    fig, axs = plt.subplots(3, 2, figsize=(6.6, 3.7))
    cmap = plt.get_cmap("Blues")
    for ax, (title, val, per_frame) in zip(axs.reshape(-1), panels):
        is_anchor = per_frame is None
        vmax = (H * W - 1) if (per_frame or is_anchor) else (T * H * W - 1)
        for t in range(T):
            ox = t * (W + gap)
            for y in range(H):
                for x in range(W):
                    v = val[t, y, x]
                    c = cmap(0.08 + 0.55 * v / vmax)
                    ax.add_patch(Rectangle((ox + x, y), 1, 1, facecolor=c, edgecolor="white", lw=0.6))
                    ax.text(ox + x + 0.5, y + 0.52, str(v), ha="center", va="center", fontsize=5.8,
                            color="black")
            # object outline
            ys, xs = np.nonzero(mask[t])
            ax.add_patch(Rectangle((ox + xs.min(), ys.min()), np.ptp(xs) + 1, np.ptp(ys) + 1, fill=False,
                                   edgecolor="#d95f02", lw=1.6))
            ax.text(ox + W / 2, -0.35, f"$t={t}$", ha="center", va="bottom", fontsize=7)
        # tracked object point
        for t, y, x in track:
            ax.add_patch(Rectangle((t * (W + gap) + x + 0.08, y + 0.08), 0.84, 0.84, fill=False,
                                   edgecolor="#b2182b", lw=0.9, ls=(0, (2, 1))))
        if is_anchor:
            # backward flow of the object: each object token points to its source in the previous frame
            for t in range(1, T):
                for y in OBJ_ROWS:
                    for x in (OBJ_X0 + V * t, OBJ_X0 + V * t + 1):
                        a = (t * (W + gap) + x + 0.5, y + 0.82)
                        b = ((t - 1) * (W + gap) + x - V + 0.5, y + 0.82)
                        if y == OBJ_ROWS[1] and x == OBJ_X0 + V * t:
                            ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=6, lw=0.7,
                                                         color="#444444", connectionstyle="arc3,rad=0.35"))
            sub = "anchor = frame-0 position reached by following the backward flow"
        elif per_frame:
            sub = "three sequences, one per frame: no temporal context"
        else:
            p = [val[c] for c in track]
            sub = "tracked point (dashed) at positions " + ", ".join(str(v) for v in p)
            sub += "  (steps " + ", ".join(f"{b - a:+d}" for a, b in zip(p, p[1:])) + ")"
        ax.set_title(title, fontsize=8, loc="left", pad=9)
        ax.text(0, H + 0.25, sub, ha="left", va="top", fontsize=6.5, color="#333333")
        ax.set_xlim(-0.05, T * W + (T - 1) * gap + 0.05)
        ax.set_ylim(H + 1.05, -0.45)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.tight_layout(h_pad=0.6, w_pad=1.2)
    fig.savefig(args.out, bbox_inches="tight")
    if args.out.endswith(".pdf"):
        fig.savefig(args.out[:-4] + ".png", dpi=200, bbox_inches="tight")
    print("->", args.out)


if __name__ == "__main__":
    main()
