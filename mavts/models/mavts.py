"""MAVTS: lightweight Mamba-based unsupervised video object segmentation.

Architecture (as described in the paper, with the bugs of the old code fixed):

  frames (B,T,3,H,W)
    -> CNN stage 1 (32 ch, H)    -> mixer 1
    -> CNN stage 2 (64 ch, H/2)  -> mixer 2
    -> CNN stage 3 (128 ch, H/4) -> mixer 3
    -> multi-scale fusion: upsample to H, concat (224) -> 3x3 conv -> 128, BN, ReLU
    -> channel attention (SE)
    -> head: 3x3 conv 128->64, BN, ReLU, 1x1 conv -> 1 logit per pixel
    -> temporal smoothing: 1D conv over T (identity-initialised, NO ReLU on logits)

The *mixer* is the object of study and is selected by ``model.mixer``:

  mamba      selective SSM (the paper's block)
  identity   no mixer (pure CNN baseline)
  conv       depthwise 3D conv + MLP, parameter-matched to the Mamba block
  attention  local window self-attention + MLP, parameter-matched
  lti        Mamba with input-independent dt, B, C (non-selective, linear time-invariant SSM):
             same order, same global causal scan, no selection -> control for the selective scan

``model.scan`` controls how the tokens of a clip are serialised:
  spatiotemporal  all T*H*W tokens in one causal scan, frame by frame, raster order
                  inside a frame. Replaces the old cross-batch "temporal feature bank".
  spatial         each frame scanned separately (H*W tokens) -- the old design.
  tube            same pixel over all T frames, then the next pixel (raster).
                  Temporal neighbours become sequence neighbours, without motion.
  trajectory      like tube, but tokens are grouped along optical-flow trajectories
                  (see mavts/flow.py). Requires backward flow as model input.
  dualtraj        two Mamba branches in the same block, summed: raster + trajectory.
  dualraster      control for dualtraj: two Mamba branches, both raster (same #params).
  Orders from the literature, trained in the same framework as external baselines:
  hstack          STDDNet: frames concatenated horizontally, raster scan (row, frame, column).
  dualtube        Vivim: raster (temporal-first) + tube (spatial-first), two branches.
  bidir           Vision Mamba / VideoMamba: raster scanned forward and backward.

For 'tube' / 'trajectory' the mixer acts on the permuted 1D sequence:
  mamba -> selective scan, conv -> depthwise 1D conv + MLP, attention -> 1D window
  attention + MLP (both parameter-matched), so the *ordering* and the *mixer* can be
  ablated independently.

``model.flow_input = true`` concatenates the (normalised) flow to the RGB input --
the control that separates "flow information" from "flow-defined ordering".
"""
from __future__ import annotations

from typing import Sequence

import torch
import torch.nn as nn
import torch.nn.functional as F

from ..flow import hstack_permutation, trajectory_permutation
from .mamba_block import build_mamba, mamba_param_count

SEQ_SCANS = ("tube", "trajectory", "hstack")   # hstack: STDDNet order, see flow.hstack_permutation
# two Mamba branches summed inside one block (cross-scan, as in VMamba):
#   dualtraj   = raster (spatiotemporal) + trajectory   -> spatial AND motion-aligned temporal neighbours
#   dualraster = raster + raster (second branch, same order) -> capacity control with the same #params
#   dualtube   = raster + tube: the temporal-first + spatial-first scans of Vivim (Yang et al., 2024)
# bidir = raster scanned forward and backward (Vision Mamba / VideoMamba style); also two Mamba layers.
DUAL_SCANS = ("dualtraj", "dualraster", "dualtube")


# --------------------------------------------------------------------------- utils
def conv_bn_relu(cin: int, cout: int, stride: int = 1) -> nn.Sequential:
    return nn.Sequential(
        nn.Conv2d(cin, cout, 3, stride=stride, padding=1, bias=False),
        nn.BatchNorm2d(cout),
        nn.ReLU(inplace=True),
    )


def _mlp_hidden_for_budget(budget: int, fixed: int, d: int) -> int:
    """Hidden width h of Linear(d,h)+Linear(h,d) so that fixed + 2dh + h + d ~= budget."""
    h = round((budget - fixed - d) / (2 * d + 1))
    return max(h, 0)


class TokenMLP(nn.Module):
    def __init__(self, d: int, h: int):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(d, h), nn.GELU(), nn.Linear(h, d)) if h > 0 else nn.Identity()

    def forward(self, x):
        return self.net(x)


