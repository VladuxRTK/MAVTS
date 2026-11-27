#!/usr/bin/env bash
# Option D: does the effect of the order hold with an ImageNet-pre-trained encoder?
# ResNet-18 stages (1/4, 1/8, 1/16) replace the small encoder; mixers, orders, decoder and protocol unchanged;
# backbone lr x0.1. Variants: raster, trajectory, dual scan (raster+trajectory), bidirectional raster; 3 seeds.
# Start ONLY after queue_round3.sh and fix_fbms_marple2.sh have finished (this patch changes run_all.sh).
#   tmux new -s backbone
#   conda activate mamba && cd ~/mavts && bash scripts/queue_backbone.sh 2>&1 | tee logs/backbone.log
cd "$(dirname "$0")/.."
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export DATA=${DATA:-/data/DAVIS} DUTS=${DUTS:-/data/DUTS} FBMS=${FBMS:-/data/FBMS} YTO=${YTO:-/data/YTO}
OUT=runs_resnet18
python -c "import torchvision; torchvision.models.resnet18(weights='IMAGENET1K_V1'); print('ResNet-18 ImageNet weights OK')" \
  || { echo "cannot load the ImageNet weights"; exit 1; }
OUT=$OUT BACKBONE=resnet18 PARALLEL=${PARALLEL:-2} BENCH_CLIP=4 BENCH_DIR=bench_w4 \
  VARIANTS="mamba:spatiotemporal mamba:trajectory mamba:dualtraj mamba:bidir" bash scripts/run_all.sh
[ -d /data/SegTrackv2/JPEGImages ] && python scripts/eval_all.py --runs "$OUT" --sets segtrack --clip-len 4 > /dev/null
FAM="mamba_spatiotemporal_resnet18 mamba_trajectory_resnet18 mamba_dualtraj_resnet18 mamba_bidir_resnet18"
S=stats/BACKBONE_STATS.md; mkdir -p stats; : > "$S"
for ref in mamba_spatiotemporal_resnet18 mamba_bidir_resnet18; do
  for m in auto J F; do
    python scripts/compare.py --runs "$OUT" --ref "$ref" --source xeval_davis16_w4 --metric "$m" --variants $FAM >> "$S"
  done
  for src in xeval_fbms_w4 xeval_segtrack_w4 xeval_davis16 xeval_davis16_clip16; do
    python scripts/compare.py --runs "$OUT" --ref "$ref" --source "$src" --metric J --variants $FAM >> "$S" 2>/dev/null || true
  done
done
python scripts/make_tables.py --runs "$OUT" --source xeval_davis16_w4 --bench bench_w4 > stats/tables_resnet18.md || true
echo "$(date '+%d %H:%M') BACKBONE DONE -> stats/BACKBONE_STATS.md, stats/tables_resnet18.md"
