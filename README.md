# Does the Scan Order Matter? Token serialization for Mamba-based video object segmentation

Code, result files and evaluation scripts for the paper

> V.-C. Ionete, C. Marșavina. *Does the Scan Order Matter? A Controlled Study of Token Serialization for
> Mamba-Based Video Object Segmentation.* *Applied Sciences* 2027 (accepted)

A state-space layer such as Mamba processes a video as a 1D token sequence, so the order of the tokens decides
which ones are neighbours during the scan. This repository trains one fixed encoder–decoder for unsupervised video
object segmentation (UVOS) and changes **only** the permutation applied before each state-space layer:

| order (`model.scan`) | sequence |
|---|---|
| `spatial` | each frame separately (no temporal context) |
| `spatiotemporal` | raster scan of the whole clip, frame after frame |
| `tube` | the same pixel location through time, then the next location |
| `trajectory` | tokens grouped along optical-flow trajectories (anchor = position in frame 0) |
| `dualtraj` | two branches summed: raster + trajectory |
| `dualraster` | two raster branches (capacity control for `dualtraj`) |
| `bidir` | raster forward + backward (Vision Mamba / VideoMamba) |
| `hstack` | frames concatenated horizontally (STDDNet order) |
| `dualtube` | raster + tube branches (Vivim order) |

Controls: flow given as input (`model.flow_input=true`), a parameter-matched 1D convolution on the same order
(`model.mixer=conv`), a non-selective state-space layer with input-independent Δ, B, C (`model.mixer=lti`), a
mixer-free CNN (`identity`), a 3D convolution and window attention. An ImageNet-pre-trained ResNet-18 encoder can
replace the small encoder (`model.backbone=resnet18`).

## Results

All numbers in the paper are produced by the scripts below from the files in [`results/`](results):

- `results/runs_protocol/<run>/` and `results/runs_resnet18/<run>/`: one folder per training run (variant × seed)
  with `config.yaml`, `params.json`, `log.csv`, `eval_last.json` and `xeval_<dataset>[_<setting>].json`
  (per-sequence scores);
- `results/stats/`: paired statistics (bootstrap CI, Wilcoxon, Holm), motion analysis;
- `results/davis17_new_sequences.txt`: the ten DAVIS 2017 validation videos that are not in DAVIS 2016;
- `results/bench_w4/`: parameters, MACs, FPS and memory at the main inference window.

## Installation

Tested on Ubuntu with an NVIDIA RTX 6000 Ada Generation, Python 3.11, PyTorch 2.11.0 (CUDA 12.8),
`mamba-ssm` 2.3.2.post1 and `causal-conv1d` 1.7.0.

```bash
conda create -n mavts python=3.11 -y && conda activate mavts
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128   # match your driver
pip install -r requirements.txt
pip install causal-conv1d mamba-ssm --no-build-isolation
python -c "from mamba_ssm import Mamba; print('mamba ok')"
python scripts/smoke_test.py          # CPU test of the whole pipeline; must end with "ALL ... CHECKS PASSED"
python scripts/check_lti_cuda.py      # GPU: the non-selective layer matches its reference implementation
```

Without `mamba-ssm` the code falls back to a pure-PyTorch reference implementation, which is correct but far too
slow for training.

## Data

| dataset | role | expected location |
|---|---|---|
| DAVIS 2016 (480p, 30 train / 20 val) | training + main test | `/data/DAVIS` with `JPEGImages/480p`, `Annotations/480p`, `ImageSets` |
| DUTS-TR + DUTS-TE | training (75% of clips, as pseudo-clips with a random pan) | `/data/DUTS/DUTS-TR/DUTS-TR-{Image,Mask}`, same for TE |
| SegTrack v2 (14 videos) | test only | `/data/SegTrackv2` after conversion |
| FBMS-59 test (30 videos) | test only | `/data/FBMS` after conversion |
| DAVIS 2017 val (480p, 30 videos, unsupervised-track annotations) | test only | `/data/DAVIS17` (unpacked by `scripts/queue_davis17.sh`) |

Use the DAVIS **2016** annotations for training and the main test. SegTrack v2 and FBMS are converted to the DAVIS layout; check the overlays in
`<out>/_preview` (red = object) after every conversion.

```bash
# SegTrack v2: object sub-folders are merged; some videos store masks with a white background
python scripts/convert_to_davis_layout.py --frames SegTrackv2/JPEGImages --masks SegTrackv2/GroundTruth \
    --mask-mode border_bg --out /data/SegTrackv2 --split test --preview 20
# FBMS test set: label maps; the background is the label dominating the border, except for marple2,
# whose ground truth labels three background regions separately (parallax): there the objects are 26 and 255
python scripts/convert_to_davis_layout.py --frames FBMS/Testset --masks-inside GroundTruth --mask-suffix _gt \
    --mask-mode border_bg --fg-values marple2=26,255 --out /data/FBMS --split test --preview 30
```

Optical flow (RAFT, at the network resolution 240×432), once per dataset:

