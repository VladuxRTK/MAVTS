#!/usr/bin/env python
"""CPU smoke test. Checks that everything runs and that the model can actually learn.
Uses the slow reference Mamba, so images are tiny.  python scripts/smoke_test.py
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import torch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mavts.losses import SegLoss                                   # noqa: E402
from mavts.metrics import db_eval_boundary, db_eval_iou, evaluate_sequence  # noqa: E402
from mavts.models.mamba_block import MambaRef                      # noqa: E402
from mavts.models.mavts import build_model, param_breakdown        # noqa: E402
from mavts.utils import load_config                                # noqa: E402

torch.set_num_threads(2)
OK = []


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)
    OK.append(msg)
    print("  ok:", msg, flush=True)


def test_mamba_ref():
    print("[1] reference Mamba")
    torch.manual_seed(0)
    m = MambaRef(16)
    names = sorted(n for n, _ in m.named_parameters())
    check(names == sorted(["in_proj.weight", "conv1d.weight", "conv1d.bias", "x_proj.weight", "dt_proj.weight",
                           "dt_proj.bias", "A_log", "D", "out_proj.weight"]), "parameter names match mamba_ssm")
    x = torch.randn(2, 20, 16)
    y = m(x)
    check(y.shape == x.shape, "shape preserved")
    x2 = x.clone(); x2[:, 12:] += 5.0
    y2 = m(x2)
    check(torch.allclose(y[:, :12], y2[:, :12], atol=1e-5) and not torch.allclose(y[:, 12:], y2[:, 12:]),
          "scan is causal (future tokens do not change the past)")


def test_flow_utils():
    print("[2b] flow utilities + trajectory permutation")
    from mavts.flow import chain_flows, resize_flow, trajectory_permutation
    a = np.zeros((2, 10, 12), np.float32); a[0] = 2; a[1] = -1
    b = np.zeros((2, 10, 12), np.float32); b[0] = 1; b[1] = 3
    c = chain_flows([a, b])
    check(np.allclose(c[:, 2:-2, 3:-3], np.array([3, 2])[:, None, None]), "composition of constant flows = sum")
    r = resize_flow(a, (20, 6))
    check(np.allclose(r[0], 1.0) and np.allclose(r[1], -2.0), "resize rescales flow vectors")
    B, T, h, w = 2, 3, 4, 5
    p = trajectory_permutation(None, B, T, h, w)
    check(p[0, :6].tolist() == [0, 20, 40, 1, 21, 41], "tube order: same pixel over time, then next pixel")
    f = torch.zeros(B, T, 2, h, w); f[:, :, 0] = -1          # object moves 1 token right per frame
    p = trajectory_permutation(f, B, T, h, w, (h, w))
    check(p[0, :9].tolist() == [0, 20, 21, 40, 41, 42, 1, 22, 43], "trajectory order follows a translation")
    f = torch.randn(B, 4, 2, 8, 12) * 5
    p = trajectory_permutation(f, B, 4, 4, 6, (8, 12))
    check(all(torch.equal(p[i].sort().values, torch.arange(4 * 24)) for i in range(B)),
          "random flow still gives a valid permutation")
    p0 = trajectory_permutation(torch.zeros(B, T, 2, 8, 10), B, T, 4, 5, (8, 10))
    check(torch.equal(p0, trajectory_permutation(None, B, T, 4, 5)), "zero flow trajectory == tube")


def test_flow_augmentation():
    print("[2c] flow stays consistent with frames under scale/crop/flip")
    from scipy.ndimage import gaussian_filter
    from mavts.data.transforms import TrainClipTransform, MEAN, STD
    from mavts.flow import warp_field
    rng = np.random.default_rng(0)
    H0, W0, dx, dy, T = 72, 108, 3, 1, 3
    tex = gaussian_filter(rng.random((H0 + 20, W0 + 20, 3)), (2, 2, 0))
    tex = ((tex - tex.min()) / (tex.max() - tex.min()) * 255).astype(np.uint8)
    imgs = [Image.fromarray(tex[10 - dy * k:10 - dy * k + H0, 10 - dx * k:10 - dx * k + W0]) for k in range(T)]
    masks = [np.zeros((H0, W0), bool)] * T
    flows = np.zeros((T, 2, H0 // 2, W0 // 2), np.float32)   # stored at half resolution
    flows[1:, 0], flows[1:, 1] = -dx / 2, -dy / 2              # content moved (+dx,+dy): backward = -(dx,dy)
    tf = TrainClipTransform((48, 64), scale=(1.25, 1.25), hflip=1.0, color=0.0)
    x, _, f = tf(imgs, masks, np.random.default_rng(1), flows)
    rgb = x.numpy() * STD[None, :, None, None] + MEAN[None, :, None, None]
    err_flow = np.abs(warp_field(rgb[0], f[1].numpy()) - rgb[1])[:, 4:-4, 4:-4].mean()
    err_zero = np.abs(rgb[0] - rgb[1])[:, 4:-4, 4:-4].mean()
    print(f"  warp error with flow {err_flow:.4f} vs without {err_zero:.4f}")
    check(err_flow < 0.35 * err_zero, "augmented flow warps frame t-1 onto frame t")


def test_variants():
    print("[2] all variants: forward/backward + parameter counts at paper size")
    cfg = load_config(None)
    counts = {}
    combos = [(s, False) for s in ("spatiotemporal", "spatial", "tube", "trajectory")] + [("spatiotemporal", True)]
    for mixer in ["mamba", "identity", "conv", "attention"]:
        for scan, fin in combos:
            mc = dict(cfg["model"], mixer=mixer, scan=scan, flow_input=fin, mamba_impl="ref")
            torch.manual_seed(0)
            model = build_model(mc)
            tag = f"{mixer}/{scan}" + ("+flow" if fin else "")
            x = torch.randn(2, 3, 3, 22, 30)            # odd size on purpose (padding path)
            fl = torch.randn(2, 3, 2, 22, 30) * 2 if model.needs_flow else None
            out = model(x, fl)
            check(out.shape == (2, 3, 1, 22, 30), f"{tag}: output shape")
            out.mean().backward()
            nograd = [n for n, p in model.named_parameters() if p.grad is None]
            check(not nograd, f"{tag}: all params receive gradients")
            counts[tag] = param_breakdown(model)
    from mavts.flow import hstack_permutation
    hp = hstack_permutation(1, 2, 2, 3)[0].tolist()     # T=2, h=2, w=3; flat index = t*6 + y*3 + x
    check(hp == [0, 1, 2, 6, 7, 8, 3, 4, 5, 9, 10, 11], "hstack order (STDDNet): row, then frame, then column")
    for scan in ("dualtraj", "dualraster", "dualtube", "bidir", "hstack"):
        torch.manual_seed(0)
        model = build_model(dict(cfg["model"], scan=scan, mamba_impl="ref"))
        fl = torch.randn(2, 3, 2, 22, 30) * 2 if model.needs_flow else None
        out = model(torch.randn(2, 3, 3, 22, 30), fl)
        out.mean().backward()
        check(out.shape == (2, 3, 1, 22, 30) and all(p.grad is not None for p in model.parameters()),
              f"mamba/{scan}: forward/backward, all params get gradients")
        counts[f"mamba/{scan}"] = param_breakdown(model)
    check(counts["mamba/dualtube"]["total"] == counts["mamba/bidir"]["total"] == counts["mamba/dualtraj"]["total"]
          and counts["mamba/hstack"]["total"] == counts["mamba/spatiotemporal"]["total"],
          "literature orders: dualtube / bidir match the two-branch size, hstack matches the single-branch size")
    check(counts["mamba/dualtraj"]["total"] == counts["mamba/dualraster"]["total"]
          and counts["mamba/dualtraj"]["mixers"] == 2 * counts["mamba/spatiotemporal"]["mixers"] - 4 * 224,  # LN+BN shared
          "dualraster is an exact parameter-matched control for dualtraj (2 Mamba branches)")
    mix = {k: v["mixers"] for k, v in counts.items()}
    print("  mixer params:", mix)
    m = mix["mamba/spatiotemporal"]
    for k in ("conv/spatiotemporal", "attention/spatiotemporal", "conv/trajectory", "attention/trajectory"):
        check(abs(mix[k] - m) / m < 0.03, f"{k} parameter-matched to mamba (within 3%)")
    check(mix["identity/spatiotemporal"] == 0, "identity has no mixer params")
    print("  totals:", {k: v["total"] for k, v in counts.items()})
    return counts


def test_logits_can_be_negative():
    print("[3] old bug: logits must be able to go negative (background)")
    cfg = load_config(None)
    torch.manual_seed(0)
    model = build_model(dict(cfg["model"], mamba_impl="ref")).train()   # batch statistics
    with torch.no_grad():
        out = model(torch.randn(2, 2, 3, 16, 16))
    check(out.min() < 0 and out.max() > 0, "logits take both signs at init")


def test_metrics():
    print("[4] metrics")
    g = np.zeros((48, 64), bool); g[10:30, 20:40] = True
    check(db_eval_iou(g, g) == 1.0 and abs(db_eval_boundary(g, g) - 1) < 1e-9, "perfect = 1")
    check(db_eval_iou(np.zeros_like(g), np.zeros_like(g)) == 1.0, "both empty J = 1 (DAVIS convention)")
    check(db_eval_iou(np.zeros_like(g), g) == 0.0 and db_eval_boundary(np.zeros_like(g), g) == 0.0, "empty pred = 0")
    sh = np.roll(g, 1, axis=1)
    check(0.9 < db_eval_boundary(sh, g) <= 1.0 and db_eval_iou(sh, g) < 1, "1px shift: F tolerant, J not")
    # moving object; constant prediction must not look 'stable and good'
    T = 10
    gts = np.zeros((T, 48, 64), bool)
    for t in range(T):
        gts[t, 10:30, 2 + 4 * t:22 + 4 * t] = True
    const = np.repeat(gts[:1], T, 0)
    r_const = evaluate_sequence(const, gts)
    r_gt = evaluate_sequence(gts.copy(), gts)
    check(r_const["T_self"] == 1.0, "constant prediction gets T_self = 1 (why T_self alone is misleading)")
    check(r_const["flicker_err"] > 0.3 and r_gt["flicker_err"] == 0.0, "flicker_err penalises frozen output, 0 for GT")
    rng = np.random.default_rng(0)
    noisy = gts ^ (rng.random(gts.shape) < 0.05)
    check(evaluate_sequence(noisy, gts)["flicker_err"] > 0.05, "flicker_err penalises flickering output")


def synthetic_batch(B, T, H, W, rng):
    x = rng.normal(0, 0.3, (B, T, 3, H, W)).astype(np.float32)
    y = np.zeros((B, T, 1, H, W), np.float32)
    for b in range(B):
        s = rng.integers(5, 9); r0, c0 = rng.integers(0, H - s), rng.integers(0, W - s)
        dr, dc = rng.integers(-1, 2), rng.integers(-1, 2)
        col = rng.normal(0, 1, 3)
        for t in range(T):
            r = int(np.clip(r0 + dr * t, 0, H - s)); c = int(np.clip(c0 + dc * t, 0, W - s))
            x[b, t, :, r:r + s, c:c + s] += col[:, None, None] + 1.0
            y[b, t, 0, r:r + s, c:c + s] = 1
    return torch.from_numpy(x), torch.from_numpy(y)


def test_learning():
    print("[5] learning on synthetic moving squares (mamba, ref impl)")
    cfg = load_config(None)
    torch.manual_seed(0)
    rng = np.random.default_rng(0)
    model = build_model(dict(cfg["model"], mamba_impl="ref"))
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
    crit = SegLoss()
    xv, yv = synthetic_batch(4, 3, 20, 20, np.random.default_rng(123))
    losses = []
    for it in range(80):
        x, y = synthetic_batch(4, 3, 20, 20, rng)
        model.train()
        loss, _ = crit(model(x), y)
        opt.zero_grad(); loss.backward(); opt.step()
        losses.append(loss.item())
    model.eval()
    with torch.no_grad():
        p = (model(xv) > 0).numpy()[:, :, 0]
    J = np.mean([db_eval_iou(p[b, t], yv.numpy()[b, t, 0] > 0) for b in range(4) for t in range(3)])
    print(f"  loss {np.mean(losses[:5]):.3f} -> {np.mean(losses[-5:]):.3f}, held-out J = {J:.3f}")
    check(np.mean(losses[-5:]) < 0.6 * np.mean(losses[:5]), "loss decreases substantially")
    check(J > 0.5, "held-out J > 0.5 on synthetic data")


def make_fake_davis(root: Path, H=48, W=80):
    rng = np.random.default_rng(0)
    pal = [0, 0, 0, 128, 0, 0] + [0] * (256 * 3 - 6)
    seqs = {"train": ["aa", "bb", "cc"], "val": ["dd", "ee"]}
    for split, names in seqs.items():
        for n in names:
            (root / "JPEGImages/480p" / n).mkdir(parents=True)
            (root / "Annotations/480p" / n).mkdir(parents=True)
            r0, c0 = rng.integers(8, 20), rng.integers(8, 30)
            for t in range(12):
                img = rng.integers(0, 60, (H, W, 3)).astype(np.uint8)
                m = np.zeros((H, W), np.uint8)
                yy, xx = np.ogrid[:H, :W]
                circ = (yy - r0) ** 2 + (xx - c0 - 2 * t) ** 2 < 64
                img[circ] = [220, 180, 40]; m[circ] = 1      # palette index 1 (luminance would be 38!)
                Image.fromarray(img).save(root / "JPEGImages/480p" / n / f"{t:05d}.jpg", quality=95)
                pm = Image.fromarray(m, mode="P"); pm.putpalette(pal)
                pm.save(root / "Annotations/480p" / n / f"{t:05d}.png")
        (root / "ImageSets/2016").mkdir(parents=True, exist_ok=True)
        (root / "ImageSets/2016" / f"{split}.txt").write_text("\n".join(names) + "\n")


def run(cmd, msg):
    r = subprocess.run([sys.executable, *map(str, cmd)], cwd=ROOT, capture_output=True, text=True)
    check(r.returncode == 0, msg + ("" if r.returncode == 0 else "\n" + r.stderr[-3000:]))
    return r


def make_fake_fbms(root: Path, H=60, W=90):
    """FBMS-like: frames <seq>_<n>.jpg (no zero padding), GroundTruth/<seq>_<nn>_gt.png every 3rd
    frame, WHITE background and two grey objects (must become one binary foreground)."""
    rng = np.random.default_rng(2)
    for v in ["cars1", "dogs2"]:
        d = root / "Testset" / v; (d / "GroundTruth").mkdir(parents=True)
        for t in range(12):
            img = rng.integers(0, 60, (H, W, 3)).astype(np.uint8)
            gt = np.full((H, W), 255, np.uint8)
            gt[10:25, 5 + 2 * t:20 + 2 * t] = 100; gt[35:50, 60 - t:75 - t] = 180
            img[gt < 255] = [210, 200, 60]
            Image.fromarray(img).save(d / f"{v}_{t + 1}.jpg")
            if t % 3 == 0:
                Image.fromarray(gt).save(d / "GroundTruth" / f"{v}_{t + 1:02d}_gt.png")


def make_fake_yto(root: Path, H=48, W=72):
    """YouTube-Objects-like: frames/<class>/<video>/, masks/<class>/<video>/ every 4th frame."""
    rng = np.random.default_rng(3)
    for c in ["cat", "car"]:
        for v in ["0001", "0002"]:
            fd = root / "frames" / c / v; md = root / "masks" / c / v
            fd.mkdir(parents=True); md.mkdir(parents=True)
            for t in range(9):
                img = rng.integers(0, 60, (H, W, 3)).astype(np.uint8)
                m = np.zeros((H, W), np.uint8); m[12:30, 10 + 3 * t:28 + 3 * t] = 255
                img[m > 0] = [60, 200, 220]
                Image.fromarray(img).save(fd / f"{t:05d}.jpg")
                if t % 4 == 0:
                    Image.fromarray(m).save(md / f"{t:05d}.png")


def make_fake_duts(root: Path, n=10):
    rng = np.random.default_rng(4)
    (root / "img").mkdir(parents=True); (root / "mask").mkdir(parents=True)
    for i in range(n):
        img = rng.integers(0, 60, (64, 80, 3)).astype(np.uint8)
        m = np.zeros((64, 80), np.uint8); m[16:44, 20:56] = 255
        img[m > 0] = [230, 120, 30]
        Image.fromarray(img).save(root / "img" / f"im{i}.jpg")
        Image.fromarray(m).save(root / "mask" / f"im{i}.png")


def test_end_to_end():
    print("[6] end-to-end: train.py -> evaluate.py -> make_tables.py on a fake DAVIS folder")
    tmp = Path(tempfile.mkdtemp())
    try:
        make_fake_davis(tmp / "DAVIS")
        from mavts.data.davis import DavisTrainClips, read_mask
        m = read_mask(tmp / "DAVIS/Annotations/480p/aa/00000.png")
        check(m.dtype == bool and m.sum() > 0, "palette PNG mask read as binary")
        ds = DavisTrainClips(tmp / "DAVIS", "train", 3, 2, (24, 40), 8)
        s = ds[0]
        check(s["frames"].shape == (3, 3, 24, 40) and set(np.unique(s["masks"].numpy())) <= {0.0, 1.0},
              "train clip shapes / binary masks")
        sets = ["data.root=" + str(tmp / "DAVIS"), "data.size=[24,40]", "data.clip_len=3",
                "data.samples_per_epoch=16", "data.num_workers=0", "model.mamba_impl=ref",
                "train.epochs=2", "train.batch_size=4", "train.eval_every=1", "train.warmup_epochs=1",
                "train.out_dir=" + str(tmp / "runs"), "eval.clip_len=4"]
        for seed in (0, 1):
            cmd = [sys.executable, str(ROOT / "train.py"), "--device", "cpu", "--set", *sets, f"train.seed={seed}"]
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            print("   ", r.stdout.strip().splitlines()[-1] if r.stdout else "", flush=True)
            check(r.returncode == 0, f"train.py seed {seed} runs" + ("" if r.returncode == 0 else "\n" + r.stderr[-3000:]))
        run0 = tmp / "runs" / "mamba_spatiotemporal_s0"
        res = json.loads((run0 / "eval_last.json").read_text())
        check(res["aggregate"]["n_sequences"] == 2, "eval_last.json has both val sequences")
        r = subprocess.run([sys.executable, str(ROOT / "train.py"), "--resume", str(run0), "--device", "cpu"],
                           cwd=ROOT, capture_output=True, text=True)
        check(r.returncode == 0, "resume of a finished run works")
        r = subprocess.run([sys.executable, str(ROOT / "evaluate.py"), "--ckpt", str(run0 / "last.pt"),
                            "--device", "cpu", "--save-png", str(tmp / "png")], cwd=ROOT, capture_output=True, text=True)
        check(r.returncode == 0, "evaluate.py runs" + ("" if r.returncode == 0 else "\n" + r.stderr[-3000:]))
        pngs = sorted((tmp / "png" / "dd").glob("*.png"))
        check(len(pngs) == 12 and Image.open(pngs[0]).size == (80, 48), "PNG export at original resolution")
        r = subprocess.run([sys.executable, str(ROOT / "benchmark.py"), "--device", "cpu", "--iters", "1",
                            "--warmup", "0", "--clip-len", "2", "--set", "model.mamba_impl=ref", "data.size=[24,40]"],
                           cwd=ROOT, capture_output=True, text=True)
        check(r.returncode == 0, "benchmark.py runs" + ("" if r.returncode == 0 else "\n" + r.stderr[-3000:]))
        # ---------------- optical flow + trajectory scan
        run([ROOT / "scripts/compute_flow.py", "--root", tmp / "DAVIS", "--size", "128", "192", "--model", "raft_small",
             "--no-pretrained", "--device", "cpu", "--iters", "2"], "compute_flow.py runs (random RAFT)")
        fl = np.load(tmp / "DAVIS/Flow/aa/00003.npy")
        check(fl.shape == (4, 128, 192) and fl.dtype == np.float16, "flow files have (4,H,W) float16 format")
        check(np.all(np.load(tmp / "DAVIS/Flow/aa/00000.npy")[:2] == 0), "first frame has zero backward flow")
        tsets = sets + ["model.scan=trajectory", "data.flow_root=" + str(tmp / "DAVIS/Flow"), "train.seed=0"]
        run([ROOT / "train.py", "--device", "cpu", "--set", *tsets], "train.py with scan=trajectory runs")
        run([ROOT / "train.py", "--device", "cpu", "--set", *sets, "model.mixer=identity", "model.flow_input=true",
             "data.flow_root=" + str(tmp / "DAVIS/Flow"), "train.seed=0"], "train.py with flow_input runs")
        run([ROOT / "train.py", "--device", "cpu", "--set", *sets, "model.scan=dualtraj",
             "data.flow_root=" + str(tmp / "DAVIS/Flow"), "train.seed=0", "train.epochs=1"],
            "train.py with scan=dualtraj runs")
        trun = tmp / "runs" / "mamba_trajectory_s0"
        check((trun / "eval_last.json").is_file() and (tmp / "runs/identity_spatiotemporal_flowin_s0").is_dir(),
              "run names encode scan / flow input")
        run([ROOT / "evaluate.py", "--ckpt", trun / "last.pt", "--device", "cpu"], "evaluate.py with flow runs")
        r = run([ROOT / "benchmark.py", "--device", "cpu", "--iters", "1", "--warmup", "0", "--clip-len", "2",
                 "--set", "model.mamba_impl=ref", "data.size=[24,40]", "model.scan=trajectory",
                 "--flow-timing", tmp / "DAVIS/Flow/_timing.json", "--out", tmp / "bench/mamba_trajectory.json"],
                "benchmark.py adds flow time")
        b = json.loads((tmp / "bench/mamba_trajectory.json").read_text())
        check(b["GMACs_per_frame"] > 0, "benchmark reports MACs per frame")
        check(b["ms_per_frame_incl_flow"] > b["ms_per_frame"], "FPS of trajectory variant includes flow time")

        # ---------------- natural cross-dataset sets: FBMS-like + YouTube-Objects-like
        make_fake_fbms(tmp / "fbms_raw")
        run([ROOT / "scripts/convert_to_davis_layout.py", "--frames", tmp / "fbms_raw/Testset", "--masks-inside",
             "GroundTruth", "--mask-suffix", "_gt", "--mask-mode", "border_bg", "--out", tmp / "FBMS",
             "--split", "test", "--preview", "2"], "convert FBMS-like (masks inside, number matching, white bg)")
        conv = sorted((tmp / "FBMS/Annotations/cars1").glob("*.png"))
        check([c.stem for c in conv] == ["00000", "00003", "00006", "00009"],
              "FBMS frames renamed in natural temporal order (1,2,..,10 not 1,10,11,2)")
        m0 = np.asarray(Image.open(conv[0])) > 0
        check(len(conv) == 4 and m0[15, 10] and m0[40, 62] and not m0[0, 0],
              "FBMS masks: sparse, both objects -> one foreground, white background -> 0")
        check(len(list((tmp / "FBMS/_preview").glob("*.jpg"))) >= 1, "conversion previews written")
        make_fake_yto(tmp / "yto_raw")
        run([ROOT / "scripts/convert_to_davis_layout.py", "--frames", tmp / "yto_raw/frames", "--masks",
             tmp / "yto_raw/masks", "--nested", "--out", tmp / "YTO", "--split", "test"], "convert YTO-like (nested classes)")
        check((tmp / "YTO/JPEGImages/cat__0001").is_dir(), "nested class names -> <class>__<video>")
        for d in ("FBMS", "YTO"):
            run([ROOT / "scripts/compute_flow.py", "--root", tmp / d, "--size", "128", "192", "--model", "raft_small",
                 "--no-pretrained", "--device", "cpu", "--iters", "2"], f"compute_flow.py on {d} (no 480p level)")

        # ---------------- standard protocol: DAVIS + DUTS pseudo-clips (with exact pan flow)
        make_fake_duts(tmp / "DUTS")
        psets = sets + ["model.scan=trajectory", "data.flow_root=" + str(tmp / "DAVIS/Flow"), "train.seed=0",
                        "data.samples_per_epoch=8", "data.saliency.samples_per_epoch=8",
                        f"data.saliency.image_dir=[{tmp / 'DUTS/img'}]", f"data.saliency.mask_dir=[{tmp / 'DUTS/mask'}]",
                        "train.out_dir=" + str(tmp / "runs_p"), "train.epochs=1"]
        r = run([ROOT / "train.py", "--config", ROOT / "configs/protocol.yaml", "--device", "cpu", "--set", *psets],
                "train.py with configs/protocol.yaml (DAVIS + DUTS, trajectory)")
        check("train clips/epoch=16" in r.stdout, "protocol mixes DAVIS and DUTS clips")

        # ---------------- eval_all: cross-dataset + robustness
        ev = ["eval_sets.davis16.root=" + str(tmp / "DAVIS"), "eval_sets.davis16.flow_root=" + str(tmp / "DAVIS/Flow"),
              "eval_sets.fbms.root=" + str(tmp / "FBMS"), "eval_sets.fbms.flow_root=" + str(tmp / "FBMS/Flow"),
              "eval_sets.ytobj.root=" + str(tmp / "YTO"), "eval_sets.ytobj.flow_root=" + str(tmp / "YTO/Flow"),
              "data.size=[24,40]"]
        run([ROOT / "scripts/eval_all.py", "--runs", tmp / "runs", "--device", "cpu", "--mamba-impl", "ref",
             "--robustness", "--alt-flow", tmp / "DAVIS/Flow", "--set", *ev], "eval_all.py (3 sets + robustness)")
        run([ROOT / "scripts/eval_all.py", "--runs", tmp / "runs", "--device", "cpu", "--mamba-impl", "ref",
             "--robustness", "--alt-flow", tmp / "DAVIS/Flow", "--clip-len", "4", "--set", *ev],
            "eval_all.py --clip-len 4 (main setting)")
        w4 = json.loads((trun / "xeval_davis16_w4.json").read_text())["aggregate"]["JF_mean"]
        c4 = json.loads((trun / "xeval_davis16_clip4.json").read_text())["aggregate"]["JF_mean"]
        check(abs(w4 - c4) < 1e-9 and (trun / "xeval_fbms_w4.json").is_file()
              and (trun / "xeval_davis16_zeroflow_w4.json").is_file(),
              "window-4 main evaluation = clip4 robustness result; all sets + flow tests at window 4")
        r = run([ROOT / "scripts/make_tables.py", "--runs", tmp / "runs", "--source", "xeval_davis16_w4"],
                "make_tables.py --source xeval_davis16_w4")
        check("source = xeval_davis16_w4" in r.stdout and "fbms_w4 J" in r.stdout
              and "davis16_zeroflow_w4" in r.stdout.split("Robustness")[1], "tables from the window-4 evaluation")
        r = run([ROOT / "scripts/compare.py", "--runs", tmp / "runs", "--ref", "mamba_spatiotemporal",
                 "--source", "xeval_davis16_w4", "--metric", "F", "--n-boot", "200"], "compare.py --metric F")
        yt = json.loads((trun / "xeval_ytobj.json").read_text())["aggregate"]
        check(set(yt["J_per_class"]) == {"cat", "car"} and np.isfinite(yt["J_class_mean"]),
              "YouTube-Objects: class-averaged J")
        fb = json.loads((trun / "xeval_fbms.json").read_text())["aggregate"]
        check(np.isfinite(fb["J_mean"]) and not np.isfinite(fb["F_mean"]), "FBMS: J only (F skipped)")
        check((trun / "xeval_davis16_zeroflow.json").is_file() and (trun / "xeval_davis16_altflow.json").is_file()
              and (run0 / "xeval_davis16_clip16.json").is_file() and not (run0 / "xeval_davis16_zeroflow.json").exists(),
              "robustness files (flow tests only for flow models)")
        (tmp / "attr.yml").write_text("sequences:\n  - {name: dd, attributes: [FM, OCC]}\n  - {name: ee, attributes: [FM]}\n")
        r = run([ROOT / "scripts/compare.py", "--runs", tmp / "runs", "--ref", "mamba_spatiotemporal",
                 "--attributes", tmp / "attr.yml", "--n-boot", "200"], "compare.py (paired stats + attributes)")
        check("Wilcoxon" in r.stdout and "FM (n=2)" in r.stdout, "compare.py prints tests and per-attribute table")
        run([ROOT / "scripts/compare.py", "--runs", tmp / "runs", "--ref", "mamba_spatiotemporal",
             "--source", "xeval_ytobj", "--n-boot", "200"], "compare.py on a cross-dataset source")

        r = run([ROOT / "scripts/make_tables.py", "--runs", tmp / "runs", "--bench", tmp / "bench"],
                "make_tables.py runs")
        check("±" in r.stdout, "make_tables.py aggregates seeds")
        check("Cross-dataset" in r.stdout and "Robustness" in r.stdout and "ytobj J(class)" in r.stdout,
              "make_tables.py prints cross-dataset and robustness tables")
        print(r.stdout)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    test_mamba_ref()
    test_metrics()
    test_logits_can_be_negative()
    test_flow_utils()
    test_flow_augmentation()
    counts = test_variants()
    test_learning()
    test_end_to_end()
    print(f"\nALL {len(OK)} CHECKS PASSED")
