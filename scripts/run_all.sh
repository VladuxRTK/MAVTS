#!/usr/bin/env bash
# Full natural-video study, in tmux:
#   tmux new -s mavts
#   DATA=/data/DAVIS DUTS=/data/DUTS FBMS=/data/FBMS YTO=/data/YTO PARALLEL=3 bash scripts/run_all.sh
#   (detach: Ctrl-b d ; re-attach: tmux attach -t mavts)
#
# Phases: 1 optical flow  2 training (variants x seeds)  3 cross-dataset + robustness eval
#         4 speed benchmark (GPU alone)  5 tables + paired statistics
# Re-running the script skips everything already done.
#
# PROTOCOL=protocol (default): DAVIS16 train + DUTS saliency images 25%/75% (standard UVOS protocol)
# PROTOCOL=base              : DAVIS16 train only
# Variant syntax: mixer:scan[+flow][+varT]   (+flow = flow concatenated to the RGB input;
#                 +varT = variable training clip length 2/4/8 at 32 frames per step)
set -euo pipefail
cd "$(dirname "$0")/.."

DATA=${DATA:-/data/DAVIS}
DUTS=${DUTS:-/data/DUTS}
FBMS=${FBMS:-/data/FBMS}
YTO=${YTO:-/data/YTO}
ATTR=${ATTR:-""}                 # optional DAVIS attribute file (see README) for the per-attribute table
PROTOCOL=${PROTOCOL:-protocol}
OUT=${OUT:-runs_$PROTOCOL}
PARALLEL=${PARALLEL:-2}
SEEDS=${SEEDS:-"0 1 2"}
CORE="mamba:spatiotemporal mamba:spatial mamba:tube mamba:trajectory mamba:spatiotemporal+flow \
conv:trajectory attention:trajectory identity:spatiotemporal conv:spatiotemporal attention:spatiotemporal"
VARIANTS=${VARIANTS:-$CORE}
EXTRA=${EXTRA:-""}               # e.g. EXTRA="data.num_workers=4"
BACKBONE=${BACKBONE:-""}         # e.g. resnet18 -> runs named <variant>_resnet18_s<seed>
mkdir -p logs bench

# ---- 1. optical flow (skips sequences already done)
if echo "$VARIANTS" | grep -qE "trajectory|\+flow"; then
  python scripts/compute_flow.py --root "$DATA" --out "$DATA/Flow" --model raft_large 2>&1 | tee -a logs/flow.log
  # second flow estimator, only for the flow-quality robustness test
  python scripts/compute_flow.py --root "$DATA" --out "$DATA/Flow_small" --model raft_small \
      --sequences $(python -c "from mavts.data.davis import list_sequences; print(' '.join(list_sequences('$DATA', 'val')))") \
      2>&1 | tee -a logs/flow.log || true
  for D in "$FBMS" "$YTO"; do
    [ -d "$D" ] && python scripts/compute_flow.py --root "$D" --out "$D/Flow" --model raft_large 2>&1 | tee -a logs/flow.log
  done
fi

