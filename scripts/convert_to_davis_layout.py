#!/usr/bin/env python
"""Convert a natural-video VOS dataset (FBMS-59, YouTube-Objects, SegTrack-v2, ...)
to the DAVIS layout used by this repo.

Input (one folder per video; masks may be sparse):
    <frames>/<video>/<frame>.{jpg,png,bmp,...}
    masks either in a parallel tree      --masks <root>/<video>/<mask files>
    or inside each video folder          --masks-inside GroundTruth
    --nested: <frames>/<class>/<video>/  -> video name "<class>__<video>"
              (YouTube-Objects: per-class J is computed from this prefix)
Output:
    <out>/JPEGImages/<video>/00000.jpg ...   (natural temporal order, zero-padded; symlinks for .jpg;
                                              _names.txt maps new names to the original files)
    <out>/Annotations/<video>/00000.png ...  (binary 0/255)
    <out>/ImageSets/<split>.txt
    <out>/_preview/*.jpg                     (--preview N overlays: CHECK THEM by eye)

Masks are matched to frames by stem (+ --mask-suffix); if that fails, by the last
integer in the file name (handles different zero padding, e.g. FBMS).
Foreground:
    --mask-mode nonzero    pixel != 0                       (binary or label masks)
    --mask-mode threshold  pixel > --threshold              (anti-aliased 0/255 masks)
    --mask-mode border_bg  pixel != dominant border colour  (masks whose background is
                           not 0, e.g. white or grey background)
Multi-object masks become the union of all objects (standard binary UVOS protocol).
Many UVOS repositories distribute already-converted binary versions of these
datasets; whichever source you use, cite it and look at the previews.

Examples (check your actual folder names first):
  python scripts/convert_to_davis_layout.py --frames FBMS/Testset --masks-inside GroundTruth \\
      --mask-suffix _gt --mask-mode border_bg --out /data/FBMS --split test --preview 20
  python scripts/convert_to_davis_layout.py --frames SegTrackv2/JPEGImages --masks SegTrackv2/GroundTruth \\
      --out /data/SegTrackv2 --split test --preview 20          # object sub-folders are merged
  python scripts/convert_to_davis_layout.py --frames YTO/frames --masks YTO/masks --nested \\
      --out /data/YTO --split test --preview 20
"""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

import numpy as np
from PIL import Image

IMG_EXT = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".pgm", ".ppm"}
MASK_PRIORITY = {".png": 0, ".ppm": 1, ".bmp": 2, ".tif": 2, ".tiff": 2, ".jpg": 3, ".jpeg": 3, ".pgm": 4}


def natural_key(p: Path):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p.stem)]


def _num(stem: str):
    m = re.findall(r"\d+", stem)
    return int(m[-1]) if m else None


def binarize(path: Path, mode: str, thr: int, fg_values=None) -> np.ndarray:
    a = np.asarray(Image.open(path))
    if fg_values is not None:                     # explicit label values of the moving objects
        g = a if a.ndim == 2 else a[..., 0]
        return np.isin(g, fg_values)
    if mode == "border_bg":
        px = a.reshape(-1, a.shape[-1]) if a.ndim == 3 else a.reshape(-1, 1)
        border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]).reshape(-1, px.shape[1])
        vals, cnt = np.unique(border, axis=0, return_counts=True)
        bg = vals[cnt.argmax()]
        fg = np.any(a.reshape(*a.shape[:2], -1) != bg.reshape(1, 1, -1), axis=-1)
        return fg
    if a.ndim == 3:
        a = a.max(axis=2)
    return a > (thr if mode == "threshold" else 0)


