#!/usr/bin/env bash
# External baselines trained in the SAME protocol (reviewer-proofing):
#   mamba:hstack                 scan order of STDDNet (ICCV 2025)
#   mamba:dualtube               raster + tube scans of Vivim
#   mamba:bidir                  bidirectional raster (Vision Mamba / VideoMamba)
#   attention:spatiotemporal     parameter-matched window-attention (Transformer-style) mixer
# Waits for the running queue (queue_after_core.sh / run_all.sh), trains the 12 new runs two at a time,
# then re-runs evaluation, benchmark (now with MACs) and tables over ALL variants.
#   tmux new -s extra
#   conda activate mamba && cd ~/mavts && bash scripts/queue_extra.sh
cd "$(dirname "$0")/.."
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export DATA=${DATA:-/data/DAVIS} DUTS=${DUTS:-/data/DUTS} FBMS=${FBMS:-/data/FBMS} YTO=${YTO:-/data/YTO}

echo "$(date '+%d %H:%M') waiting for the running queue to finish..."
while pgrep -f "scripts/queue_after_core.sh|scripts/run_all.sh" > /dev/null; do sleep 300; done

echo "$(date '+%d %H:%M') phase C: external baselines (+ final eval / benchmark / tables for all variants)"
VARIANTS="mamba:hstack mamba:dualtube mamba:bidir attention:spatiotemporal \
identity:spatiotemporal mamba:spatial conv:spatiotemporal \
mamba:spatiotemporal mamba:tube mamba:trajectory mamba:spatiotemporal+flow conv:trajectory \
mamba:dualtraj mamba:dualraster" PARALLEL=2 bash scripts/run_all.sh

echo "$(date '+%d %H:%M') ALL DONE -> results_runs_protocol.md"
