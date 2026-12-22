# How to run the searches

This guide is for someone with access to Scopus and IEEE Xplore. First the original searches (Q0-Q5) are
repeated, to check that they can be reproduced. Then the two new searches (Q6, Q7) are run. Every string is
written out in full and can be pasted as it is.

| Part | What | What to send back |
|---|---|---|
| A | Q0-Q5 in Scopus, Q1 in IEEE Xplore | 8 record counts, the date, and 2 CSV files (Q1 from each database) |
| B | Q6, Q7 in Scopus | 2 record counts, the date, and 2 CSV files |

## Before you start

1. Sign in to Scopus through the university (campus network, VPN or institutional login).
2. Open the **Advanced** document search (the one with a single box for the query).
3. Paste the strings unchanged. Curly brackets such as `{DERMS}` mean an exact match and must stay: without
   them Scopus also returns dermatology papers.
4. Do not apply any filter from the results page. All limits are already in the strings.

## Part A - repeating the earlier searches

The purpose is to check that the strings give the same results as the original searches. The Scopus strings
below therefore end with `ORIG-LOAD-DATE BEF 20261031`, which keeps only the records that were already in Scopus
on 30 October 2026, the day of the original search. For Q0, Q1f and Q2-Q5 only the number of records is needed. **For Q1 the results are also exported**, because the whole
selection of the paper starts from them (1,459 + 1,048 = 2,507 records):

1. **Scopus:** select all results, **Export > CSV**, and tick all fields of **Citation information**,
   **Bibliographical information** and **Abstract & keywords**. Save it as `data/raw/scopus_q1.csv`.
2. **IEEE Xplore:** **Export > Search Results** as CSV, all results. Save it as `data/raw/ieee_q1.csv`.

- **Expected:** the original count, or a difference of a few records. Scopus sometimes corrects, merges or
  removes records, so a small difference is not an error.
- **If the difference is larger** (more than about 2% for Q1, or more than two or three records for the small
  searches), check that the string was pasted whole. If it was, report it.
- **IEEE Xplore** has no such limit in the string, so its count can only be equal or somewhat higher.

Work in your own copy of the repository. With these two files in `data/raw/`, the pipeline of the main README can be
run from step 1.

| Search | Original count | Original date | Your count | Your date |
|---|---|---|---|---|
| Q0 | 30 | 30 Oct 2026 | | |
| Q1 Scopus | 1,459 | 30 Oct 2026 | | |
| Q1f | 532 | 30 Oct 2026 | | |
| Q2 | 266 | 30 Oct 2026 | | |
| Q3 | 126 | 30 Oct 2026 | | |
| Q4 | 43 | 30 Oct 2026 | | |
| Q5 | 152 (154 on 10 Nov 2026) | 30 Oct 2026 | | |
| Q1 IEEE Xplore | 1,048 | 5 Nov 2026 | | |

### Q0 - existing reviews

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
  AND ( DOCTYPE ( re ) OR TITLE ( review OR survey OR "state of the art" OR "state-of-the-art" ) )
  AND PUBYEAR > 2014
  AND ORIG-LOAD-DATE BEF 20261031
```

### Q1 - system names, all years (main sample)

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
  AND ORIG-LOAD-DATE BEF 20261031
```

### Q1f - Q1 limited to 2020-2026, articles and conference papers, English

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
  AND PUBYEAR > 2019 AND PUBYEAR < 2027
  AND ORIG-LOAD-DATE BEF 20261031
  AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### Q2 - Q1f and DER/flexibility terms

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
  AND TITLE-ABS-KEY ( flexib* OR "demand response" OR "congestion management" OR "hosting capacity"
    OR "operating envelope*" OR "DER management" OR "distributed energy resource*" )
  AND PUBYEAR > 2019 AND PUBYEAR < 2027
  AND ORIG-LOAD-DATE BEF 20261031
  AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### Q3 - Q1f and AI/digital terms

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
  AND TITLE-ABS-KEY ( "machine learning" OR "artificial intelligence" OR "deep learning" OR forecast*
    OR "digital twin*" OR "multi-agent" OR "state estimation" )
  AND PUBYEAR > 2019 AND PUBYEAR < 2027
  AND ORIG-LOAD-DATE BEF 20261031
  AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### Q4 - Q1f and both groups of terms

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
  AND TITLE-ABS-KEY ( flexib* OR "demand response" OR "congestion management" OR "hosting capacity"
    OR "operating envelope*" OR "DER management" OR "distributed energy resource*" )
  AND TITLE-ABS-KEY ( "machine learning" OR "artificial intelligence" OR "deep learning" OR forecast*
    OR "digital twin*" OR "multi-agent" OR "state estimation" )
  AND PUBYEAR > 2019 AND PUBYEAR < 2027
  AND ORIG-LOAD-DATE BEF 20261031
  AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

