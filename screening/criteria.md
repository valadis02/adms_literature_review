# Screening criteria

Applied to every record (step 2, `src/s02_screening.py`).

## Stage 1 - metadata (applied by script, `src/s01_merge_dedup.py`)

- Journal article, conference paper or book chapter.
- English language.

## Stage 2 - title, abstract and keywords

**Include** when the record concerns the operation of electricity distribution networks (MV/LV networks,
DSOs, utilities) **and** a DMS, ADMS, DERMS or OMS is the subject (architecture, deployment, evaluation,
test bed, standards, survey) or the explicit context of the contribution (a function developed for,
integrated in or tested within such a system), **named in the title or abstract**.

Function papers (state estimation, VVO, reconfiguration, restoration, forecasting, ...) are included when
the title or abstract presents them as a DMS/ADMS/DERMS function or for use in one.

**Exclude** with one code:

| Code | Reason |
|---|---|
| E1 | Off-topic field (medicine, chemistry, logistics, air-quality modelling such as the ADMS dispersion model, document management). |
| E2 | Transmission-only or generation-only, with no distribution system. |
| E3 | The system name (DMS, ADMS, DERMS, OMS) appears only in the keywords, not in the title or abstract. |
| E4 | Not a research contribution (front matter, announcements, company news). |
| E5 | Microgrid, home or building energy management with no link to distribution-operator systems. |

Decide `include` or `exclude`; there is no "maybe".

## Capability families (code all that apply to an included record)

| # | Family | Examples |
|---|---|---|
| 1 | Observability | state estimation, pseudo-measurements, topology and phase identification |
| 2 | Forecasting | load, generation and net load per feeder or substation |
| 3 | Operational optimisation | VVO/CVR, reconfiguration, distribution OPF |
| 4 | Reliability and resilience | OMS, FLISR, restoration, islanding |
| 5 | DER and flexibility | DERMS integration, flexibility estimation and markets, TSO-DSO coordination |
| 6 | Data and AI | data quality, anomaly detection, ML for operation |
| 7 | Digital twin and simulation | real-time models, what-if, co-simulation, test beds |
| 8 | Architecture | legacy: monolithic, on-premise; next: modular, microservices, cloud/edge, open APIs |
| 9 | Interoperability and standards | CIM, IEC 61850, IEEE 2030.5, OpenADR |
| 10 | Cybersecurity | secure communications, attack detection, zero trust |
| 11 | Operator support | situational awareness, HMI, training simulators |

## Answer format

`decision` = include | exclude; `code` = E1-E5 for exclusions (empty for inclusions);
`families` = numbers separated by `;` for inclusions (e.g. `1;5;6`).

## Supplementary searches (Q6, Q7)

These records are not part of the main sample. They are screened on title and abstract, separately from the
1,048 included records, and a DMS, ADMS or DERMS does not have to be named.

- **Q6, include** when a language model, or an agent built on one, performs or supports a task in the operation
  of an electricity distribution network (analysis, control, restoration, operator assistance).
- **Q7, include** when a model that is pre-trained, or transferred between networks or network states, is used for
  state estimation in an electricity distribution network.

**Exclude** with one code:

| Code | Reason |
|---|---|
| S1 | Not about electricity networks. |
| S2 | Transmission-only or generation-only, with no distribution network. |
| S3 | The technique is missing: no language model (Q6; classical multi-agent control is excluded), or no pre-trained or transferred model (Q7). |
| S4 | The task is missing: not network operation (Q6; e.g. market analysis, building control, education), or not state estimation (Q7). |
| S5 | Fails the metadata criteria of stage 1, or is not a research contribution. |
