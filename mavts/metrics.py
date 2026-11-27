"""DAVIS-style metrics, computed at the ORIGINAL annotation resolution.

J  region similarity (IoU). Both masks empty -> 1 (as in the DAVIS toolkit).
F  boundary F-measure, same algorithm as the official toolkit
   (seg2bmap boundaries, disk dilation with radius ceil(0.008 * image diagonal)).
Statistics per sequence: mean, recall (fraction of frames > 0.5), decay.

Temporal metrics (both reported, see paper discussion):
  flicker_err  mean_t | TF(P_t, P_t-1) - TF(G_t, G_t-1) |,  TF(A,B) = |A xor B| / |A or B|.
               0 = the prediction changes exactly as much as the ground truth. LOWER is better.
               A constant prediction does NOT score well unless the object is static.
  T_self       mean_t IoU(P_t, P_t-1): self-consistency of the prediction only. This is what
               the old paper called "T". It is trivially ~1 for a constant / empty output,
               so it must never be reported alone.

The official DAVIS toolkit should still be run on the exported PNGs for the final
paper numbers (evaluate.py --save-png); these functions are for development and
are written to match it.
"""
from __future__ import annotations

import math

import numpy as np

try:
    import cv2

    def _dilate(b: np.ndarray, r: int) -> np.ndarray:
        return cv2.dilate(b.astype(np.uint8), _disk(r)) > 0
except Exception:  # pragma: no cover
    cv2 = None
    from scipy.ndimage import binary_dilation

    def _dilate(b: np.ndarray, r: int) -> np.ndarray:
        return binary_dilation(b, structure=_disk(r).astype(bool))


def _disk(r: int) -> np.ndarray:
    """Same footprint as skimage.morphology.disk(r)."""
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return (x * x + y * y <= r * r).astype(np.uint8)


def db_eval_iou(pred: np.ndarray, gt: np.ndarray) -> float:
    pred, gt = pred.astype(bool), gt.astype(bool)
    union = np.logical_or(pred, gt).sum()
    if union == 0:
        return 1.0
    return float(np.logical_and(pred, gt).sum() / union)


def seg2bmap(seg: np.ndarray) -> np.ndarray:
    seg = seg.astype(bool)
    e = np.zeros_like(seg); s = np.zeros_like(seg); se = np.zeros_like(seg)
    e[:, :-1] = seg[:, 1:]
    s[:-1, :] = seg[1:, :]
    se[:-1, :-1] = seg[1:, 1:]
    b = seg ^ e | seg ^ s | seg ^ se
    b[-1, :] = seg[-1, :] ^ e[-1, :]
    b[:, -1] = seg[:, -1] ^ s[:, -1]
    b[-1, -1] = 0
    return b


def db_eval_boundary(pred: np.ndarray, gt: np.ndarray, bound_th: float = 0.008) -> float:
    bound_pix = bound_th if bound_th >= 1 else int(math.ceil(bound_th * np.linalg.norm(pred.shape)))
    fg_b, gt_b = seg2bmap(pred), seg2bmap(gt)
    fg_dil, gt_dil = _dilate(fg_b, bound_pix), _dilate(gt_b, bound_pix)
    n_fg, n_gt = fg_b.sum(), gt_b.sum()
    if n_fg == 0 and n_gt > 0:
        precision, recall = 1.0, 0.0
    elif n_fg > 0 and n_gt == 0:
        precision, recall = 0.0, 1.0
    elif n_fg == 0 and n_gt == 0:
        precision, recall = 1.0, 1.0
    else:
        precision = float(np.logical_and(fg_b, gt_dil).sum() / n_fg)
        recall = float(np.logical_and(gt_b, fg_dil).sum() / n_gt)
    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)


def _tf(a: np.ndarray, b: np.ndarray) -> float:
    u = np.logical_or(a, b).sum()
    return 0.0 if u == 0 else float(np.logical_xor(a, b).sum() / u)


