
# AskGov - Data Card

## Dataset Overview

- Dataset version: 1.0
- Created: December 26, 2026
- Project: AskGov Hybrid Enterprise Assistant
- Organization: Synthetic Meridian Employee Services Agency (MESA)
- Intended use: AI engineering research, development and evaluation

## Dataset Inventory

| Component | Count |
|---|---:|
| IT policies | 4 |
| HR policies | 4 |
| Telework policies | 4 |
| Training policies | 3 |
| Total policy documents | 15 |
| Registered policy links | 15 |
| SQL evaluation questions | 20 |
| Policy evaluation questions | 30 |
| Total development questions | 50 |

## Data Sources and Provenance

All policy documents, service ticket records and evaluation
questions are synthetic and created for the AskGov project.

No actual government employee information, protected agency
records or production enterprise credentials are included.

## Data Formats

- Markdown: Policy documents
- TOML: Policy metadata
- JSON: Trusted link registry
- JSONL: Development evaluation dataset
- CSV: Data cleaning exercises
- SQLite: Structured synthetic enterprise data
- HTML: Demonstration intranet pages

## Data Quality Controls

- Required metadata validation
- Unique document and evaluation identifiers
- Duplicate detection
- Missing and invalid value detection
- Controlled source URLs
- Corpus and registry consistency checks
- Reference answer verification against policy documents
- Automated positive and negative validation tests

## Access and Governance

The initial policy corpus uses employee-level access metadata.
This classification does not independently enforce authorization.

The intranet is a local synthetic demonstration, not a
production government system.

Future production integrations will require appropriate
authentication, authorization and security approval.

## Evaluation and Leakage Prevention

The development dataset contains 50 questions and is intended
for system development and regression testing.

Future sealed evaluation datasets must remain separate from
training data, model prompts and development workflows.

SQL evaluation executes known reference queries.
Policy validation checks source and answer consistency.
Neither establishes end-to-end LLM accuracy.

## Known Limitations

- Synthetic policies do not represent official agency policies.
- The corpus is small and uses short documents.
- Policy reference answers are extractive.
- Some questions have overlapping meanings.
- The initial corpus is not representative of all employee roles.
- No retrieval or language model performance has been measured.

## Maintenance

Update document versions, effective dates and registry entries
when source policies change.

Run automated validation and regression tests before merging
dataset changes.

## Week 11 — Dataset Expansion

### Current dataset inventory

| Dataset | Records |
|---|---:|
| Route classifier training questions | 16 |
| SQL development evaluation questions | 40 |
| Policy development evaluation questions | 60 |
| Total development evaluation questions | 100 |
| Synthetic policy documents | 15 |
| Registered policy links | 15 |

### Dataset provenance

All records are synthetic.

The original development dataset contains 50 records
with IDs gold_001 through gold_050.

The additional 50 records, gold_051 through gold_100,
are paraphrased variants with their original reference
answers, SQL statements and links preserved.

The expanded dataset tests variations in natural
language phrasing rather than introducing 50 entirely
independent evaluation scenarios.

### Data quality controls

- Unique evaluation record IDs.
- Unique normalized evaluation questions at expansion.
- Zero exact normalized training/evaluation overlap.
- Valid policy document and link references.
- Four evaluation question formulations per policy.
- Verified deterministic SQL reference results.
- Existing corpus and metadata validation.

### Usage limitations

The dataset is intended for development, experimentation
and regression testing.

It is not a representative production benchmark,
an independent held-out test dataset or a basis
for production authorization.