# --------------------------------------------------------------------------- mixers
class MambaMixer(nn.Module):
    def __init__(self, d: int, scan: str, d_state: int, d_conv: int, expand: int,
                 bidirectional: bool, impl: str, selective: bool = True):
        super().__init__()
        self.scan = scan
        self.fwd = build_mamba(d, d_state, d_conv, expand, impl, selective)
        self.bwd = build_mamba(d, d_state, d_conv, expand, impl, selective) if bidirectional else None

    def forward(self, tok: torch.Tensor) -> torch.Tensor:  # tok: (B,T,H,W,C)
        B, T, H, W, C = tok.shape
        seq = tok.reshape(B, T * H * W, C) if self.scan == "spatiotemporal" else tok.reshape(B * T, H * W, C)
        seq = seq.contiguous()
        out = self.fwd(seq)
        if self.bwd is not None:
            out = out + self.bwd(seq.flip(1)).flip(1)
        return out.reshape(B, T, H, W, C)


class ConvMixer(nn.Module):
    """Depthwise 3D (or 2D) conv + token MLP, parameter-matched to Mamba."""

    def __init__(self, d: int, scan: str, budget: int):
        super().__init__()
        kt = 3 if scan == "spatiotemporal" else 1
        self.dw = nn.Conv3d(d, d, (kt, 3, 3), padding=(kt // 2, 1, 1), groups=d)
        fixed = sum(p.numel() for p in self.dw.parameters())
        self.mlp = TokenMLP(d, _mlp_hidden_for_budget(budget, fixed, d))

    def forward(self, tok):  # (B,T,H,W,C)
        x = tok.permute(0, 4, 1, 2, 3)                   # B,C,T,H,W
        x = F.gelu(self.dw(x)).permute(0, 2, 3, 4, 1)    # B,T,H,W,C
        return self.mlp(x)


class WindowAttentionMixer(nn.Module):
    """Self-attention inside non-overlapping windows (all T frames x w x w pixels
    for 'spatiotemporal', 1 x w x w for 'spatial'). Linear in H*W, like Mamba."""

    def __init__(self, d: int, scan: str, budget: int, window: int = 7, head_dim: int = 16):
        super().__init__()
        self.scan, self.w = scan, window
        self.heads = max(1, d // head_dim)
        self.qkv = nn.Linear(d, 3 * d)
        self.proj = nn.Linear(d, d)
        fixed = 4 * d * d + 4 * d
        self.mlp = TokenMLP(d, _mlp_hidden_for_budget(budget, fixed, d))

    def forward(self, tok):  # (B,T,H,W,C)
        B, T, H, W, C = tok.shape
        w = self.w
        ph, pw = (-H) % w, (-W) % w
        x = F.pad(tok, (0, 0, 0, pw, 0, ph)) if (ph or pw) else tok
        Hp, Wp = H + ph, W + pw
        if self.scan == "spatial":
            x = x.reshape(B * T, 1, Hp, Wp, C)
        Bt, Tt = x.shape[:2]
        x = x.reshape(Bt, Tt, Hp // w, w, Wp // w, w, C).permute(0, 2, 4, 1, 3, 5, 6)
        x = x.reshape(-1, Tt * w * w, C)                                   # windows
        q, k, v = self.qkv(x).reshape(x.shape[0], x.shape[1], 3, self.heads, C // self.heads) \
            .permute(2, 0, 3, 1, 4)
        y = F.scaled_dot_product_attention(q, k, v).transpose(1, 2).reshape(x.shape[0], x.shape[1], C)
        y = self.proj(y)
        y = y.reshape(Bt, Hp // w, Wp // w, Tt, w, w, C).permute(0, 3, 1, 4, 2, 5, 6)
        y = y.reshape(Bt, Tt, Hp, Wp, C)
        if self.scan == "spatial":
            y = y.reshape(B, T, Hp, Wp, C)
        y = y[:, :, :H, :W]
        return y + self.mlp(y)


class SeqMambaMixer(nn.Module):
    """Mamba on an already-serialised sequence (B,L,C)."""

    def __init__(self, d, d_state, d_conv, expand, bidirectional, impl, selective=True):
        super().__init__()
        self.fwd = build_mamba(d, d_state, d_conv, expand, impl, selective)
        self.bwd = build_mamba(d, d_state, d_conv, expand, impl, selective) if bidirectional else None

    def forward(self, seq):
        out = self.fwd(seq)
        if self.bwd is not None:
            out = out + self.bwd(seq.flip(1)).flip(1)
        return out


class SeqConvMixer(nn.Module):
    """Depthwise 1D conv along the serialised sequence + MLP (parameter-matched)."""

    def __init__(self, d, budget, kernel=9):
        super().__init__()
        self.dw = nn.Conv1d(d, d, kernel, padding=kernel // 2, groups=d)
        fixed = sum(p.numel() for p in self.dw.parameters())
        self.mlp = TokenMLP(d, _mlp_hidden_for_budget(budget, fixed, d))

    def forward(self, seq):  # (B,L,C)
        return self.mlp(F.gelu(self.dw(seq.transpose(1, 2))).transpose(1, 2))


class SeqWindowAttentionMixer(nn.Module):
    """Self-attention in non-overlapping windows of the serialised sequence + MLP."""

    def __init__(self, d, budget, window=196, head_dim=16):
        super().__init__()
        self.w = window
        self.heads = max(1, d // head_dim)
        self.qkv = nn.Linear(d, 3 * d)
        self.proj = nn.Linear(d, d)
        self.mlp = TokenMLP(d, _mlp_hidden_for_budget(budget, 4 * d * d + 4 * d, d))

    def forward(self, seq):  # (B,L,C)
        B, L, C = seq.shape
        pad = (-L) % self.w
        x = F.pad(seq, (0, 0, 0, pad)) if pad else seq
        nw = x.shape[1] // self.w
        x = x.reshape(B * nw, self.w, C)
        q, k, v = self.qkv(x).reshape(B * nw, self.w, 3, self.heads, C // self.heads).permute(2, 0, 3, 1, 4)
        y = F.scaled_dot_product_attention(q, k, v).transpose(1, 2).reshape(B * nw, self.w, C)
        y = self.proj(y).reshape(B, nw * self.w, C)[:, :L]
        return y + self.mlp(y)


class MixerBlock(nn.Module):
    """x + core(Dropout(LN(x))), then BatchNorm2d (paper's block, plus a residual)."""

    def __init__(self, kind: str, d: int, cfg: dict):
        super().__init__()
        self.kind = kind
        if kind == "identity":
            return
        # 'lti' = the same Mamba layer with input-independent dt, B, C (non-selective control, MambaLTI)
        selective = kind != "lti"
        if kind == "lti":
            kind = "mamba"
        scan = cfg.get("scan", "spatiotemporal")
        self.seq_scan = scan in SEQ_SCANS
        self.dual = scan in DUAL_SCANS
        if self.dual and kind != "mamba":
            raise ValueError(f"scan='{scan}' is only defined for mixer='mamba'")
        d_state, d_conv, expand = cfg.get("d_state", 16), cfg.get("d_conv", 4), cfg.get("expand", 2)
        bidir = cfg.get("bidirectional", False)
        impl = cfg.get("mamba_impl", "auto")
        budget = mamba_param_count(d, d_state, d_conv, expand) * (2 if bidir else 1)
        self.norm = nn.LayerNorm(d)
        self.drop = nn.Dropout(cfg.get("mixer_dropout", 0.1))
        if self.seq_scan:
            if kind == "mamba":
                self.core = SeqMambaMixer(d, d_state, d_conv, expand, bidir, impl, selective)
            elif kind == "conv":
                self.core = SeqConvMixer(d, budget, cfg.get("seq_conv_kernel", 9))
            elif kind == "attention":
                self.core = SeqWindowAttentionMixer(d, budget, cfg.get("seq_attn_window", 196))
            else:
                raise ValueError(f"unknown mixer '{kind}'")
        elif self.dual:
            self.core = MambaMixer(d, "spatiotemporal", d_state, d_conv, expand, bidir, impl, selective)
            self.core2 = (SeqMambaMixer(d, d_state, d_conv, expand, bidir, impl, selective) if scan in ("dualtraj", "dualtube")
                          else MambaMixer(d, "spatiotemporal", d_state, d_conv, expand, bidir, impl, selective))
        elif scan == "bidir":
            if kind != "mamba":
                raise ValueError("scan='bidir' is only defined for mixer='mamba'")
            self.core = MambaMixer(d, "spatiotemporal", d_state, d_conv, expand, True, impl, selective)
        elif kind == "mamba":
            self.core = MambaMixer(d, scan, d_state, d_conv, expand, bidir, impl, selective)
        elif kind == "conv":
            self.core = ConvMixer(d, scan, budget)
        elif kind == "attention":
            self.core = WindowAttentionMixer(d, scan, budget, cfg.get("attn_window", 7))
        else:
            raise ValueError(f"unknown mixer '{kind}'")
        self.residual = cfg.get("residual", True)
        self.post_bn = nn.BatchNorm2d(d) if cfg.get("post_bn", True) else nn.Identity()

    def _seq_core(self, tok, perm, core=None):
        core = core or self.core
        B, T, H, W, C = tok.shape
        flat = tok.reshape(B, T * H * W, C)
        idx = perm.unsqueeze(-1).expand(-1, -1, C)
        out = core(flat.gather(1, idx).contiguous())
        return torch.empty_like(out).scatter_(1, idx, out).reshape(B, T, H, W, C)

    def forward(self, x: torch.Tensor, perm: torch.Tensor | None = None) -> torch.Tensor:  # x: (B,T,C,H,W)
        if self.kind == "identity":
            return x
        B, T, C, H, W = x.shape
        tok = x.permute(0, 1, 3, 4, 2)                     # B,T,H,W,C
        z = self.drop(self.norm(tok))
        if self.dual:
            y = self.core(z) + (self._seq_core(z, perm, self.core2) if perm is not None else self.core2(z))
        else:
            y = self._seq_core(z, perm) if self.seq_scan else self.core(z)
        if self.residual:
            y = tok + y
        y = y.permute(0, 1, 4, 2, 3).reshape(B * T, C, H, W)
        return self.post_bn(y).reshape(B, T, C, H, W)


# --------------------------------------------------------------------------- model
class SEAttention(nn.Module):
    def __init__(self, c: int, reduction: int = 8):
        super().__init__()
        self.fc = nn.Sequential(nn.Linear(c, c // reduction), nn.ReLU(inplace=True),
                                nn.Linear(c // reduction, c), nn.Sigmoid())

    def forward(self, x):  # (N,C,H,W)
        return x * self.fc(x.mean((2, 3)))[:, :, None, None]


class TemporalSmoothing(nn.Module):
    """1D conv over time applied to per-pixel logits. Identity-initialised, so at
    the start of training it changes nothing; no non-linearity on the logits."""

    def __init__(self, k: int = 3):
        super().__init__()
        self.k = k
        self.conv = nn.Conv1d(1, 1, k, bias=True)
        with torch.no_grad():
            self.conv.weight.zero_()
            self.conv.weight[0, 0, k // 2] = 1.0
            self.conv.bias.zero_()

    def forward(self, logits):  # (B,T,1,H,W)
        B, T, _, H, W = logits.shape
        x = logits.permute(0, 3, 4, 2, 1).reshape(B * H * W, 1, T)
        x = F.pad(x, (self.k // 2, self.k // 2), mode="replicate")
        x = self.conv(x)
        return x.reshape(B, H, W, 1, T).permute(0, 4, 3, 1, 2)


def resnet18_stages(pretrained: bool):
    """ImageNet ResNet-18 cut into three stages at 1/4, 1/8 and 1/16 resolution (64/128/256 channels)."""
    import torchvision
    r = torchvision.models.resnet18(weights="IMAGENET1K_V1" if pretrained else None)
    return (nn.Sequential(r.conv1, r.bn1, r.relu, r.maxpool, r.layer1), r.layer2, r.layer3), [64, 128, 256]


class MAVTS(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        ch: Sequence[int] = cfg.get("channels", [32, 64, 128])
        # backbone: 'none' = the small encoder trained from scratch (main study);
        # 'resnet18' = ImageNet-pre-trained ResNet-18 stages (1/4, 1/8, 1/16), same mixers / orders / decoder
        self.backbone = cfg.get("backbone", "none")
        mixer = cfg.get("mixer", "mamba")
        mixer_stages = set(cfg.get("mixer_stages", [1, 2, 3]))
        fuse_c, head_c = cfg.get("fusion_channels", 128), cfg.get("head_channels", 64)

        self.scan = cfg.get("scan", "spatiotemporal")
        self.flow_input = cfg.get("flow_input", False)
        self.flow_scale = cfg.get("flow_input_scale", 10.0)   # pixels -> ~unit range
        self.needs_flow = self.flow_input or self.scan in ("trajectory", "dualtraj")
        if self.backbone == "resnet18":
            assert not self.flow_input, "flow_input is not supported with a pre-trained backbone"
            (self.stage1, self.stage2, self.stage3), ch = resnet18_stages(cfg.get("backbone_pretrained", True))
            self.pad_to = 16
        elif self.backbone == "none":
            self.stage1 = nn.Sequential(conv_bn_relu(5 if self.flow_input else 3, ch[0]), conv_bn_relu(ch[0], ch[0]))
            self.stage2 = nn.Sequential(conv_bn_relu(ch[0], ch[1], 2), conv_bn_relu(ch[1], ch[1]))
            self.stage3 = nn.Sequential(conv_bn_relu(ch[1], ch[2], 2), conv_bn_relu(ch[2], ch[2]))
            self.pad_to = 4
        else:
            raise ValueError(f"unknown backbone {self.backbone}")
        self.mixers = nn.ModuleList([
            MixerBlock(mixer if (i + 1) in mixer_stages else "identity", c, cfg) for i, c in enumerate(ch)
        ])
        self.fuse = conv_bn_relu(sum(ch), fuse_c)
        self.attn = SEAttention(fuse_c) if cfg.get("channel_attention", True) else nn.Identity()
        self.head = nn.Sequential(conv_bn_relu(fuse_c, head_c), nn.Conv2d(head_c, 1, 1))
        self.smooth = TemporalSmoothing(cfg.get("smooth_kernel", 3)) if cfg.get("temporal_smoothing", True) else None

    def forward(self, frames: torch.Tensor, flow: torch.Tensor | None = None) -> torch.Tensor:
        """frames: (B,T,3,H,W) normalised; flow: (B,T,2,H,W) backward flow t->t-1 in
        input pixels (flow[:,0] is ignored). Returns logits (B,T,1,H,W)."""
        B, T, _, H, W = frames.shape
        if self.needs_flow and flow is None:
            raise ValueError("this model variant needs optical flow (set data.flow_root, run compute_flow.py)")
        ph, pw = (-H) % self.pad_to, (-W) % self.pad_to
        x = frames.reshape(B * T, 3, H, W)
        if flow is not None:
            flow = flow.float().clone()
            flow[:, 0] = 0
        if self.flow_input:
            x = torch.cat([x, (flow.reshape(B * T, 2, H, W) / self.flow_scale).clamp(-5, 5).to(x.dtype)], 1)
        if ph or pw:
            x = F.pad(x, (0, pw, 0, ph), mode="replicate")
            if flow is not None:
                flow = F.pad(flow.flatten(0, 1), (0, pw, 0, ph), mode="replicate").reshape(B, T, 2, H + ph, W + pw)
        Hp, Wp = x.shape[-2:]

        feats = []
        for stage, mix in zip((self.stage1, self.stage2, self.stage3), self.mixers):
            x = stage(x)
            h, w = x.shape[-2:]
            perm = None
            if mix.kind != "identity" and self.scan == "hstack":
                perm = hstack_permutation(B, T, h, w, device=x.device)
            elif mix.kind != "identity" and (self.scan in SEQ_SCANS or self.scan in ("dualtraj", "dualtube")):
                perm = trajectory_permutation(flow if self.scan in ("trajectory", "dualtraj") else None,
                                              B, T, h, w, (Hp, Wp), device=x.device)
            x = mix(x.reshape(B, T, *x.shape[1:]), perm).reshape(B * T, *x.shape[1:])
            feats.append(x)

        size0 = feats[0].shape[-2:]          # (Hp, Wp) for the small encoder, (Hp/4, Wp/4) for ResNet-18
        up = [feats[0]] + [F.interpolate(f, size=size0, mode="bilinear", align_corners=False)
                           for f in feats[1:]]
        y = self.attn(self.fuse(torch.cat(up, 1)))
        out = self.head(y)
        if out.shape[-2:] != (Hp, Wp):
            out = F.interpolate(out, size=(Hp, Wp), mode="bilinear", align_corners=False)
        logits = out[..., :H, :W].reshape(B, T, 1, H, W)
        if self.smooth is not None:
            logits = self.smooth(logits)
        return logits


def build_model(cfg: dict) -> MAVTS:
    return MAVTS(cfg)


def param_breakdown(model: nn.Module) -> dict:
    out = {}
    for name, mod in model.named_children():
        out[name] = sum(p.numel() for p in mod.parameters())
    out["total"] = sum(p.numel() for p in model.parameters())
    return out
