#!/usr/bin/env python
"""Find the frames and the pixel masks of YouTube-Objects in a downloaded archive, whatever its layout,
and link them into the layout that convert_to_davis_layout.py --nested expects:

    <out>/frames/<class>/<video>/   -> symlink to the folder with the frames of one video (shot)
    <out>/masks/<class>/<video>/    -> symlink to the folder with its masks (every 10th frame)

A video is found wherever a folder of mask images has a "twin" folder of frames: the same path with one
component renamed, e.g. .../labels <-> .../images, Annotations/... <-> JPEGImages/..., GroundTruth <-> frames.
The class is the path component that names one of the 10 YouTube-Objects classes.

    python scripts/prepare_yto.py --src ~/downloads/youtube_masks --out /data/YTO_src --dry-run
    python scripts/prepare_yto.py --src ~/downloads/youtube_masks --out /data/YTO_src

Prints one line per video (frames / masks) and warns when a video has (almost) only annotated frames:
the models need the full frame sequence, not only every 10th frame.
"""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

CLASSES = ["aeroplane", "bird", "boat", "car", "cat", "cow", "dog", "horse", "motorbike", "train"]
IMG_EXT = {".jpg", ".jpeg", ".png", ".bmp", ".ppm", ".pgm"}
MASK_NAMES = ["labels", "label", "gt", "groundtruth", "ground_truth", "annotations", "masks", "mask", "segmentations"]
FRAME_NAMES = ["images", "image", "frames", "jpegimages", "imgs", "img", "rgb"]
SKIP_IN_NAME = {"data", "shots", "shot", "480p", "youtube_masks", "youtube-objects", "youtubeobjects", "yto"}


def n_images(d: Path) -> int:
    try:
        return sum(1 for p in d.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXT)
    except OSError:
        return 0


def twin(src: Path, mask_dir: Path) -> Path | None:
    """The frame folder that mirrors mask_dir: one path component renamed from a mask name to a frame name."""
    parts = list(mask_dir.relative_to(src).parts)
    for i, c in enumerate(parts):
        if c.lower() not in MASK_NAMES:
            continue
        parent = src.joinpath(*parts[:i])
        if not parent.is_dir():
            continue
        for sib in parent.iterdir():
            if sib.is_dir() and sib.name.lower() in FRAME_NAMES:
                cand = sib.joinpath(*parts[i + 1:])
                if cand.is_dir() and n_images(cand):
                    return cand
    return None


def names_for(src: Path, mask_dir: Path) -> tuple[str, str]:
    parts = [p for p in mask_dir.relative_to(src).parts]
    cls = next((p.lower() for p in parts if p.lower() in CLASSES), None)
    if cls is None:                       # e.g. "aeroplane_0001" or class only in a parent folder name
        cls = next((c for c in CLASSES for p in parts if p.lower().startswith(c)), parts[0].lower())
    rest = [p for p in parts if p.lower() not in CLASSES and p.lower() not in MASK_NAMES
            and p.lower() not in SKIP_IN_NAME]
    video = "_".join(rest) or "0"
    return cls, re.sub(r"[^A-Za-z0-9_.-]", "_", video)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, help="extracted download (any layout)")
    ap.add_argument("--out", required=True, help="staging folder for the symlink trees")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    src, out = Path(args.src).expanduser().resolve(), Path(args.out)

    pairs, unmatched = [], []
    for d, dirs, files in os.walk(src, followlinks=True):
        d = Path(d)
        if not any(c.lower() in MASK_NAMES for c in d.relative_to(src).parts):
            continue
        if not n_images(d) or any((d / x).is_dir() and n_images(d / x) for x in dirs):
            continue                      # masks sit deeper
        f = twin(src, d)
        (pairs if f else unmatched).append((f, d))

    if not pairs:
        raise SystemExit("no (frames, masks) folder pairs found -- send the output of: "
                         f"find {src} -maxdepth 6 -type d | head -60")
    seen, sparse = {}, 0
    print(f"{'class':<10} {'video':<28} {'frames':>7} {'masks':>6}")
    for f, m in sorted(pairs, key=lambda x: str(x[1])):
        cls, vid = names_for(src, m)
        key = (cls, vid)
        if key in seen:
            seen[key] += 1
            vid = f"{vid}_{seen[key]}"
        else:
            seen[key] = 0
        nf, nm = n_images(f), n_images(m)
        flag = ""
        if nf < 3 * nm:
            flag, sparse = "  <-- only annotated frames?", sparse + 1
        print(f"{cls:<10} {vid:<28} {nf:>7} {nm:>6}{flag}")
        if not args.dry_run:
            for kind, target in (("frames", f), ("masks", m)):
                link = out / kind / cls / vid
                link.parent.mkdir(parents=True, exist_ok=True)
                if link.is_symlink() or link.exists():
                    link.unlink()
                link.symlink_to(target, target_is_directory=True)
    classes = sorted({c for c, _ in seen})
    print(f"\n{len(pairs)} videos in {len(classes)} classes: {', '.join(classes)}")
    for f, m in unmatched[:10]:
        print(f"  no frame folder found for masks in {m}")
    if sparse:
        print(f"WARNING: {sparse} videos have fewer than 3 frames per mask: the full frame sequences seem to be "
              "missing (the models need every frame, the masks are every 10th frame)")
    if len(pairs) != 126:
        print(f"NOTE: the standard UVOS protocol uses 126 videos; found {len(pairs)}")
    if not args.dry_run:
        print(f"-> {out}/frames, {out}/masks")


if __name__ == "__main__":
    main()
