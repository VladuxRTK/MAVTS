"""Clip-consistent augmentations (same random parameters for every frame of a clip)."""
from __future__ import annotations

import numpy as np
import torch
from PIL import Image, ImageEnhance

MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def to_tensor(img: Image.Image) -> torch.Tensor:
    a = (np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0 - MEAN) / STD
    return torch.from_numpy(a.transpose(2, 0, 1).copy())


def mask_to_tensor(m: np.ndarray) -> torch.Tensor:
    return torch.from_numpy((m > 0).astype(np.float32))[None]


def resize_pair(img: Image.Image, mask: np.ndarray | None, size_hw):
    h, w = size_hw
    img = img.resize((w, h), Image.BILINEAR)
    if mask is not None:
        mask = np.asarray(Image.fromarray((mask > 0).astype(np.uint8) * 255).resize((w, h), Image.NEAREST)) > 0
    return img, mask


class TrainClipTransform:
    def __init__(self, size_hw, scale=(1.0, 1.3), hflip=0.5, color=0.2, rng=None):
        self.size = tuple(size_hw)
        self.scale, self.hflip, self.color = scale, hflip, color

    def __call__(self, imgs, masks, rng: np.random.Generator, flows=None):
        """flows: optional (T,2,h,w) backward flow at any resolution (pixel units of
        that resolution). Returned resized/cropped/flipped consistently with the frames."""
        H, W = self.size
        s = rng.uniform(*self.scale)
        Hs, Ws = int(round(H * s)), int(round(W * s))
        y0, x0 = rng.integers(0, Hs - H + 1), rng.integers(0, Ws - W + 1)
        flip = rng.random() < self.hflip
        b, c, sat = (rng.uniform(1 - self.color, 1 + self.color) for _ in range(3))
        out_f = None
        if flows is not None:
            from ..flow import resize_flow
            out_f = []
            for f in flows:
                f = resize_flow(f, (Hs, Ws))[:, y0:y0 + H, x0:x0 + W]   # crop: displacements unchanged
                if flip:
                    f = f[:, :, ::-1].copy()
                    f[0] = -f[0]
                out_f.append(torch.from_numpy(np.ascontiguousarray(f, dtype=np.float32)))
            out_f = torch.stack(out_f)
        out_i, out_m = [], []
        for img, m in zip(imgs, masks):
            img, m = resize_pair(img, m, (Hs, Ws))
            img = img.crop((x0, y0, x0 + W, y0 + H))
            m = m[y0:y0 + H, x0:x0 + W]
            if flip:
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
                m = m[:, ::-1]
            if self.color > 0:
                img = ImageEnhance.Brightness(img).enhance(b)
                img = ImageEnhance.Contrast(img).enhance(c)
                img = ImageEnhance.Color(img).enhance(sat)
            out_i.append(to_tensor(img))
            out_m.append(mask_to_tensor(m))
        if out_f is not None:
            return torch.stack(out_i), torch.stack(out_m), out_f
        return torch.stack(out_i), torch.stack(out_m)       # (T,3,H,W), (T,1,H,W)


class EvalTransform:
    def __init__(self, size_hw):
        self.size = tuple(size_hw)

    def __call__(self, img: Image.Image) -> torch.Tensor:
        return to_tensor(img.resize((self.size[1], self.size[0]), Image.BILINEAR))
