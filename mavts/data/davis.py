"""DAVIS 2016 (single salient object, binary masks) for unsupervised VOS.

Expected layout (official DAVIS 2016 "DAVIS-data.zip", or DAVIS 2017 trainval):
    root/JPEGImages/480p/<seq>/00000.jpg
    root/Annotations/480p/<seq>/00000.png
    root/ImageSets/2016/{train,val}.txt      (one sequence name per line)  or
    root/ImageSets/480p/{train,val}.txt      (DAVIS 2016 format: image/mask paths)

Masks are read with PIL and binarised with ``> 0``. (The old code used
cv2.IMREAD_GRAYSCALE on palette PNGs, which returns luminance values such as 38
or 75 instead of label indices.) With DAVIS 2017 annotations, ``> 0`` gives the
union of all objects -- use the official DAVIS 2016 annotations for the paper.

Other natural-video datasets (FBMS, YouTube-Objects, ...) can be used after converting them to this
layout with scripts/convert_to_davis_layout.py. Sparsely annotated sequences are
supported: training clips are drawn from annotated frames only, evaluation
predicts every frame and scores the annotated ones.

Optical flow (needed for model.scan=trajectory or model.flow_input=true) is read
from ``flow_root/<seq>/<frame>.npy`` (see mavts/flow.py, scripts/compute_flow.py).
"""
from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset

from ..flow import clip_backward_flow, load_flow, resize_flow
from .transforms import EvalTransform, TrainClipTransform


def read_mask(path) -> np.ndarray:
    a = np.asarray(Image.open(path))
    if a.ndim == 3:
        a = a.max(axis=2)
    return a > 0


def natural_key(p: Path):
    """frame_2 before frame_10."""
    import re
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p.stem)]


def media_dir(root, kind: str, res: str = "480p") -> Path:
    """root/<kind>/<res> if it exists (DAVIS), else root/<kind> (YouTube-VOS style)."""
    root = Path(root)
    return root / kind / res if (root / kind / res).is_dir() else root / kind


def list_sequences(root, split: str, split_file: str | None = None, res: str = "480p") -> list[str]:
    """Sequence names from a split file. split='all' -> every folder in JPEGImages."""
    root = Path(root)
    if split == "all" and not split_file:
        return sorted(p.name for p in media_dir(root, "JPEGImages", res).iterdir() if p.is_dir())
    cands = [Path(split_file)] if split_file else [
        root / "ImageSets" / "2016" / f"{split}.txt",
        root / "ImageSets" / "480p" / f"{split}.txt",
        root / "ImageSets" / f"{split}.txt",
    ]
    for p in cands:
        if p.is_file():
            seqs = []
            for line in p.read_text().splitlines():
                line = line.strip()
                if not line:
                    continue
                name = line.split()[0]
                if "/" in name:  # DAVIS 2016 format: /JPEGImages/480p/bear/00000.jpg
                    name = Path(name).parent.name
                if name not in seqs:
                    seqs.append(name)
            return seqs
    raise FileNotFoundError(f"No split file for '{split}' under {root}/ImageSets (tried {cands}). "
                            "Use split='all' to take every sequence.")


class _Seq:
    def __init__(self, root: Path, name: str, res: str, flow_root=None):
        fdir = media_dir(root, "JPEGImages", res) / name
        mdir = media_dir(root, "Annotations", res) / name
        self.name = name
        self.frames = sorted(fdir.glob("*.jpg"), key=natural_key)
        masks = {p.stem: p for p in mdir.glob("*.png")}
        self.masks = [masks.get(f.stem) for f in self.frames]
        if not self.frames:
            raise FileNotFoundError(f"no frames in {fdir}")
        if all(m is None for m in self.masks):
            warnings.warn(f"{name}: no annotated frame (sequence will not be scored)")
        self.annotated = [i for i, m in enumerate(self.masks) if m is not None]
        self.flows = None
        if flow_root is not None:
            fd = Path(flow_root) / name
            self.flows = [fd / f"{f.stem}.npy" for f in self.frames]
            miss = [p for p in self.flows if not p.is_file()]
            if miss:
                raise FileNotFoundError(f"{len(miss)} flow files missing for '{name}' (e.g. {miss[0]}). "
                                        "Run scripts/compute_flow.py first.")
            self.flow_hw = tuple(np.load(self.flows[0], mmap_mode="r").shape[1:])

    def __len__(self):
        return len(self.frames)


