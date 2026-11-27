#!/usr/bin/env bash
# Revision (Reviewer 2, point 1): evaluation of the EXISTING checkpoints on YouTube-Objects (126 videos, 10 classes),
# no retraining. Run AFTER prepare_yto.py + convert_to_davis_layout.py (see README_YTO.md) and a look at
# /data/YTO/_preview.
#   tmux new -s yto
#   conda activate mamba && cd ~/mavts && bash scripts/queue_yto.sh 2>&1 | tee logs/yto.log
cd "$(dirname "$0")/.."
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
YTO=${YTO:-/data/YTO}
mkdir -p logs stats
[ -f "$YTO/ImageSets/test.txt" ] || { echo "$YTO/ImageSets/test.txt missing: run the conversion first"; exit 1; }
echo "$(date '+%d %H:%M') [1] RAFT flow for YouTube-Objects"
python scripts/compute_flow.py --root "$YTO" --out "$YTO/Flow"
echo "$(date '+%d %H:%M') [2] evaluation, W=4, all runs (small encoder)"
python scripts/eval_all.py --runs runs_protocol --sets ytobj --clip-len 4 \
  --set eval_sets.ytobj.root="$YTO" eval_sets.ytobj.flow_root="$YTO/Flow"
echo "$(date '+%d %H:%M') [3] evaluation, W=4, ResNet-18 runs"
python scripts/eval_all.py --runs runs_resnet18 --sets ytobj --clip-len 4 \
  --set eval_sets.ytobj.root="$YTO" eval_sets.ytobj.flow_root="$YTO/Flow"
echo "$(date '+%d %H:%M') [4] paired statistics (same fixed families as the paper)"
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
FAM=""; for v in $OLD lti:trajectory lti:spatiotemporal; do parse "$v"; FAM="$FAM $TAG"; done
S=stats/YTO_STATS.md; : > "$S"
for ref in mamba_spatiotemporal mamba_tube conv_trajectory lti_trajectory mamba_trajectory mamba_dualraster mamba_bidir; do
  python scripts/compare.py --runs runs_protocol --ref "$ref" --source xeval_ytobj_w4 --metric J --variants $FAM \
    --out "stats/ytobj_w4_${ref}_J.json" >> "$S"
done
RFAM="mamba_spatiotemporal_resnet18 mamba_trajectory_resnet18 mamba_dualtraj_resnet18 mamba_bidir_resnet18"
for ref in mamba_spatiotemporal_resnet18 mamba_bidir_resnet18; do
  python scripts/compare.py --runs runs_resnet18 --ref "$ref" --source xeval_ytobj_w4 --metric J --variants $RFAM \
    --out "stats/ytobj_w4_${ref}_J.json" >> "$S"
done
python scripts/yto_table.py --runs runs_protocol runs_resnet18 > stats/YTO_TABLE.md
tar czf yto_results.tgz stats/YTO_STATS.md stats/YTO_TABLE.md stats/ytobj_w4_*.json \
  runs_protocol/*/xeval_ytobj_w4.json runs_resnet18/*/xeval_ytobj_w4.json logs/yto.log 2>/dev/null
echo "$(date '+%d %H:%M') YTO DONE -> yto_results.tgz (send this file)"
