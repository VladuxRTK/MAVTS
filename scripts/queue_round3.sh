#!/usr/bin/env bash
# Round 3: answers to the reviewer-style issues of the 18 Nov revision.
#   (a) one paired-statistics run per reference with FIXED families (CIs no longer depend on the variant list)
#   (b) timing with the main inference window W=4                                   -> bench_w4/
#   (c) third test set, evaluation only: SegTrack v2 (if /data/SegTrackv2 exists)  -> xeval_segtrack*.json
#   (d) non-selective control: same Mamba layer with input-independent dt, B, C     -> lti_* runs
#   (e) variable training clip length 2/4/8 (32 frames per step, as before)        -> *_varT runs
# 15 new trainings (5 variants x 3 seeds), 2 at a time: about 2 days.
#   tmux new -s round3
#   conda activate mamba && cd ~/mavts && bash scripts/queue_round3.sh 2>&1 | tee logs/round3.log
cd "$(dirname "$0")/.."
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export DATA=${DATA:-/data/DAVIS} DUTS=${DUTS:-/data/DUTS} FBMS=${FBMS:-/data/FBMS} YTO=${YTO:-/data/YTO}
ST=${ST:-/data/SegTrackv2}
OUT=runs_protocol
mkdir -p logs bench_w4 stats

parse() {  # same syntax as run_all.sh
  local spec=$1
  VART=false; [[ "$spec" == *+varT ]] && VART=true && spec=${spec%+varT}
  FLOWIN=false; [[ "$spec" == *+flow ]] && FLOWIN=true && spec=${spec%+flow}
  MIXER=${spec%%:*}; SCAN=spatiotemporal; [[ "$spec" == *:* ]] && SCAN=${spec##*:}
  TAG="${MIXER}_${SCAN}"; [ "$FLOWIN" = true ] && TAG="${TAG}_flowin"
  [ "$VART" = true ] && TAG="${TAG}_varT"
  return 0
}
OLD="identity:spatiotemporal conv:spatiotemporal mamba:spatial mamba:spatiotemporal mamba:tube mamba:trajectory \
mamba:spatiotemporal+flow conv:trajectory mamba:dualraster mamba:dualtraj mamba:hstack mamba:dualtube mamba:bidir \
attention:spatiotemporal"
NEW="lti:trajectory lti:spatiotemporal mamba:trajectory+varT mamba:dualtraj+varT mamba:spatiotemporal+varT"

echo "$(date '+%d %H:%M') [0] CUDA check of the non-selective layer"
python scripts/check_lti_cuda.py || { echo "LTI CUDA check FAILED -- send me the output"; exit 1; }

echo "$(date '+%d %H:%M') [1] timing at W=4 (GPU must be idle)"
for v in $OLD lti:trajectory lti:spatiotemporal; do
  parse "$v"
  python benchmark.py --set model.mixer="$MIXER" model.scan="$SCAN" model.flow_input="$FLOWIN" \
    --clip-len 4 --flow-timing "$DATA/Flow/_timing.json" --out "bench_w4/${TAG}.json" > /dev/null || echo "bench $TAG failed"
done

if [ -d "$ST/JPEGImages" ]; then
  echo "$(date '+%d %H:%M') [2] SegTrack v2: flow + evaluation of all existing runs (W=4)"
  python scripts/compute_flow.py --root "$ST" --out "$ST/Flow" --model raft_large 2>&1 | tail -n 2
  python scripts/eval_all.py --runs "$OUT" --sets segtrack --clip-len 4 \
    --set eval_sets.segtrack.root="$ST" eval_sets.segtrack.flow_root="$ST/Flow" 2>&1 | tee -a logs/round3_segtrack.log
else
  echo "[2] $ST/JPEGImages not found -> SegTrack v2 skipped"
fi

echo "$(date '+%d %H:%M') [3] training + evaluation of the new variants (LTI first, then variable clip length)"
VARIANTS="$NEW" PARALLEL=2 BENCH_CLIP=4 BENCH_DIR=bench_w4 bash scripts/run_all.sh
[ -d "$ST/JPEGImages" ] && python scripts/eval_all.py --runs "$OUT" --sets segtrack --clip-len 4 \
    --set eval_sets.segtrack.root="$ST" eval_sets.segtrack.flow_root="$ST/Flow" > /dev/null

echo "$(date '+%d %H:%M') [4] paired statistics, one run per reference, fixed families"
FAM=""; for v in $OLD lti:trajectory lti:spatiotemporal; do parse "$v"; FAM="$FAM $TAG"; done
VFAM="mamba_spatiotemporal mamba_trajectory mamba_dualtraj mamba_spatiotemporal_varT mamba_trajectory_varT mamba_dualtraj_varT"
S=stats/ALL_STATS.md; : > "$S"
for ref in mamba_spatiotemporal mamba_tube conv_trajectory lti_trajectory mamba_trajectory mamba_dualraster mamba_bidir; do
  for m in auto J F; do
    python scripts/compare.py --runs "$OUT" --ref "$ref" --source xeval_davis16_w4 --metric "$m" --variants $FAM \
      --out "stats/davis_w4_${ref}_${m}.json" >> "$S"
  done
  for src in xeval_fbms_w4 xeval_segtrack_w4; do
    python scripts/compare.py --runs "$OUT" --ref "$ref" --source "$src" --metric J --variants $FAM \
      --out "stats/${src#xeval_}_${ref}_J.json" >> "$S" 2>/dev/null || true
  done
done
# window study: W=4 (xeval_davis16_w4), W=8 (xeval_davis16), W=16 (xeval_davis16_clip16)
for src in xeval_davis16_w4 xeval_davis16 xeval_davis16_clip16; do
  python scripts/compare.py --runs "$OUT" --ref mamba_spatiotemporal_varT --source "$src" --variants $VFAM \
    --out "stats/varT_${src#xeval_}.json" >> "$S"
done
python scripts/make_tables.py --runs "$OUT" --source xeval_davis16_w4 --bench bench_w4 > stats/tables_w4.md || true
echo "$(date '+%d %H:%M') ROUND 3 DONE -> stats/ALL_STATS.md, stats/tables_w4.md, bench_w4/"
