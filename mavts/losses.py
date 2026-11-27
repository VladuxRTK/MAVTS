"""BCE + Dice on logits (no sigmoid/ReLU before the loss). Optional temporal term."""
from __future__ import annotations

import torch
import torch.nn.functional as F


def dice_loss(logits: torch.Tensor, target: torch.Tensor, eps: float = 1.0) -> torch.Tensor:
    p = torch.sigmoid(logits.float()).flatten(1)
    t = target.float().flatten(1)
    inter = (p * t).sum(1)
    return (1 - (2 * inter + eps) / (p.sum(1) + t.sum(1) + eps)).mean()


def temporal_loss(logits: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
    """Match the frame-to-frame change of the prediction to that of the ground truth
    (penalises flicker without rewarding a frozen prediction)."""
    if logits.shape[1] < 2:
        return logits.new_zeros(())
    p = torch.sigmoid(logits.float())
    dp = p[:, 1:] - p[:, :-1]
    dg = target[:, 1:].float() - target[:, :-1].float()
    return (dp - dg).abs().mean()


class SegLoss(torch.nn.Module):
    def __init__(self, bce=1.0, dice=1.0, temporal=0.0, pos_weight=None):
        super().__init__()
        self.w_bce, self.w_dice, self.w_temp = bce, dice, temporal
        self.pos_weight = pos_weight

    def forward(self, logits, target):
        """logits, target: (B,T,1,H,W)."""
        B, T = logits.shape[:2]
        lf, tf = logits.float().flatten(0, 1), target.float().flatten(0, 1)
        pw = None if self.pos_weight is None else torch.tensor(self.pos_weight, device=logits.device)
        l_bce = F.binary_cross_entropy_with_logits(lf, tf, pos_weight=pw)
        l_dice = dice_loss(lf, tf)
        l_temp = temporal_loss(logits, target) if self.w_temp > 0 else logits.new_zeros(())
        total = self.w_bce * l_bce + self.w_dice * l_dice + self.w_temp * l_temp
        return total, {"bce": l_bce.detach().item(), "dice": l_dice.detach().item(),
                       "temporal": float(l_temp.detach()), "loss": total.detach().item()}
