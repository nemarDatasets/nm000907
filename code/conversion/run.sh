#!/usr/bin/env bash
# Re-run the BIDS conversion of dataverse_10_34894_tmf6j8 from sourcedata/dataverse_10.34894_tmf6j8/ (converter commit 546deb190c).
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> [work dir]
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at sourcedata/dataverse_10.34894_tmf6j8/ instead of the campaign path
# (/voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/raw/dataverse_10_34894_tmf6j8). Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; WORK=${3:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id dataverse_10_34894_tmf6j8 --source "$ROOT/sourcedata/dataverse_10.34894_tmf6j8" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/dataverse_10_34894_tmf6j8.json" --commit 546deb190c