parse() {  # "mixer:scan[+flow][+varT]" -> MIXER SCAN FLOWIN VART TAG VARGS
  local spec=$1
  VART=false; [[ "$spec" == *+varT ]] && VART=true && spec=${spec%+varT}
  FLOWIN=false; [[ "$spec" == *+flow ]] && FLOWIN=true && spec=${spec%+flow}
  MIXER=${spec%%:*}; SCAN=spatiotemporal; [[ "$spec" == *:* ]] && SCAN=${spec##*:}
  TAG="${MIXER}_${SCAN}"; [ "$FLOWIN" = true ] && TAG="${TAG}_flowin"
  VARGS=""
  if [ -n "${BACKBONE:-}" ]; then           # e.g. BACKBONE=resnet18 (ImageNet pre-trained encoder)
    TAG="${TAG}_${BACKBONE}"; VARGS="model.backbone=$BACKBONE"
  fi
  if [ "$VART" = true ]; then
    TAG="${TAG}_varT"
    VARGS="$VARGS train.var_clip=[2,4,8] train.frames_per_step=32 data.clip_len=8 data.saliency.pan_ref_len=4"
  fi
  return 0
}

jobs_file=$(mktemp)
for v in $VARIANTS; do for s in $SEEDS; do echo "$v $s" >> "$jobs_file"; done; done

run_one() {
  parse "$1"; s=$2
  name="${TAG}_s${s}"; log="logs/${OUT}_${name}.log"
  if [ -f "$OUT/$name/eval_last.json" ]; then echo "skip $name (done)"; return 0; fi
  if [ -f "$OUT/$name/last.pt" ]; then
    python train.py --resume "$OUT/$name" > "$log" 2>&1 || { echo "FAILED $name (see $log)"; return 0; }
  else
    python train.py --config "configs/$PROTOCOL.yaml" --set data.root="$DATA" data.flow_root="$DATA/Flow" \
      "data.saliency.image_dir=[$DUTS/DUTS-TR/DUTS-TR-Image,$DUTS/DUTS-TE/DUTS-TE-Image]" \
      "data.saliency.mask_dir=[$DUTS/DUTS-TR/DUTS-TR-Mask,$DUTS/DUTS-TE/DUTS-TE-Mask]" \
      model.mixer="$MIXER" model.scan="$SCAN" model.flow_input="$FLOWIN" train.seed="$s" train.out_dir="$OUT" \
      $VARGS $EXTRA > "$log" 2>&1 || { echo "FAILED $name (see $log)"; return 0; }
  fi
  echo "done $name: $(grep 'FINAL \[last' "$log" | head -n 1)"
}
export -f run_one parse
export DATA DUTS OUT PROTOCOL EXTRA BACKBONE
# ---- 2. training: one job = one variant x seed; a failure does not stop the others
xargs -P "$PARALLEL" -L 1 bash -c 'run_one $0 $1' < "$jobs_file"
rm -f "$jobs_file"

# ---- 3. cross-dataset (DAVIS16 val, FBMS, YouTube-Objects) + robustness on DAVIS16
# 3a: default inference window (eval.clip_len = 8) + window-length robustness (4 / 16)
# 3b: MAIN setting: inference window = training window (EVAL_CLIP, default 4) -> xeval_<set>_w4.json
EVAL_CLIP=${EVAL_CLIP:-4}
EVAL_SETS=(eval_sets.davis16.root="$DATA" eval_sets.davis16.flow_root="$DATA/Flow"
  eval_sets.fbms.root="$FBMS" eval_sets.fbms.flow_root="$FBMS/Flow"
  eval_sets.ytobj.root="$YTO" eval_sets.ytobj.flow_root="$YTO/Flow")
python scripts/eval_all.py --runs "$OUT" --robustness --alt-flow "$DATA/Flow_small" --set "${EVAL_SETS[@]}" \
  2>&1 | tee -a "logs/${OUT}_eval_all.log"
python scripts/eval_all.py --runs "$OUT" --robustness --alt-flow "$DATA/Flow_small" --clip-len "$EVAL_CLIP" \
  --set "${EVAL_SETS[@]}" 2>&1 | tee -a "logs/${OUT}_eval_all.log"

# ---- 4. speed / memory: GPU must be otherwise idle
BENCH_CLIP=${BENCH_CLIP:-8}; BENCH_DIR=${BENCH_DIR:-bench}; mkdir -p "$BENCH_DIR"
for v in $VARIANTS; do
  parse "$v"
  [ "$VART" = true ] && continue      # same network as the fixed-length variant
  python benchmark.py --set model.mixer="$MIXER" model.scan="$SCAN" model.flow_input="$FLOWIN" $VARGS \
    --clip-len "$BENCH_CLIP" --flow-timing "$DATA/Flow/_timing.json" --out "$BENCH_DIR/${TAG}.json" || true
done

# ---- 5. tables (main table = inference window EVAL_CLIP) + paired statistics vs the raster Mamba baseline
python scripts/make_tables.py --runs "$OUT" --source "xeval_davis16_w$EVAL_CLIP" --bench bench \
  --out "results_${OUT}.json" | tee "results_${OUT}.md"
ATTR_ARG=""; [ -n "$ATTR" ] && ATTR_ARG="--attributes $ATTR"
for src in "xeval_davis16_w$EVAL_CLIP" "xeval_fbms_w$EVAL_CLIP" "xeval_ytobj_w$EVAL_CLIP"; do
  for m in auto J F; do
    python scripts/compare.py --runs "$OUT" --ref mamba_spatiotemporal --source "$src" --metric "$m" \
      $( [ "$src" = "xeval_davis16_w$EVAL_CLIP" ] && [ "$m" = auto ] && echo "$ATTR_ARG" ) 2>/dev/null \
      | tee -a "results_${OUT}.md" || true
  done
done
echo "all results: results_${OUT}.md"
