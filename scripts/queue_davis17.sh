#!/usr/bin/env bash
# Revision (Reviewer 2, point 1): evaluation of the EXISTING checkpoints on DAVIS 2017 val, no retraining.
# The multi-object annotations are merged into one foreground mask (binary UVOS protocol; masks are read as > 0).
# Uses the unsupervised-track annotations (Annotations_unsupervised, DAVIS 2019 re-annotation of train/val) when the
# Unsupervised TrainVal archive is unzipped into $D17 as well; otherwise the semi-supervised annotations.
# Two evaluation sets: all 30 val sequences (davis17) and the 10 that are not in DAVIS 2016 (davis17new).
#   bash scripts/queue_davis17.sh ~/downloads/DAVIS-2017-trainval-480p.zip ~/downloads/DAVIS-2017-Unsupervised-trainval-480p.zip \
#        2>&1 | tee logs/davis17.log
cd "$(dirname "$0")/.."
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
[ $# -ge 1 ] || { echo "usage: $0 ZIP [ZIP ...]"; exit 1; }
D17=${D17:-/data/DAVIS17}
D16=${DATA:-/data/DAVIS}
mkdir -p logs stats "$D17"

echo "$(date '+%d %H:%M') [1] unzip"
for z in "$@"; do unzip -qn "$z" -d "$D17"; done
SRC="$D17/DAVIS"
[ -d "$SRC/JPEGImages/480p" ] || { echo "$SRC/JPEGImages/480p missing: unzip also the semi-supervised TrainVal 480p archive into $D17"; exit 1; }
[ -f "$SRC/ImageSets/2017/val.txt" ] || { echo "$SRC/ImageSets/2017/val.txt missing: check the archive"; exit 1; }
# Annotations: the unsupervised-track re-annotation (Annotations_unsupervised) if present, else the semi-supervised one.
# A view folder with the names the loader expects keeps the original files untouched.
R="$D17/view"; mkdir -p "$R/ImageSets"
ANN=Annotations; [ -d "$SRC/Annotations_unsupervised/480p" ] && ANN=Annotations_unsupervised
ln -sfn "$SRC/JPEGImages" "$R/JPEGImages"
ln -sfn "$SRC/$ANN" "$R/Annotations"
echo "annotations used: $ANN"
cp "$SRC/ImageSets/2017/val.txt" "$R/ImageSets/val17.txt"
python - "$R" "$D16" <<'EOF'
import sys
from pathlib import Path
sys.path.insert(0, ".")
from mavts.data.davis import list_sequences
r17, r16 = Path(sys.argv[1]), sys.argv[2]
v17 = [l.strip() for l in (r17 / "ImageSets" / "val17.txt").read_text().splitlines() if l.strip()]
v16 = set(list_sequences(r16, "val"))
new = [s for s in v17 if s not in v16]
(r17 / "ImageSets" / "val17new.txt").write_text("\n".join(new) + "\n")
print(f"DAVIS 2017 val: {len(v17)} sequences, {len(v17) - len(new)} also in DAVIS 2016 val, {len(new)} new: {' '.join(new)}")
EOF

echo "$(date '+%d %H:%M') [2] RAFT flow for the 30 val sequences"
python scripts/compute_flow.py --root "$R" --out "$R/Flow" --sequences $(cat "$R/ImageSets/val17.txt")

SETS=(--set "eval_sets.davis17={root: $R, split: val17, flow_root: $R/Flow, metrics: JF}"
            "eval_sets.davis17new={root: $R, split: val17new, flow_root: $R/Flow, metrics: JF}")
echo "$(date '+%d %H:%M') [3] evaluation, W=4, small encoder"
python scripts/eval_all.py --runs runs_protocol --sets davis17 davis17new --clip-len 4 "${SETS[@]}"
echo "$(date '+%d %H:%M') [4] evaluation, W=4, ResNet-18"
python scripts/eval_all.py --runs runs_resnet18 --sets davis17 davis17new --clip-len 4 "${SETS[@]}"

echo "$(date '+%d %H:%M') [5] paired statistics (same fixed families as the paper)"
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
RFAM="mamba_spatiotemporal_resnet18 mamba_trajectory_resnet18 mamba_dualtraj_resnet18 mamba_bidir_resnet18"
S=stats/DAVIS17_STATS.md; : > "$S"
for src in xeval_davis17_w4 xeval_davis17new_w4; do
  for ref in mamba_spatiotemporal mamba_tube conv_trajectory lti_trajectory mamba_trajectory mamba_dualraster mamba_bidir; do
    for m in auto J F; do
      python scripts/compare.py --runs runs_protocol --ref "$ref" --source "$src" --metric "$m" --variants $FAM \
        --out "stats/${src#xeval_}_${ref}_${m}.json" >> "$S"
    done
  done
  for ref in mamba_spatiotemporal_resnet18 mamba_bidir_resnet18; do
    for m in auto J F; do
      python scripts/compare.py --runs runs_resnet18 --ref "$ref" --source "$src" --metric "$m" --variants $RFAM \
        --out "stats/${src#xeval_}_${ref}_${m}.json" >> "$S"
    done
  done
done
python scripts/make_tables.py --runs runs_protocol --source xeval_davis17_w4 > stats/DAVIS17_TABLE.md 2>/dev/null || true
python scripts/make_tables.py --runs runs_resnet18 --source xeval_davis17_w4 >> stats/DAVIS17_TABLE.md 2>/dev/null || true
tar czf davis17_results.tgz stats/DAVIS17_STATS.md stats/DAVIS17_TABLE.md stats/davis17*_*.json \
  runs_protocol/*/xeval_davis17*_w4.json runs_resnet18/*/xeval_davis17*_w4.json logs/davis17.log \
  "$R/ImageSets/val17new.txt" 2>/dev/null
# (annotations used are printed at the top of logs/davis17.log)
echo "$(date '+%d %H:%M') DAVIS17 DONE -> davis17_results.tgz (send this file)"
