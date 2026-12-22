#!/usr/bin/env bash
# Runs the whole pipeline on synthetic data in a temporary copy of the repository.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
cp -r "$REPO/src" "$REPO/screening" "$TMP/"
mkdir -p "$TMP/data" "$TMP/outputs"
cd "$TMP"
cp "$REPO/tests/make_synthetic_data.py" .
python make_synthetic_data.py data
python src/s01_merge_dedup.py > /dev/null
python src/s02_screening.py make
python make_synthetic_data.py data after_s02_make
python src/s02_screening.py finalize
python src/s03_abstract_mapping.py > /dev/null
python src/s04_select_fulltext.py cited --k 3 --db Scopus
python src/s04_select_fulltext.py cited --k 3 --keep data/interim/fulltext_cited.csv
python src/s04_select_fulltext.py q5 > /dev/null
python src/s04_select_fulltext.py q6 > /dev/null
python src/s04_select_fulltext.py q7 > /dev/null
python make_synthetic_data.py data after_supplementary
python src/s04_select_fulltext.py q6 > /dev/null
python src/s04_select_fulltext.py q7 > /dev/null
python make_synthetic_data.py data after_s04
python src/s05_fulltext_analysis.py > /dev/null
python src/s06_latex_tables.py
cat outputs/numbers_q6.json
echo "Demo OK: outputs in $TMP/outputs"
ls "$TMP/outputs" "$TMP/outputs/figures" "$TMP/outputs/tables"
