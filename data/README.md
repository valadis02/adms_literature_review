# Data

## data/raw/ — database exports (NOT published)

Put the exports here with these names; the scripts pick them up by prefix:

- `scopus_*.csv` — Scopus CSV export with "Citation information", "Bibliographical information" and "Abstract & keywords"
- `ieee_*.csv` — IEEE Xplore CSV export
- `q5_*.csv` — Scopus export of query Q5 (coverage check only; the different prefix keeps it out of the sample)
- `q6_*.csv`, `q7_*.csv` — Scopus exports of the supplementary searches Q6 and Q7 (also kept out of the sample)

Scopus and IEEE Xplore terms of use do not allow redistribution of full exports (abstracts in particular).
Keep `data/raw/` out of the public repository (it is in `.gitignore`). What is published instead is
`data/decisions/`, which identifies every record by id, DOI and title, so that anyone with database access
can rebuild the sample.

`data/decisions/records_public.csv` is written by step 1 without abstracts and keywords.

## data/decisions/ — published

| File | Columns | Source |
|---|---|---|
| `records_public.csv` | id, db, doi, title, year, source, doctype, cited, is_review, meta_ok, meta_reason | script (step 1) |
| `screening_final.csv` | id, decision, code, families, note | screening sheet, checked by step 2 finalize |
| `extraction.csv` | see `extraction/extraction_form.md` (71 full texts of the sample) | full-text extraction |
| `extraction_q5.csv` | same columns, for the six Q5 records read in full (not part of the 71) | full-text extraction |
| `q6_decisions.csv`, `q7_decisions.csv` | doi, title, year, decision, code | supplementary searches, checked by step 4 |
| `platforms.csv` | platform, source URL, access date, family 1-11 coding | platform coding |

## data/interim/ — generated, not published

Includes the screening sheet (`screening_sheet.xlsx`, completed as `screening.xlsx`), which contains the
abstracts and therefore stays local.
