#!/usr/bin/env python
"""Qualitative figure from exported masks (evaluate.py --save-png).

Rows = sequences (one frame each), columns = image, ground truth, then one column per method.
  python scripts/make_qualitative.py --root /data/DAVIS --sequences blackswan breakdance camel dog \
      --methods Raster=out/raster Trajectory=out/traj "Dual scan=out/dual" --out fig_qualitative.png
--frame: relative position of the shown frame in each sequence (0..1, default 0.5).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from mavts.data.davis import media_dir, natural_key, read_mask  # noqa: E402


def overlay(img: Image.Image, mask: np.ndarray, color) -> Image.Image:
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    if mask.shape != a.shape[:2]:
        mask = np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).resize(a.shape[1::-1], Image.NEAREST)) > 0
    a[mask] = 0.45 * a[mask] + 0.55 * np.array(color, np.float32)
    return Image.fromarray(a.astype(np.uint8))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--sequences", nargs="+", required=True)
    ap.add_argument("--methods", nargs="+", required=True, help="Label=dir_with_exported_pngs")
    ap.add_argument("--frame", type=float, default=0.5)
    ap.add_argument("--width", type=int, default=320, help="width of one cell in pixels")
    ap.add_argument("--out", default="fig_qualitative.png")
    args = ap.parse_args()

    methods = [m.split("=", 1) for m in args.methods]
    labels = ["Image", "Ground truth"] + [m[0] for m in methods]
    jdir, adir = media_dir(args.root, "JPEGImages"), media_dir(args.root, "Annotations")
    rows = []
    for seq in args.sequences:
        frames = sorted((jdir / seq).glob("*.jpg"), key=natural_key)
        ann = [f for f in frames if (adir / seq / f"{f.stem}.png").is_file()]
        f = ann[min(int(args.frame * len(ann)), len(ann) - 1)]
        img = Image.open(f).convert("RGB")
        cells = [img, overlay(img, read_mask(adir / seq / f"{f.stem}.png"), (40, 200, 60))]
        for _, d in methods:
            p = Path(d) / seq / f"{f.stem}.png"
            if not p.is_file():
                raise FileNotFoundError(f"{p} missing: run evaluate.py --save-png for this method first")
            cells.append(overlay(img, read_mask(p), (230, 50, 50)))
        h = round(args.width * img.height / img.width)
        rows.append([c.resize((args.width, h), Image.BILINEAR) for c in cells])

    pad, top = 4, 22
    W = len(labels) * args.width + (len(labels) + 1) * pad
    H = top + sum(r[0].height + pad for r in rows) + pad
    canvas = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(canvas)
    for j, lab in enumerate(labels):
        draw.text((pad + j * (args.width + pad) + 4, 5), lab, fill="black")
    y = top
    for r in rows:
        for j, c in enumerate(r):
            canvas.paste(c, (pad + j * (args.width + pad), y))
        y += r[0].height + pad
    canvas.save(args.out)
    print(f"saved {args.out}  ({W}x{H}); green = ground truth, red = prediction")


if __name__ == "__main__":
    main()
