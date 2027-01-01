# AskGov — Week 12 Retrieval Evaluation

## Objective

Compare traditional BM25 keyword retrieval against
local embedding-based dense retrieval.

## Experimental Configuration

- Embedding model: nomic-embed-text:v1.5
- Model ID: 0a109f422b47
- Runtime: Ollama 0.40.26
- Embedding dimensions: 768
- Policy documents: 15
- Policy chunks: 15
- Chunk size: 180 words
- Chunk overlap: 30 words
- Evaluation dataset: eval/dev.jsonl
- Total evaluation questions: 100
- Policy questions evaluated: 60

## Retrieval Results

| Metric | BM25 | Dense Retrieval |
|---|---:|---:|
| Recall@1 | 91.7% (55/60) | 98.3% (59/60) |
| Recall@5 | 96.7% (58/60) | 100.0% (60/60) |
| Recall@1 95% CI | 81.9–96.4% | 91.1–99.7% |
| Recall@5 95% CI | 88.6–99.1% | 94.0–100.0% |
| Recall@5 misses | 2 | 0 |

## Paired Recall@5 Comparison

| Outcome | Count |
|---|---:|
| Both correct | 58 |
| BM25 only | 0 |
| Dense retrieval only | 2 |
| Both incorrect | 0 |

McNemar p-value: 0.500000

The observed improvement is not statistically significant
at the 0.05 significance threshold.

## Engineering Assurance

- Embedding unit tests: 6 passed
- Dense retrieval unit tests: 6 passed
- Full regression suite: 137 passed, 2 skipped
- Lab B fixed-seed reproducibility: Passed
- Learning curve SHA-256 comparison: Passed
- CurveZMQ kernel encryption verification: Passed
- Local kernel binding: 127.0.0.1
- Kernel encryption policy: Required

## Engineering Recommendation

Retain both BM25 and dense retrieval capabilities.

Investigate hybrid retrieval during subsequent
AskGov development.

## Governance and Limitations

All training and evaluation records are synthetic.

The evaluation dataset contains correlated paraphrases,
limiting independent statistical inference.

Retrieval accuracy does not establish end-to-end
LLM answer accuracy.

Encrypted Jupyter kernel communication does not
establish complete application security.

The results do not establish production readiness
or operational authorization.