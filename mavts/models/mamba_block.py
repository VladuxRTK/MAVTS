"""Mamba selective state-space layer.

Two implementations with the SAME parameter names/shapes, so checkpoints are
interchangeable:

* ``mamba_ssm.Mamba`` (official CUDA kernels) -- used for all real training.
* ``MambaRef`` -- a slow, pure-PyTorch reference used only for CPU tests and
  for machines where mamba_ssm cannot be installed (e.g. native Windows).
  It follows Gu & Dao (2023), Alg. 2, with the same initialisation as mamba_ssm.

Do NOT train real models with MambaRef: the sequential scan is very slow.
"""
from __future__ import annotations

import math
import warnings

import torch
import torch.nn as nn
import torch.nn.functional as F

try:  # official kernels
    from mamba_ssm import Mamba as _MambaCUDA  # type: ignore

    HAS_MAMBA_SSM = True
except Exception:  # pragma: no cover - depends on the machine
    _MambaCUDA = None
    HAS_MAMBA_SSM = False
try:
    from mamba_ssm.ops.selective_scan_interface import selective_scan_fn as _scan_cuda  # type: ignore
except Exception:  # pragma: no cover
    _scan_cuda = None


class MambaRef(nn.Module):
    """Reference (non-fused) Mamba-1 layer. Input/Output: (B, L, d_model)."""

    def __init__(self, d_model: int, d_state: int = 16, d_conv: int = 4, expand: int = 2,
                 dt_min: float = 0.001, dt_max: float = 0.1, dt_init_floor: float = 1e-4):
        super().__init__()
        self.d_model = d_model
        self.d_state = d_state
        self.d_inner = expand * d_model
        self.dt_rank = math.ceil(d_model / 16)

        self.in_proj = nn.Linear(d_model, 2 * self.d_inner, bias=False)
        self.conv1d = nn.Conv1d(self.d_inner, self.d_inner, d_conv, groups=self.d_inner,
                                padding=d_conv - 1, bias=True)
        self.x_proj = nn.Linear(self.d_inner, self.dt_rank + 2 * d_state, bias=False)
        self.dt_proj = nn.Linear(self.dt_rank, self.d_inner, bias=True)

        # dt_proj init exactly as mamba_ssm
        dt_init_std = self.dt_rank ** -0.5
        nn.init.uniform_(self.dt_proj.weight, -dt_init_std, dt_init_std)
        dt = torch.exp(torch.rand(self.d_inner) * (math.log(dt_max) - math.log(dt_min))
                       + math.log(dt_min)).clamp(min=dt_init_floor)
        inv_dt = dt + torch.log(-torch.expm1(-dt))  # inverse softplus
        with torch.no_grad():
            self.dt_proj.bias.copy_(inv_dt)

        A = torch.arange(1, d_state + 1, dtype=torch.float32).repeat(self.d_inner, 1)
        self.A_log = nn.Parameter(torch.log(A))
        self.D = nn.Parameter(torch.ones(self.d_inner))
        self.out_proj = nn.Linear(self.d_inner, d_model, bias=False)

    def forward(self, hidden: torch.Tensor) -> torch.Tensor:
        Bsz, L, _ = hidden.shape
        xz = self.in_proj(hidden)
        x, z = xz.chunk(2, dim=-1)                                   # (B, L, d_inner)
        x = self.conv1d(x.transpose(1, 2))[..., :L].transpose(1, 2)  # causal depthwise conv
        x = F.silu(x)

        dbc = self.x_proj(x)
        dt, Bm, Cm = torch.split(dbc, [self.dt_rank, self.d_state, self.d_state], dim=-1)
        dt = F.softplus(self.dt_proj(dt)).float()                    # (B, L, d_inner)
        A = -torch.exp(self.A_log.float())                           # (d_inner, n)

        xf, Bf, Cf = x.float(), Bm.float(), Cm.float()
        h = hidden.new_zeros(Bsz, self.d_inner, self.d_state, dtype=torch.float32)
        ys = []
        for t in range(L):
            dA = torch.exp(dt[:, t, :, None] * A)                    # (B, d_inner, n)
            dBx = dt[:, t, :, None] * Bf[:, t, None, :] * xf[:, t, :, None]
            h = dA * h + dBx
            ys.append((h * Cf[:, t, None, :]).sum(-1))
        y = torch.stack(ys, dim=1)                                   # (B, L, d_inner)
        y = y + xf * self.D.float()
        y = y.to(hidden.dtype) * F.silu(z)
        return self.out_proj(y)


