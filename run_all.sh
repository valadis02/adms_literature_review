#!/usr/bin/env bash
# Steps that run without intermediate input, in order. Run from the repository root.
# Step 2 finalize runs only where the completed screening sheet is present (data/interim/screening.xlsx);
# otherwise the published data/decisions/screening_final.csv is used.
set -euo pipefail
python src/s01_merge_dedup.py
if ls data/interim/screening.xlsx data/interim/screening.csv >/dev/null 2>&1; then
  python src/s02_screening.py finalize
fi
python src/s03_abstract_mapping.py
if ls data/raw/q5_*.csv >/dev/null 2>&1; then
  python src/s04_select_fulltext.py q5
fi
for q in q6 q7; do
  if ls data/raw/${q}_*.csv >/dev/null 2>&1; then
    python src/s04_select_fulltext.py "$q"
  fi
done
python src/s05_fulltext_analysis.py
python src/s06_latex_tables.py
echo "Done. See outputs/."
