#!/usr/bin/env bash
# Paired statistics of the paper, one compare.py run per reference with FIXED families.
# Called by queue_round3.sh; re-run after any re-evaluation:  bash scripts/round3_stats.sh
cd "$(dirname "$0")/.."
OUT=runs_protocol
mkdir -p stats
parse() {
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
echo "$(date '+%d %H:%M') stats done -> stats/ALL_STATS.md, stats/tables_w4.md"