class MambaLTI(nn.Module):
    """Mamba layer with the *selection* removed: the step size dt and the matrices B, C are learned
    parameters that do not depend on the input (the "non-selective" ablation of Gu & Dao, 2023), so the
    layer is a linear time-invariant (LTI) state-space model with the same state size, the same global
    causal receptive field, the same input/output projections, depth-wise conv and SiLU gating as Mamba.
    Control for "does the gain need the selective scan, or only a long-range scan along the same order?".

    Parameters vs. Mamba: x_proj (E*(r+2n)) and dt_proj (r*E + E) are replaced by B, C (E*n each) and
    dt_bias (E): 2*r*E fewer parameters (< 1 % of the block). CUDA: mamba_ssm's selective_scan_fn with
    constant (E, n) B and C and a constant step; otherwise a slow sequential reference scan."""

    def __init__(self, d_model: int, d_state: int = 16, d_conv: int = 4, expand: int = 2,
                 dt_min: float = 0.001, dt_max: float = 0.1, dt_init_floor: float = 1e-4, impl: str = "auto"):
        super().__init__()
        self.d_model, self.d_state, self.d_inner = d_model, d_state, expand * d_model
        self.impl = impl
        E = self.d_inner
        self.in_proj = nn.Linear(d_model, 2 * E, bias=False)
        self.conv1d = nn.Conv1d(E, E, d_conv, groups=E, padding=d_conv - 1, bias=True)
        dt = torch.exp(torch.rand(E) * (math.log(dt_max) - math.log(dt_min)) + math.log(dt_min)).clamp(min=dt_init_floor)
        self.dt_bias = nn.Parameter(dt + torch.log(-torch.expm1(-dt)))     # inverse softplus, as in Mamba
        self.B = nn.Parameter(torch.ones(E, d_state))                      # S4D-style init
        self.C = nn.Parameter(torch.randn(E, d_state) * d_state ** -0.5)
        A = torch.arange(1, d_state + 1, dtype=torch.float32).repeat(E, 1)
        self.A_log = nn.Parameter(torch.log(A))
        self.D = nn.Parameter(torch.ones(E))
        self.out_proj = nn.Linear(E, d_model, bias=False)

    def _scan_ref(self, x, dt, A):                                          # x: (B,L,E) float
        h = x.new_zeros(x.shape[0], self.d_inner, self.d_state)
        dA = torch.exp(dt[:, None] * A)                                    # (E,n), constant over time
        dB = dt[:, None] * self.B.float()
        Cf = self.C.float()
        ys = []
        for t in range(x.shape[1]):
            h = dA * h + dB * x[:, t, :, None]
            ys.append((h * Cf).sum(-1))
        return torch.stack(ys, 1)

    def forward(self, hidden: torch.Tensor) -> torch.Tensor:
        Bsz, L, _ = hidden.shape
        x, z = self.in_proj(hidden).chunk(2, dim=-1)
        x = F.silu(self.conv1d(x.transpose(1, 2))[..., :L]).contiguous()   # (B,E,L)
        A = -torch.exp(self.A_log.float())
        use_cuda = _scan_cuda is not None and x.is_cuda and self.impl != "ref"
        if use_cuda:
            delta = torch.zeros_like(x)                                    # softplus(0 + dt_bias) = constant step
            y = _scan_cuda(x, delta, A, self.B.float(), self.C.float(), self.D.float(),
                           z=None, delta_bias=self.dt_bias.float(), delta_softplus=True)
            y = y.transpose(1, 2)                                          # (B,L,E)
        else:
            xf = x.transpose(1, 2).float()
            y = self._scan_ref(xf, F.softplus(self.dt_bias.float()), A) + xf * self.D.float()
        y = y.to(hidden.dtype) * F.silu(z)
        return self.out_proj(y)


def build_mamba(d_model: int, d_state: int = 16, d_conv: int = 4, expand: int = 2,
                impl: str = "auto", selective: bool = True) -> nn.Module:
    """impl: 'auto' (CUDA kernels if installed), 'cuda' (require them), 'ref'.
    selective=False -> MambaLTI (non-selective control)."""
    if not selective:
        if impl == "cuda" and _scan_cuda is None:
            raise ImportError("mamba_ssm is not installed but model.mamba_impl='cuda'.")
        return MambaLTI(d_model, d_state, d_conv, expand, impl=impl)
    if impl == "ref":
        return MambaRef(d_model, d_state, d_conv, expand)
    if impl == "cuda" and not HAS_MAMBA_SSM:
        raise ImportError("mamba_ssm is not installed but model.mamba_impl='cuda'. "
                          "See README (Installation).")
    if HAS_MAMBA_SSM:
        return _MambaCUDA(d_model=d_model, d_state=d_state, d_conv=d_conv, expand=expand)
    warnings.warn("mamba_ssm not found -> using the slow pure-PyTorch MambaRef. "
                  "Fine for tests, far too slow for real training.")
    return MambaRef(d_model, d_state, d_conv, expand)


def mamba_param_count(d_model: int, d_state: int = 16, d_conv: int = 4, expand: int = 2) -> int:
    m = MambaRef(d_model, d_state, d_conv, expand)
    return sum(p.numel() for p in m.parameters())