def list_videos(frames_root: Path, nested: bool, skip: str | None):
    out = []
    dirs = sorted(p for p in frames_root.iterdir() if p.is_dir())
    for d in dirs:
        if nested:
            out += [(f"{d.name}__{v.name}", v, d.name) for v in sorted(p for p in d.iterdir() if p.is_dir())
                    if v.name != skip]
        else:
            out.append((d.name, d, None))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--masks", help="parallel mask tree root (same video folder names / nesting)")
    g.add_argument("--masks-inside", help="mask sub-folder inside each video folder (e.g. GroundTruth)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--nested", action="store_true", help="frames/<class>/<video>/")
    ap.add_argument("--mask-suffix", default="", help="mask stem = frame stem + suffix (e.g. _gt)")
    ap.add_argument("--mask-mode", default="nonzero", choices=["nonzero", "threshold", "border_bg"])
    ap.add_argument("--threshold", type=int, default=127)
    ap.add_argument("--copy", action="store_true", help="copy .jpg frames instead of symlinking")
    ap.add_argument("--preview", type=int, default=0,
                    help="write up to N overlay images to <out>/_preview, one per video (use >= number of videos)")
    ap.add_argument("--fg-values", nargs="*", default=[], metavar="VIDEO=V1,V2",
                    help="explicit foreground label values for a video (grey-level label maps), overriding "
                         "--mask-mode for it. FBMS marple2: the ground truth labels the arch (51), the hedge seen "
                         "through it (0) and the yard (77) as separate background regions (parallax), so "
                         "border_bg cannot find the background; the moving objects are 255 and 26: "
                         "--fg-values marple2=26,255")
    ap.add_argument("--exclude", nargs="*", default=["PROB"],
                    help="ignore mask files whose name contains one of these strings (FBMS soft labels)")
    args = ap.parse_args()

    fr, out = Path(args.frames), Path(args.out)
    fg_values = {k: [int(v) for v in vals.split(",")] for k, vals in (x.split("=", 1) for x in args.fg_values)}
    videos = list_videos(fr, args.nested, args.masks_inside)
    if not videos:
        raise SystemExit(f"no video folders in {fr}")
    (out / "ImageSets").mkdir(parents=True, exist_ok=True)
    names, n_f, n_m, previews, previewed = [], 0, 0, [], set()
    for name, vdir, cls in videos:
        if args.masks_inside:
            mdir = vdir / args.masks_inside
        else:
            mdir = Path(args.masks) / (cls if cls else "") / vdir.name
        # Masks may sit directly in mdir or, for multi-object datasets (SegTrack v2: GroundTruth/<video>/1/,
        # 2/, ...), in one sub-folder per object; each source is matched separately and the masks of one
        # frame are merged (union) -- the standard binary UVOS protocol.
        sources = [mdir] + (sorted(d for d in mdir.iterdir() if d.is_dir()) if mdir.is_dir() else [])
        lookups = []
        for src in sources:
            masks = [p for p in src.glob("*") if p.is_file() and p.suffix.lower() in IMG_EXT
                     and not any(x in p.name for x in args.exclude)]
            if not masks:
                continue
            # Several files can describe the same frame (FBMS: <f>_gt.ppm = label map, <f>_gt.pgm = only the
            # ambiguous boundary pixels, <f>PROB_gt.ppm = soft labels). Prefer colour label maps over grey ones.
            masks.sort(key=lambda p: (MASK_PRIORITY.get(p.suffix.lower(), 9), p.name))
            by_stem, by_num = {}, {}
            for p in masks:
                by_stem.setdefault(p.stem, p)
                k = _num(p.stem[: len(p.stem) - len(args.mask_suffix)] if args.mask_suffix and
                         p.stem.endswith(args.mask_suffix) else p.stem)
                if k is not None:
                    by_num.setdefault(k, p)
            lookups.append((by_stem, by_num))
        if len(lookups) > 1:
            print(f"  {name}: {len(lookups)} mask sources (objects) merged")
        # natural order (frame_2 before frame_10), renamed to zero-padded indices so that
        # every tool sorting file names gets the temporal order right
        frames = sorted((p for p in vdir.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXT), key=natural_key)
        if not frames:
            continue
        jdir = out / "JPEGImages" / name
        adir = out / "Annotations" / name
        jdir.mkdir(parents=True, exist_ok=True); adir.mkdir(parents=True, exist_ok=True)
        name_map = []
        for idx, f in enumerate(frames):
            new = f"{idx:05d}"
            name_map.append(f"{new} {f.name}")
            dst = jdir / f"{new}.jpg"
            if not dst.exists():
                if f.suffix.lower() in (".jpg", ".jpeg") and not args.copy:
                    os.symlink(f.resolve(), dst)
                else:
                    Image.open(f).convert("RGB").save(dst, quality=95)
            n_f += 1
            mps = [m for bs, bn in lookups for m in [bs.get(f.stem + args.mask_suffix) or bn.get(_num(f.stem))]
                   if m is not None]
            if not mps:
                continue
            mp = mps[0]
            fv = fg_values.get(name)
            fg = binarize(mp, args.mask_mode, args.threshold, fv)
            for extra in mps[1:]:
                e = binarize(extra, args.mask_mode, args.threshold, fv)
                if e.shape == fg.shape:
                    fg = fg | e
            Image.fromarray(fg.astype(np.uint8) * 255).save(adir / f"{new}.png")
            n_m += 1
            if len(previews) < args.preview and name not in previewed:
                previewed.add(name)
                previews.append((dst, fg, f"{name}_{f.stem}__{mp.name}"))
        (jdir / "_names.txt").write_text("\n".join(name_map) + "\n")   # new name -> original file
        names.append(name)
    split_file = out / "ImageSets" / f"{args.split}.txt"
    old = split_file.read_text().split() if split_file.exists() else []
    split_file.write_text("\n".join(dict.fromkeys(old + names)) + "\n")

    if previews:
        pdir = out / "_preview"; pdir.mkdir(exist_ok=True)
        for img_p, fg, tag in previews:
            img = np.asarray(Image.open(img_p).convert("RGB")).astype(np.float32)
            if fg.shape != img.shape[:2]:
                fg = np.asarray(Image.fromarray(fg.astype(np.uint8) * 255).resize(img.shape[1::-1])) > 0
            img[fg] = 0.5 * img[fg] + 0.5 * np.array([255, 0, 0])
            Image.fromarray(img.astype(np.uint8)).save(pdir / f"{tag}.jpg")
    print(f"{len(names)} videos, {n_f} frames, {n_m} masks -> {out}  (split '{args.split}')")
    if n_m == 0:
        print("WARNING: no masks matched -- check --masks/--masks-inside and --mask-suffix")
    if previews:
        print(f"look at {out / '_preview'} : red = foreground. Wrong polarity -> try another --mask-mode")


if __name__ == "__main__":
    main()
