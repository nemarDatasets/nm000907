#!/usr/bin/env bash
# Re-run the BIDS conversion of the DataverseNL release doi:10.34894/TMF6J8 (converter commit 546deb190c).
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <source dir> <new output dir> [work dir]
# <source dir> is a folder holding the three release files downloaded from https://doi.org/10.34894/TMF6J8
# (HbDataLagBlink.mat, data_share.csv, metadata_behavioral_data.csv); they are not part of this dataset.
# Needs python 3.12 with code/conversion/requirements.txt. Local paths in the scripts were replaced by the placeholder
# <PATH_TO_DATA>; set them for your system first. Output is a new BIDS tree; compare it with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); SRC=$(cd "$2" && pwd); OUT=$3; WORK=${4:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id dataverse_10_34894_tmf6j8 --source "$SRC" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/dataverse_10_34894_tmf6j8.json" --commit 546deb190c
