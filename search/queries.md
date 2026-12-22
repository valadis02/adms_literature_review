# Search strings

Scopus (TITLE-ABS-KEY): searched on 30 October 2026; Q5 re-run on 10 November 2026.
IEEE Xplore (All Metadata): searched on 5 November 2026.
Q6 and Q7 (supplementary searches, Scopus): **not run yet**; fill in the date and the records below.

Step-by-step instructions, with every string written out in full: [`RUN_GUIDE.md`](RUN_GUIDE.md).

To reproduce a Scopus count, add `AND ORIG-LOAD-DATE BEF 20261031` to the string: it keeps the records that were
in Scopus on the day of the original search. The original searches were run without it.

## Results (Table 3 of the paper)

| Query | Records | Note |
|---|---|---|
| Q0 Reviews (group A, review or survey, 2015 onwards) | 30 | three with the ADMS as unit, none systematic |
| Q1 Group A, all years (Scopus) | 1,459 | main sample; 24 duplicates |
| Q1 Group A, all years (IEEE Xplore) | 1,048 | 696 already in Scopus; equal to the number of included records by coincidence |
| Q1f Group A, 2020-2026, articles and conference papers | 532 | subset of Q1 |
| Q2 Q1f AND group B | 266 | 50% of Q1f |
| Q3 Q1f AND group C | 126 | 24% of Q1f |
| Q4 Q1f AND groups B and C | 43 | 8% of Q1f |
| Q5 DSO flexibility estimation, system names not required | 152 (154 on 10 Nov 2026) | no record in common with Q1 |
| Q6 Language models and agents in distribution operation | TODO | supplementary; not in the PRISMA counts |
| Q7 Foundation and transferable models for state estimation | TODO | supplementary; not in the PRISMA counts |

## Group A - system names (Q1, main sample, all years)

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR {DERMS}
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( {ADMS} AND ( "power grid*" OR "distribution grid*" OR "distribution network*"
    OR "distribution system*" OR "power system*" OR "electric utilit*" OR "power utilit*" ) ) )
```

First version, rejected (2,753 records; Scopus stems plain DERMS/ADMS into dermatology and adrenomedullin,
and ADMS is also an atmospheric dispersion model):

```
TITLE-ABS-KEY ( "advanced distribution management system*" OR "distribution management system*" OR DERMS
  OR "DER management system*" OR "distributed energy resource* management system*"
  OR ( ADMS AND ( grid OR "distribution network*" OR "distribution system*" OR utilit* ) ) )
```

IEEE Xplore: the same string in All Metadata, with the wildcards removed from the system-name phrases
(IEEE Xplore allows at most ten wildcards per query).

```
("All Metadata":"advanced distribution management system" OR "All Metadata":"distribution management system"
  OR "All Metadata":DERMS OR "All Metadata":"DER management system"
  OR "All Metadata":"distributed energy resource management system"
  OR ("All Metadata":ADMS AND ("All Metadata":"power grid*" OR "All Metadata":"distribution grid*"
    OR "All Metadata":"distribution network*" OR "All Metadata":"distribution system*"
    OR "All Metadata":"power system*" OR "All Metadata":"electric utilit*" OR "All Metadata":"power utilit*")))
```

Run on 5 November 2026 in the IEEE Xplore advanced search (command search); 1,048 results. Only Q1 was run
in IEEE Xplore; Q0 and Q2-Q5 were run in Scopus only (as will be Q6 and Q7).

## Q0 - existing reviews

```
<group A> AND ( DOCTYPE ( re ) OR TITLE ( review OR survey OR "state of the art" OR "state-of-the-art" ) )
  AND PUBYEAR > 2014
```

## Q1f - group A, 2020-2026, articles and conference papers (subset used to size Q2-Q4)

```
<group A> AND PUBYEAR > 2019 AND PUBYEAR < 2027
  AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

## Q2 - Q1f AND group B (DER and flexibility)

```
<Q1f> AND TITLE-ABS-KEY ( flexib* OR "demand response" OR "congestion management" OR "hosting capacity"
  OR "operating envelope*" OR "DER management" OR "distributed energy resource*" )
```

## Q3 - Q1f AND group C (AI and digital)

```
<Q1f> AND TITLE-ABS-KEY ( "machine learning" OR "artificial intelligence" OR "deep learning" OR forecast*
  OR "digital twin*" OR "multi-agent" OR "state estimation" )
```

## Q4 - Q1f AND group B AND group C

```
<Q1f> AND TITLE-ABS-KEY ( <group B terms> ) AND TITLE-ABS-KEY ( <group C terms> )
```

## Q5 - DSO flexibility estimation, system names not required (coverage check)

Q5 does not exclude the system names (no AND NOT). A record on flexibility estimation inside an ADMS or
DERMS would match both Q5 and Q1, since the last group includes `system`; the overlap is measured, not
imposed. Export it as `data/raw/q5_scopus.csv` and run `python src/s04_select_fulltext.py q5`.

```
TITLE-ABS-KEY ( "distribution system operator*" OR DSO )
  AND TITLE-ABS-KEY ( "flexibility estimation" OR "flexibility assessment" OR "flexibility potential"
    OR "aggregated flexibility" OR "flexibility envelope*" OR "operating envelope*" )
  AND TITLE-ABS-KEY ( platform OR system OR tool OR architecture )
```

## Q6 and Q7 - supplementary searches

The main sample (Q1) keeps only records that name a DMS, ADMS or DERMS, so recent work on language-model
agents and on foundation models that does not name the system falls outside it. Q6 and Q7 search for that
work directly. Like Q5, they stay out of the main sample and of the PRISMA counts, and they do not exclude
the system names, so that the overlap with Q1 is measured.

The strings were fixed before the searches were run. If a string has to be changed, keep both versions
here, with the number of records and the reason, as for group A.

The records are screened on title and abstract with the criteria in `screening/criteria.md` (Supplementary
searches). Of the relevant records of each search, the four most cited and the two most recent are read in
full, which is the rule used for Q5.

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

"Foundation model" is a recent term, so the string also covers the techniques behind it (pre-training,
transfer, zero-shot and few-shot adaptation). `numbers_q7.json` reports separately how many records use the
term itself.

```
TITLE-ABS-KEY ( "state estimation" OR "state estimator*" )
  AND TITLE-ABS-KEY ( "foundation model*" OR "pre-trained" OR "pretrained" OR "pre-training" OR "pretraining"
    OR "transfer learning" OR "zero-shot" OR "few-shot" OR "self-supervised" )
  AND TITLE-ABS-KEY ( "distribution network*" OR "distribution grid*" OR "distribution system*"
    OR "power system*" OR "power grid*" OR "smart grid*" )
```