def db_statistics(per_frame: np.ndarray) -> dict:
    x = np.asarray(per_frame, dtype=np.float64)
    if x.size == 0 or not np.isfinite(x).any():
        return {"mean": float("nan"), "recall": float("nan"), "decay": float("nan")}
    n_bins = 4
    ids = np.round(np.linspace(1, len(x), n_bins + 1) + 1e-10) - 1
    ids = ids.astype(np.uint8 if len(x) < 256 else np.int64)
    bins = [x[ids[i]:ids[i + 1] + 1] for i in range(n_bins)]
    with np.errstate(invalid="ignore"):
        decay = float(np.nanmean(bins[0]) - np.nanmean(bins[3]))
    return {"mean": float(np.mean(x)), "recall": float(np.mean(x > 0.5)), "decay": decay}


def evaluate_sequence(preds: np.ndarray, gts: np.ndarray, valid: np.ndarray | None = None,
                      exclude_first_last: bool = False, bound_th: float = 0.008, compute_f: bool = True) -> dict:
    """preds, gts: (T,H,W) bool at original resolution."""
    T = len(preds)
    idx = np.arange(T)
    if valid is not None:
        idx = idx[np.asarray(valid, bool)]
    if exclude_first_last and T > 2:
        idx = idx[(idx > 0) & (idx < T - 1)]
    J = np.array([db_eval_iou(preds[i], gts[i]) for i in idx])
    Fm = np.array([db_eval_boundary(preds[i], gts[i], bound_th) for i in idx]) if compute_f \
        else np.full(len(idx), np.nan)

    # consecutive ANNOTATED frames (= adjacent frames for densely annotated data like DAVIS)
    ann = np.arange(T) if valid is None else np.flatnonzero(np.asarray(valid, bool))
    pairs = list(zip(ann[1:], ann[:-1]))
    flick = np.array([abs(_tf(preds[i], preds[j]) - _tf(gts[i], gts[j])) for i, j in pairs])
    tself = np.array([db_eval_iou(preds[i], preds[j]) for i, j in pairs])
    return {
        "J": db_statistics(J), "F": db_statistics(Fm),
        "flicker_err": float(flick.mean()) if len(flick) else float("nan"),
        "T_self": float(tself.mean()) if len(tself) else float("nan"),
        "n_frames": int(len(idx)),
        "J_per_frame": J.tolist(), "F_per_frame": Fm.tolist(),
    }


def aggregate(per_seq: dict, group_sep: str | None = None) -> dict:
    """Sequence-averaged statistics (DAVIS convention) + frame-averaged J/F.
    group_sep (e.g. '__'): sequences named '<class><sep><video>' also get a class-averaged
    J (YouTube-Objects protocol: mean over sequences of a class, then over classes)."""
    keys = [k for k in per_seq if per_seq[k]["n_frames"] > 0]
    out = {}
    for m in ("J", "F"):
        for s in ("mean", "recall", "decay"):
            vals = np.array([per_seq[k][m][s] for k in keys], dtype=np.float64)
            out[f"{m}_{s}"] = float(np.nanmean(vals)) if np.isfinite(vals).any() else float("nan")
        allf = np.concatenate([per_seq[k][f"{m}_per_frame"] for k in keys])
        out[f"{m}_frame_mean"] = float(np.nanmean(allf)) if np.isfinite(allf).any() else float("nan")
    out["JF_mean"] = (out["J_mean"] + out["F_mean"]) / 2
    out["flicker_err"] = float(np.nanmean([per_seq[k]["flicker_err"] for k in keys]))
    out["T_self"] = float(np.nanmean([per_seq[k]["T_self"] for k in keys]))
    out["n_sequences"] = len(keys)
    if group_sep:
        groups: dict = {}
        for k in keys:
            groups.setdefault(k.split(group_sep, 1)[0] if group_sep in k else k, []).append(per_seq[k]["J"]["mean"])
        out["J_per_class"] = {g: float(np.mean(v)) for g, v in sorted(groups.items())}
        out["J_class_mean"] = float(np.mean(list(out["J_per_class"].values())))
    return out
