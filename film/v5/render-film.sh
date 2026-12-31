#!/usr/bin/env bash
# Local standalone render. Run this from a fresh extracted copy of the project.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p export
width=${WIDTH:-576}
if (( width < 144 || width % 18 != 0 )); then echo 'Use a width that is a multiple of 18, at least 144 pixels.' >&2; exit 1; fi
bash comp main
cuts=(0 406 863 1383 1714 2160)
letters=(a b c d e)
for k in 0 1 2 3 4; do
    bash run main "$width" "${cuts[$k]}" "${cuts[$((k+1))]}" "${letters[$k]}"
    python3 deliver.py "${letters[$k]}"
done
python3 deliver.py join