class DavisTrainClips(Dataset):
    """Random clips of ``clip_len`` frames with a random temporal stride."""

    def __init__(self, root, split="train", clip_len=4, max_stride=3, size_hw=(240, 432),
                 samples_per_epoch=2000, split_file=None, res="480p", aug=None, flow_root=None):
        self.root = Path(root)
        self.seqs = [_Seq(self.root, s, res, flow_root) for s in list_sequences(root, split, split_file, res)]
        self.seqs = [s for s in self.seqs if len(s.annotated) >= clip_len]
        if not self.seqs:
            raise RuntimeError(f"no training sequence with >= {clip_len} annotated frames")
        self.clip_len, self.max_stride = clip_len, max_stride
        self.n = samples_per_epoch
        self.use_flow = flow_root is not None
        lens = np.array([len(s.annotated) for s in self.seqs], dtype=np.float64)
        self.p = lens / lens.sum()
        self.tf = TrainClipTransform(size_hw, **(aug or {}))
        self.epoch_seed = 0

    def set_epoch(self, epoch: int):
        self.epoch_seed = epoch

    def __len__(self):
        return self.n

    def __getitem__(self, idx):
        info = torch.utils.data.get_worker_info()
        base = torch.initial_seed() if info is None else info.seed
        rng = np.random.default_rng([base % (2 ** 32), idx, self.epoch_seed])
        seq = self.seqs[rng.choice(len(self.seqs), p=self.p)]
        ann = seq.annotated                       # indices of annotated frames
        L = len(ann)
        stride = int(rng.integers(1, self.max_stride + 1))
        while stride > 1 and (self.clip_len - 1) * stride >= L:
            stride -= 1
        span = (self.clip_len - 1) * stride
        start = int(rng.integers(0, max(L - span, 1)))
        ids = [ann[min(start + k * stride, L - 1)] for k in range(self.clip_len)]
        if rng.random() < 0.5:   # temporal reversal augmentation
            ids = ids[::-1]
        imgs = [Image.open(seq.frames[i]).convert("RGB") for i in ids]
        masks = [read_mask(seq.masks[i]) for i in ids]
        if not self.use_flow:
            x, y = self.tf(imgs, masks, rng)
            return {"frames": x, "masks": y}
        flows = clip_backward_flow(seq.flows, ids, seq.flow_hw)
        x, y, f = self.tf(imgs, masks, rng, flows)
        return {"frames": x, "masks": y, "flow": f}