```bash
python scripts/compute_flow.py --root /data/DAVIS --out /data/DAVIS/Flow
python scripts/compute_flow.py --root /data/DAVIS --out /data/DAVIS/Flow_small --model raft_small   # robustness
python scripts/compute_flow.py --root /data/FBMS --out /data/FBMS/Flow
python scripts/compute_flow.py --root /data/SegTrackv2 --out /data/SegTrackv2/Flow
```

## Training and evaluation

One run:

```bash
python train.py --config configs/protocol.yaml --set data.root=/data/DAVIS data.flow_root=/data/DAVIS/Flow \
    model.mixer=mamba model.scan=trajectory train.seed=0 train.out_dir=runs_protocol
python evaluate.py --ckpt runs_protocol/mamba_trajectory_s0/last.pt --clip-len 4 --overlap 1
```

The whole study (flow → all variants × 3 seeds → cross-dataset and robustness evaluation → timing → tables),
resumable, in `tmux`:

```bash
DATA=/data/DAVIS DUTS=/data/DUTS FBMS=/data/FBMS PARALLEL=2 bash scripts/run_all.sh
VARIANTS="lti:trajectory lti:spatiotemporal mamba:trajectory+varT mamba:dualtraj+varT mamba:spatiotemporal+varT" \
    PARALLEL=2 bash scripts/run_all.sh                # controls and variable clip length
bash scripts/queue_backbone.sh                         # ImageNet ResNet-18 encoder (runs_resnet18/)
```

DAVIS 2017 (evaluation of the trained models only; objects merged into one foreground mask):

```bash
bash scripts/queue_davis17.sh DAVIS-2017-trainval-480p.zip DAVIS-2017-Unsupervised-trainval-480p.zip
```

Variant syntax for `run_all.sh`: `mixer:scan[+flow][+varT]`. The exact experiment sequences used for the paper are
in `scripts/queue_*.sh`.

Main protocol details: 100 epochs × 2,000 clips of 4 frames (25% DAVIS, 75% DUTS pseudo-clips), batch 8, AdamW
(lr 1e-3, weight decay 0.01), 3-epoch warm-up and cosine decay, bfloat16, BCE + Dice loss, input 240×432, no
pre-training. The **last-epoch** checkpoint is always reported (no selection on the validation set). The main
inference setting uses windows of 4 frames (the training length) with one overlapping frame.

## Statistics and tables

```bash
bash scripts/round3_stats.sh                        # paired comparisons, fixed Holm families -> stats/ALL_STATS.md
python scripts/varT_stats.py --runs runs_protocol   # variable vs fixed clip length (Holm over 9 comparisons)
python scripts/motion_analysis.py --runs runs_protocol --out stats/motion_analysis   # exploratory
python scripts/make_tables.py --runs runs_protocol --source xeval_davis16_w4 --bench bench_w4
python benchmark.py --set model.mixer=mamba model.scan=trajectory --clip-len 4 \
    --flow-timing /data/DAVIS/Flow/_timing.json      # params, GMACs, FPS (incl. optical flow), memory
```

Paired comparisons average each sequence over the three seeds, then report the mean difference with a 95%
bootstrap CI (10,000 resamples of the sequences) and a two-sided Wilcoxon signed-rank test with Holm correction
over all comparisons against the same reference. A difference is called significant only if the corrected p-value
is below 0.05 and the CI excludes zero.

Metrics: J (region IoU) and F (boundary F-measure, DAVIS algorithm) on all frames; on FBMS and SegTrack v2, J on the
annotated frames. `flicker_err` compares frame-to-frame changes of the prediction with those of the ground truth;
`T_self` is computed but not used, because a constant prediction maximizes it.

To recompute the statistics from the committed files only, point the scripts at `results/`:

```bash
python scripts/compare.py --runs results/runs_protocol --ref mamba_spatiotemporal --source xeval_davis16_w4
```

## Repository layout

```
configs/                     base.yaml (all hyper-parameters, override with --set key=value), protocol.yaml
mavts/models/mavts.py        encoder, mixer blocks and all variants
mavts/models/mamba_block.py  mamba-ssm layer, non-selective (LTI) layer, pure-PyTorch reference
mavts/flow.py                flow utilities, trajectory / tube / hstack permutations
mavts/data/davis.py          DAVIS clips, DUTS pseudo-clips with exact flow, evaluation sequences
mavts/metrics.py             J, F, recall, decay, flicker error
train.py, evaluate.py, benchmark.py
scripts/                     flow, conversion, evaluation, statistics, tables, figures, experiment queues
results/                     per-run evaluation files, statistics and timing used in the paper
```

## Citation

V.-C. Ionete, C. Marșavina. *Does the Scan Order Matter? A Controlled Study of Token Serialization for Mamba-Based
Video Object Segmentation.* Applied Sciences, 2027. The volume, article number and DOI will be added on publication.

## License

MIT (see `LICENSE`). The datasets are subject to their own licenses and are not redistributed here.
Faces in the example figures (`fig_qualitative.png`, `fig_fbms.png`) are blurred for anonymity.
