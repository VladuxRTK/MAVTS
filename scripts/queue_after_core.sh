#!/usr/bin/env bash
# Waits until the currently running scripts/run_all.sh (the core) has finished, then:
#   1. dual-scan variants ONE at a time (two Mamba branches -> more GPU memory; two at once may not fit)
#   2. the remaining variants TWO at a time; this second call also re-runs evaluation,
#      benchmark and tables over ALL variants, so the final tables are complete.
# Start it in its own tmux window:
#   tmux new -s queue
#   conda activate mamba && cd ~/mavts && bash scripts/queue_after_core.sh
cd "$(dirname "$0")/.."
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export DATA=${DATA:-/data/DAVIS} DUTS=${DUTS:-/data/DUTS} FBMS=${FBMS:-/data/FBMS} YTO=${YTO:-/data/YTO}

echo "$(date '+%d %H:%M') waiting for the running run_all.sh to finish..."
while pgrep -f "scripts/run_all.sh" > /dev/null; do sleep 300; done

echo "$(date '+%d %H:%M') phase A: dual-scan variants, one at a time"
VARIANTS="mamba:dualtraj mamba:dualraster" PARALLEL=1 bash scripts/run_all.sh

echo "$(date '+%d %H:%M') phase B: remaining variants, two at a time (+ final eval / benchmark / tables)"
VARIANTS="identity:spatiotemporal mamba:spatial conv:spatiotemporal \
mamba:spatiotemporal mamba:tube mamba:trajectory mamba:spatiotemporal+flow conv:trajectory \
mamba:dualtraj mamba:dualraster" PARALLEL=2 bash scripts/run_all.sh

echo "$(date '+%d %H:%M') ALL DONE -> results_runs_protocol.md"