class ImageSaliencyClips(Dataset):
    """Optional: static saliency images (e.g. DUTS-TR) turned into pseudo-clips by a
    smooth random camera pan. Standard practice in unsupervised VOS; off by default."""

    def __init__(self, image_dir, mask_dir, clip_len=4, size_hw=(240, 432), samples_per_epoch=1000,
                 max_shift=0.08, aug=None, with_flow=False, pan_ref_len=None):
        idirs = [image_dir] if isinstance(image_dir, (str, Path)) else list(image_dir)
        mdirs = [mask_dir] if isinstance(mask_dir, (str, Path)) else list(mask_dir)
        assert len(idirs) == len(mdirs), "image_dir and mask_dir lists must have the same length"
        self.images, self.masks = [], []
        for idir, mdir in zip(idirs, mdirs):
            for p in sorted(Path(idir).iterdir()):
                m = Path(mdir) / (p.stem + ".png")
                if p.suffix.lower() in (".jpg", ".png", ".jpeg") and m.is_file():
                    self.images.append(p); self.masks.append(m)
        if not self.images:
            raise RuntimeError(f"no image/mask pairs found in {idirs} / {mdirs}")
        self.clip_len, self.size, self.n, self.max_shift = clip_len, tuple(size_hw), samples_per_epoch, max_shift
        self.tf = TrainClipTransform(size_hw, **(aug or {}))
        self.epoch_seed = 0
        self.with_flow = with_flow
        # pan_ref_len: keep the per-frame camera motion of clips of this length when clip_len is longer
        # (variable-clip-length training cuts clips of 8 into sub-clips of 2/4/8). Positions are clipped to
        # the image; the flow is computed from the actual crop origins, so it stays exact.
        self.pan_scale = 1.0 if not pan_ref_len else (clip_len - 1) / max(pan_ref_len - 1, 1)

    def set_epoch(self, epoch: int):
        self.epoch_seed = epoch

    def __len__(self):
        return self.n

    def __getitem__(self, idx):
        info = torch.utils.data.get_worker_info()
        base = torch.initial_seed() if info is None else info.seed
        rng = np.random.default_rng([base % (2 ** 32), idx, self.epoch_seed, 7])
        j = int(rng.integers(len(self.images)))
        img = Image.open(self.images[j]).convert("RGB")
        m = read_mask(self.masks[j])
        W0, H0 = img.size
        dx, dy = rng.uniform(-self.max_shift, self.max_shift, 2)
        cw, ch = int(W0 * (1 - 2 * self.max_shift)), int(H0 * (1 - 2 * self.max_shift))
        cx0, cy0 = (W0 - cw) // 2, (H0 - ch) // 2
        imgs, masks, origins = [], [], []
        for k in range(self.clip_len):
            a = (k / max(self.clip_len - 1, 1) - 0.5) * self.pan_scale
            x0 = int(np.clip(cx0 + a * dx * W0, 0, W0 - cw))
            y0 = int(np.clip(cy0 + a * dy * H0, 0, H0 - ch))
            imgs.append(img.crop((x0, y0, x0 + cw, y0 + ch)))
            masks.append(m[y0:y0 + ch, x0:x0 + cw])
            origins.append((x0, y0))
        if not self.with_flow:
            x, y = self.tf(imgs, masks, rng)
            return {"frames": x, "masks": y}
        # exact flow of a pure camera pan: crop k pixel p == crop k-1 pixel p + (o_k - o_{k-1})
        flows = np.zeros((self.clip_len, 2, ch, cw), np.float32)
        for k in range(1, self.clip_len):
            flows[k, 0] = origins[k][0] - origins[k - 1][0]
            flows[k, 1] = origins[k][1] - origins[k - 1][1]
        x, y, f = self.tf(imgs, masks, rng, flows)
        return {"frames": x, "masks": y, "flow": f}


class DavisEvalSequences(Dataset):
    """One item = one full sequence: resized frames + masks at ORIGINAL resolution."""

    def __init__(self, root, split="val", size_hw=(240, 432), split_file=None, res="480p", sequences=None,
                 flow_root=None):
        self.root = Path(root)
        names = sequences or list_sequences(root, split, split_file, res)
        self.seqs = [_Seq(self.root, s, res, flow_root) for s in names]
        self.tf = EvalTransform(size_hw)
        self.size = tuple(size_hw)

    def __len__(self):
        return len(self.seqs)

    def __getitem__(self, i):
        s = self.seqs[i]
        frames = torch.stack([self.tf(Image.open(f).convert("RGB")) for f in s.frames])
        masks, valid = [], []
        for f, mp in zip(s.frames, s.masks):
            if mp is None:
                W, H = Image.open(f).size
                masks.append(np.zeros((H, W), bool)); valid.append(False)
            else:
                masks.append(read_mask(mp)); valid.append(True)
        out = {"name": s.name, "frames": frames, "masks": np.stack(masks),
               "valid": np.array(valid), "frame_names": [f.stem for f in s.frames]}
        if s.flows is not None:   # backward flow t -> t-1 (stride 1), resized to the network input
            fl = [resize_flow(load_flow(p)[0:2], self.size) for p in s.flows]
            fl[0][:] = 0
            out["flow"] = torch.from_numpy(np.stack(fl))
        return out
