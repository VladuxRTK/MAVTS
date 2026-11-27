#!/usr/bin/env python
"""Train MAVTS (or an ablation variant) on DAVIS 2016.

  python train.py --config configs/base.yaml --set model.mixer=mamba train.seed=0
  python train.py --resume runs/mamba_spatiotemporal_s0      # continue an interrupted run
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
import time
from pathlib import Path

import torch
import yaml
from torch.utils.data import ConcatDataset, DataLoader

from mavts.data.davis import DavisEvalSequences, DavisTrainClips, ImageSaliencyClips
from mavts.losses import SegLoss
from mavts.models.mavts import build_model, param_breakdown
from mavts.utils import (amp_context, dump_json, evaluate_model, flow_root_for, load_config, run_name,
                         seed_everything, strip_per_frame)


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/base.yaml")
    ap.add_argument("--set", nargs="*", default=[], help="key=value overrides")
    ap.add_argument("--resume", default=None, help="run directory to resume (uses its config.yaml)")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--max-steps", type=int, default=None, help="debug: stop after N optimizer steps")
    return ap.parse_args()


def make_scheduler(opt, total_steps, warmup_steps, base_lr, min_lr):
    def f(step):
        if step < warmup_steps:
            return (step + 1) / max(warmup_steps, 1)
        p = (step - warmup_steps) / max(total_steps - warmup_steps, 1)
        return (min_lr + 0.5 * (base_lr - min_lr) * (1 + math.cos(math.pi * min(p, 1.0)))) / base_lr
    return torch.optim.lr_scheduler.LambdaLR(opt, f)


def split_clips(x, y, fl, T, n, gen):
    """Variable clip length with a constant number of frames per step: clips of length Tmax are cut into
    Tmax//T sub-clips of length T, and n of them are drawn at random (n*T = frames per step).
    The backward flow of the first frame of each sub-clip is ignored by the model (flow[:, 0] = 0)."""
    Bm, Tm = x.shape[:2]
    if T == Tm and n == Bm:
        return x, y, fl
    k = Tm // T
    cut = lambda t: None if t is None else t[:, :k * T].reshape(Bm * k, T, *t.shape[2:])
    x, y, fl = cut(x), cut(y), cut(fl)
    idx = torch.randperm(x.shape[0], generator=gen)[:n].to(x.device)
    return x[idx], y[idx], (None if fl is None else fl[idx])


def param_groups(model, wd, lr, backbone_lr_mult=1.0):
    """AdamW groups; with a pre-trained backbone its stages get lr * backbone_lr_mult."""
    pre = getattr(model, "backbone", "none") != "none"
    groups = {}
    for n, p in model.named_parameters():
        if not p.requires_grad:
            continue
        nd = p.ndim <= 1 or n.endswith("A_log") or n.endswith(".D")
        bb = pre and n.split(".")[0] in ("stage1", "stage2", "stage3")
        groups.setdefault((nd, bb), []).append(p)
    return [{"params": ps, "weight_decay": 0.0 if nd else wd, "lr": lr * (backbone_lr_mult if bb else 1.0)}
            for (nd, bb), ps in sorted(groups.items())]


def main():
    args = parse()
    if args.resume:
        run_dir = Path(args.resume)
        cfg = yaml.safe_load((run_dir / "config.yaml").read_text())
    else:
        cfg = load_config(args.config, args.set)
        run_dir = Path(cfg["train"]["out_dir"]) / run_name(cfg)
        if (run_dir / "last.pt").exists():
            sys.exit(f"{run_dir} already has a checkpoint. Use --resume {run_dir} or another run_name.")
        run_dir.mkdir(parents=True, exist_ok=True)
        (run_dir / "config.yaml").write_text(yaml.safe_dump(cfg, sort_keys=False))

    tc, dc, mc = cfg["train"], cfg["data"], cfg["model"]
    device = torch.device(args.device)
    seed_everything(tc["seed"])
    if device.type == "cuda":
        torch.backends.cudnn.benchmark = True
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True

    # ---------------- data
    flow_root = flow_root_for(cfg)
    train_sets = [DavisTrainClips(dc["root"], dc["train_split"], dc["clip_len"], dc["max_stride"], dc["size"],
                                  dc["samples_per_epoch"], dc.get("train_split_file"), aug=dc.get("aug"),
                                  flow_root=flow_root)]
    sal = dc.get("saliency", {})
    if sal.get("enabled"):
        train_sets.append(ImageSaliencyClips(sal["image_dir"], sal["mask_dir"], dc["clip_len"], dc["size"],
                                             sal["samples_per_epoch"], aug=dc.get("aug"),
                                             with_flow=flow_root is not None, pan_ref_len=sal.get("pan_ref_len")))
    train_ds = ConcatDataset(train_sets)
    g = torch.Generator().manual_seed(tc["seed"])
    loader = DataLoader(train_ds, batch_size=tc["batch_size"], shuffle=True, num_workers=dc["num_workers"],
                        pin_memory=device.type == "cuda", drop_last=True, generator=g,
                        persistent_workers=dc["num_workers"] > 0)
    val_ds = DavisEvalSequences(dc["root"], dc["val_split"], dc["size"], flow_root=flow_root)
    print(f"train clips/epoch={len(train_ds)}  train seqs={len(train_sets[0].seqs)}  val seqs={len(val_ds)}")

    # ---------------- model / optim
    model = build_model(mc).to(device)
    if tc.get("channels_last"):
        model = model.to(memory_format=torch.channels_last)
    pb = param_breakdown(model)
    print("params:", pb)
    dump_json(pb, run_dir / "params.json")
    criterion = SegLoss(**cfg["loss"])
    opt = torch.optim.AdamW(param_groups(model, tc["weight_decay"], tc["lr"], tc.get("backbone_lr_mult", 1.0)),
                            lr=tc["lr"], betas=(0.9, 0.999))
    steps_per_epoch = len(loader) // tc["grad_accum"]
    total = steps_per_epoch * tc["epochs"]
    sched = make_scheduler(opt, total, steps_per_epoch * tc["warmup_epochs"], tc["lr"], tc["min_lr"])
    scaler = torch.amp.GradScaler("cuda", enabled=(tc["amp"] == "fp16" and device.type == "cuda"))

    start_epoch, best, step = 0, -1.0, 0
    if (run_dir / "last.pt").exists():
        ck = torch.load(run_dir / "last.pt", map_location=device, weights_only=False)
        model.load_state_dict(ck["model"]); opt.load_state_dict(ck["opt"]); sched.load_state_dict(ck["sched"])
        scaler.load_state_dict(ck["scaler"])
        start_epoch, best, step = ck["epoch"] + 1, ck["best"], ck["step"]
        torch.set_rng_state(ck["rng_cpu"])
        if device.type == "cuda" and ck.get("rng_cuda") is not None:
            torch.cuda.set_rng_state_all(ck["rng_cuda"])
        print(f"resumed from epoch {ck['epoch']} (best JF={best:.4f})")

    log_path = run_dir / "log.csv"
    fields = ["epoch", "step", "lr", "loss", "bce", "dice", "temporal", "time_s",
              "J_mean", "F_mean", "JF_mean", "flicker_err", "T_self"]
    if not log_path.exists():
        with open(log_path, "w", newline="") as f:
            csv.DictWriter(f, fieldnames=fields).writeheader()

    ecfg = cfg["eval"]
    # optional: variable training clip length, e.g. train.var_clip=[2,4,8] with data.clip_len=8 and
    # train.frames_per_step=32 (= batch 8 x 4 frames of the fixed-length protocol: same compute per step)
    var_clip = tc.get("var_clip")
    if var_clip:
        assert all(dc["clip_len"] % t == 0 for t in var_clip), "data.clip_len must be a multiple of every var_clip"
        fps = tc.get("frames_per_step", 32)
        assert all(fps % t == 0 and fps // t <= tc["batch_size"] * (dc["clip_len"] // t) for t in var_clip), \
            "batch_size * clip_len too small for frames_per_step"
        vgen = torch.Generator().manual_seed(1000 + tc["seed"] + 7919 * start_epoch)
        print(f"variable clip length {var_clip}, {fps} frames per step")
    for epoch in range(start_epoch, tc["epochs"]):
        for d in train_sets:
            d.set_epoch(epoch)
        model.train()
        t0, agg, nb = time.time(), {"loss": 0.0, "bce": 0.0, "dice": 0.0, "temporal": 0.0}, 0
        opt.zero_grad(set_to_none=True)
        for it, batch in enumerate(loader):
            x = batch["frames"].to(device, non_blocking=True)
            y = batch["masks"].to(device, non_blocking=True)
            fl = batch["flow"].to(device, non_blocking=True) if "flow" in batch else None
            if var_clip:
                Tn = var_clip[int(torch.randint(len(var_clip), (1,), generator=vgen))]
                x, y, fl = split_clips(x, y, fl, Tn, fps // Tn, vgen)
            with amp_context(device, tc["amp"]):
                logits = model(x, fl)
            loss, parts = criterion(logits.float(), y)
            if not torch.isfinite(loss):
                raise FloatingPointError(f"non-finite loss at epoch {epoch} it {it}: {parts}")
            scaler.scale(loss / tc["grad_accum"]).backward()
            if (it + 1) % tc["grad_accum"] == 0:
                scaler.unscale_(opt)
                torch.nn.utils.clip_grad_norm_(model.parameters(), tc["grad_clip"])
                scaler.step(opt); scaler.update()
                opt.zero_grad(set_to_none=True)
                sched.step()            # once per optimizer step, nowhere else
                step += 1
            for k in agg:
                agg[k] += parts[k]
            nb += 1
            if (it + 1) % tc["log_every"] == 0:
                print(f"ep {epoch} it {it + 1}/{len(loader)} loss {agg['loss'] / nb:.4f} "
                      f"lr {opt.param_groups[0]['lr']:.2e}", flush=True)
            if args.max_steps and step >= args.max_steps:
                break

        row = {"epoch": epoch, "step": step, "lr": opt.param_groups[0]["lr"],
               **{k: v / max(nb, 1) for k, v in agg.items()}, "time_s": round(time.time() - t0, 1)}

        last_epoch = epoch == tc["epochs"] - 1 or (args.max_steps and step >= args.max_steps)
        if (epoch + 1) % tc["eval_every"] == 0 or last_epoch:
            _, res = evaluate_model(model, val_ds, device, ecfg["clip_len"], ecfg["overlap"], ecfg["amp"],
                                    ecfg["exclude_first_last"])
            row.update({k: res[k] for k in ("J_mean", "F_mean", "JF_mean", "flicker_err", "T_self")})
            if res["JF_mean"] > best:
                best = res["JF_mean"]
                torch.save({"model": model.state_dict(), "cfg": cfg, "epoch": epoch, "val": res}, run_dir / "best.pt")
        print(" | ".join(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}" for k, v in row.items()), flush=True)
        with open(log_path, "a", newline="") as f:
            csv.DictWriter(f, fieldnames=fields).writerow(row)
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(),
                    "scaler": scaler.state_dict(), "epoch": epoch, "best": best, "step": step, "cfg": cfg,
                    "rng_cpu": torch.get_rng_state(),
                    "rng_cuda": torch.cuda.get_rng_state_all() if device.type == "cuda" else None},
                   run_dir / "last.pt")
        if args.max_steps and step >= args.max_steps:
            break

    # ---------------- final evaluation on DAVIS16 val.
    # DAVIS16 has no public labelled test set, so val is the reporting split. To avoid
    # selecting on the reporting split, the PAPER should use eval_last.json (fixed
    # schedule, final weights). eval_best.json is kept only for reference.
    for tag in ("last", "best"):
        ck = torch.load(run_dir / f"{tag}.pt", map_location=device, weights_only=False)
        model.load_state_dict(ck["model"])
        per_seq, res = evaluate_model(model, val_ds, device, ecfg["clip_len"], ecfg["overlap"], ecfg["amp"],
                                      ecfg["exclude_first_last"])
        dump_json({"aggregate": res, "epoch": ck["epoch"], "params": pb,
                   "per_sequence": strip_per_frame(per_seq)}, run_dir / f"eval_{tag}.json")
        print(f"FINAL [{tag}, epoch {ck['epoch']}]: " +
              " ".join(f"{k}={v:.4f}" for k, v in res.items() if isinstance(v, float)), flush=True)


if __name__ == "__main__":
    main()
