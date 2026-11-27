#!/usr/bin/env bash
# FBMS marple2 ground-truth fix (run AFTER queue_round3.sh has finished, GPU otherwise idle):
#  1. re-converts FBMS into a scratch folder with --fg-values marple2=26,255
#  2. checks that every OTHER sequence is byte-identical to /data/FBMS (same conversion) -- stops if not
#  3. replaces the marple2 masks in /data/FBMS (old ones kept in Annotations_marple2_old)
#  4. re-evaluates FBMS (W=4 and W=8) for ALL runs and recomputes the statistics
#   bash scripts/fix_fbms_marple2.sh 2>&1 | tee logs/fix_fbms.log
set -euo pipefail
cd "$(dirname "$0")/.."
RAW=${RAW:-/data/raw/FBMS_raw/Testset}
CHK=$HOME/fbms_fixcheck
rm -rf "$CHK"
python scripts/convert_to_davis_layout.py --frames "$RAW" --masks-inside GroundTruth --mask-suffix _gt \
  --mask-mode border_bg --out "$CHK" --split test --copy --fg-values marple2=26,255
python - "$CHK" <<'PY'
import sys, numpy as np
from pathlib import Path
from PIL import Image
new, old = Path(sys.argv[1]) / "Annotations", Path("/data/FBMS/Annotations")
diff, n = [], 0
for v in sorted(p.name for p in old.iterdir() if p.is_dir()):
    a, b = sorted((old / v).glob("*.png")), sorted((new / v).glob("*.png"))
    if [x.name for x in a] != [x.name for x in b]:
        diff.append(f"{v}: different frame list"); continue
    for x, y in zip(a, b):
        n += 1
        if not np.array_equal(np.asarray(Image.open(x)) > 0, np.asarray(Image.open(y)) > 0):
            diff.append(f"{v}/{x.name}")
others = [d for d in diff if not d.startswith("marple2")]
print(f"{n} masks compared; differing: {len(diff)} (marple2: {len(diff) - len(others)}, other sequences: {len(others)})")
if others:
    print("STOP: other sequences differ -> the conversion arguments are not the original ones:", others[:10])
    sys.exit(1)
PY
mv /data/FBMS/Annotations/marple2 /data/FBMS/Annotations_marple2_old
cp -r "$CHK/Annotations/marple2" /data/FBMS/Annotations/marple2
echo "marple2 replaced; re-evaluating FBMS for all runs"
python scripts/eval_all.py --runs runs_protocol --sets fbms --clip-len 4 --overwrite | tail -n 3
python scripts/eval_all.py --runs runs_protocol --sets fbms --overwrite | tail -n 3
bash scripts/round3_stats.sh
echo "FBMS FIX DONE"