### Q5 - DSO flexibility estimation

```
TITLE-ABS-KEY ( "distribution system operator*" OR DSO )
  AND TITLE-ABS-KEY ( "flexibility estimation" OR "flexibility assessment" OR "flexibility potential"
    OR "aggregated flexibility" OR "flexibility envelope*" OR "operating envelope*" )
  AND TITLE-ABS-KEY ( platform OR system OR tool OR architecture )
  AND ORIG-LOAD-DATE BEF 20261031
```

### Q1 in IEEE Xplore

Use **Advanced Search > Command Search**.

```
("All Metadata":"advanced distribution management system" OR "All Metadata":"distribution management system"
  OR "All Metadata":DERMS OR "All Metadata":"DER management system"
  OR "All Metadata":"distributed energy resource management system"
  OR ("All Metadata":ADMS AND ("All Metadata":"power grid*" OR "All Metadata":"distribution grid*"
    OR "All Metadata":"distribution network*" OR "All Metadata":"distribution system*"
    OR "All Metadata":"power system*" OR "All Metadata":"electric utilit*" OR "All Metadata":"power utilit*")))
```

## Part B - the new searches

For each of Q6 and Q7:

1. Paste the string and run it.
2. Write down the number of **documents** and the date. If the results page also shows a separate count for
   preprints, write it down too, but do not export the preprints.
3. Look at the first 20 results sorted by relevance. If more than half have nothing to do with electricity
   grids, still export, and say so when you send the files. **Do not edit the string**: any change has to be
   recorded in `queries.md` with both versions.
4. Select **all** results (not only the first page) and choose **Export > CSV**.
5. In the export window tick all fields of **Citation information**, **Bibliographical information** and
   **Abstract & keywords**. The abstract, the DOI, the document type and "Cited by" are needed.
6. Name the files exactly `q6_scopus.csv` and `q7_scopus.csv`.
7. Open each file and check that the number of rows equals the number of documents you wrote down.

### Q6 - language models and agents in distribution operation

```
TITLE-ABS-KEY ( "large language model*" OR {LLM} OR {LLMs} OR "language model*" OR "agentic" OR "AI agent*"
    OR "generative AI" OR "generative artificial intelligence" )
  AND TITLE-ABS-KEY ( "distribution network*" OR "distribution grid*" OR "power distribution"
    OR "distribution system operator*" OR "distribution management system*" OR {ADMS} OR {DERMS}
    OR ( "distribution system*" AND ( power OR electric* OR grid* ) ) )
  AND TITLE-ABS-KEY ( operator* OR operation* OR "control room*" OR "control cent*" OR dispatch* OR control )
```

### Q7 - foundation and transferable models for state estimation

```
TITLE-ABS-KEY ( "state estimation" OR "state estimator*" )
  AND TITLE-ABS-KEY ( "foundation model*" OR "pre-trained" OR "pretrained" OR "pre-training" OR "pretraining"
    OR "transfer learning" OR "zero-shot" OR "few-shot" OR "self-supervised" )
  AND TITLE-ABS-KEY ( "distribution network*" OR "distribution grid*" OR "distribution system*"
    OR "power system*" OR "power grid*" OR "smart grid*" )
```

Send all CSV files privately. **Do not commit them to the repository**: they contain abstracts, and the
Scopus terms do not allow redistribution. (`data/raw/` is in `.gitignore` for this reason.)

## After the exports arrive (for the maintainer of the review)

```
# 1. put q6_scopus.csv and q7_scopus.csv in data/raw/
#    data/interim/records.csv from step 1 must exist (python src/s01_merge_dedup.py)
python src/s04_select_fulltext.py q6      # counts, and data/interim/q6_screening.csv
python src/s04_select_fulltext.py q7

# 2. in each *_screening.csv fill in "decision" (include / exclude) and, for exclusions, "code"
#    (criteria: screening/criteria.md, "Supplementary searches"), and save it as
#    data/interim/q6_screening_done.csv and data/interim/q7_screening_done.csv

# 3. run the same two commands again: they check the decisions, list the six records of each search
#    to read in full, and write data/decisions/q6_decisions.csv and q7_decisions.csv (no abstracts)
python src/s04_select_fulltext.py q6
python src/s04_select_fulltext.py q7
```

The numbers for the paper are in `outputs/numbers_q6.json` and `outputs/numbers_q7.json`. Update the results
table and the date in `queries.md`.
