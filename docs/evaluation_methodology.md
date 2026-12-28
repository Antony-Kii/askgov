
# AskGov — Evaluation Methodology

## Purpose

AskGov uses deterministic evaluation metrics and statistical
methods to measure retrieval, answer correctness, and tool/API
performance.

The evaluation infrastructure supports future comparisons
between models, retrieval approaches, and system configurations.

## Development Evaluation Dataset

- Total questions: 50
- SQL questions: 20
- Policy questions: 30
- Synthetic policy documents: 15
- Registered policy links: 15

All evaluation records and policy documents are synthetic.

## Evaluation Metrics

| Metric | Definition |
|---|---|
| Policy Recall@5 | Correct policy retrieved within the first five results |
| Link Recall@5 | Correct source URL retrieved within the first five results |
| Answer accuracy | Exact-match correctness against the reference answer |
| Tool/API accuracy | Correct SQL API method, endpoint, and returned result |

Missing predictions are counted as unsuccessful evaluations.

Metrics with no applicable evaluation records are reported
as unavailable rather than zero.

## Statistical Evaluation

### Wilson 95% Confidence Intervals

Confidence intervals communicate the statistical uncertainty
associated with observed evaluation performance.

| Sample Size | Correct | Accuracy | 95% CI | Width |
|---:|---:|---:|---|---:|
| 30 | 24 | 80% | 62.7%-90.5% | 27.8 pp |
| 100 | 80 | 80% | 71.1%-86.7% | 15.5 pp |
| 150 | 120 | 80% | 72.9%-85.6% | 12.7 pp |

Larger representative and independent samples generally
provide more precise performance estimates.

### Paired McNemar Test

The exact two-sided McNemar test compares correctness
outcomes from two systems evaluated on identical questions.

Synthetic demonstration:

- Questions: 20
- Baseline accuracy: 40%
- Candidate accuracy: 80%
- Both correct: 6
- Baseline only correct: 2
- Candidate only correct: 10
- Both incorrect: 2
- P-value: 0.0386
- Significance threshold: 0.05

The simulated difference is statistically significant at
the selected threshold.

## Implementation

- src/askgov/evaluation_metrics.py
- src/askgov/evaluation_statistics.py
- tests/test_evaluation_metrics.py
- tests/test_evaluation_statistics.py

## Verified Results

- 17 evaluation metrics tests passed.
- 15 statistical evaluation tests passed.
- 113 total automated tests passed.
- 2 optional live ServiceNow tests skipped.
- 20 of 20 SQL reference evaluations passed.
- All 50 development evaluation records validated.

## Limitations and Governance

- Exact matching does not measure semantic answer equivalence.
- Tool/API evaluation currently focuses on SQL execution.
- Demonstration predictions are simulated.
- Development datasets are not independent held-out test sets.
- Statistical significance does not establish operational
  suitability or production readiness.
- Confidence intervals do not correct for dataset bias.
- Reference validation does not establish actual LLM accuracy.
- Production authorization and formal governance assessments
  are separate requirements.
