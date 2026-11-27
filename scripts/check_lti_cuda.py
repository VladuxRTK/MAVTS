#!/usr/bin/env python
"""GPU check of the non-selective control layer (MambaLTI): the CUDA path (mamba_ssm selective_scan_fn with
constant dt, B, C) must match the sequential reference scan, forward and backward. Run once on the GPU PC:
    python scripts/check_lti_cuda.py
"""
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mavts.models.mamba_block import MambaLTI, _scan_cuda   # noqa: E402

assert torch.cuda.is_available(), "needs a GPU"
assert _scan_cuda is not None, "mamba_ssm selective_scan_fn not importable"
torch.manual_seed(0)
m = MambaLTI(32, 16, 4, 2).cuda()
x = torch.randn(2, 300, 32, device="cuda", requires_grad=True)
outs, grads = [], []
for impl in ("auto", "ref"):
    m.impl = impl
    m.zero_grad(); x.grad = None
    y = m(x); (y.square().mean()).backward()
    outs.append(y.detach()); grads.append([x.grad.clone()] + [p.grad.clone() for p in (m.B, m.C, m.dt_bias, m.A_log)])
err_f = (outs[0] - outs[1]).abs().max().item() / outs[1].abs().max().item()
err_b = max(((a - b).abs().max() / (b.abs().max() + 1e-12)).item() for a, b in zip(*grads))
print(f"relative max error  forward {err_f:.2e}  backward {err_b:.2e}")
with torch.autocast("cuda", dtype=torch.bfloat16):
    m.impl = "auto"
    yb = m(x)
print(f"bf16 autocast forward ok: {tuple(yb.shape)} {yb.dtype}")
ok = err_f < 1e-3 and err_b < 1e-2
print("LTI CUDA CHECK", "PASSED" if ok else "FAILED")
sys.exit(0 if ok else 1)
