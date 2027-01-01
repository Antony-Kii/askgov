AskGov — Hybrid Enterprise Assistant

AskGov is an AI-powered assistant that provides employees with a single point of access to IT support, HR resources, organizational policies, telework guidance, training and employee services.

Planned Capabilities

Policy search with citations and direct resource links.

Permission-aware hybrid RAG.

ServiceNow REST API integration.

Employee-specific ticket retrieval.

Read-only SQL analytics for non-PII data.

Role-based access control.

Supervisor-approved HR reporting.

Human-in-the-loop workflows.

Local model inference and fine-tuning.

Model evaluation, audit logging and monitoring.

Azure cloud deployment.

Data and Security

All enterprise data is synthetic.

No real employee records, government data or credentials.

Access permissions are enforced through application code, not AI models.

Sensitive HR operations require authorization and supervisor approval.

Model-generated SQL is restricted to approved non-PII analytics.

## Local Setup

Development environment: MacBook Pro M5 Pro,
64 GB unified memory, 4 TB SSD, Python 3.14.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python scripts/build_database.py
python scripts/verify_database.py
```

The local development database uses synthetic
ServiceNow-style records.


## Development Workflow

Create and activate a Python virtual environment, then
install the project and development dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Run the standardized engineering commands:

```bash
make test
make db
make eval
```

Start the local FastAPI development server:

```bash
python -m uvicorn askgov.api:app --reload --host 127.0.0.1 --port 8000 --no-access-log
```

Interactive API documentation:
http://127.0.0.1:8000/docs

### Project Documentation

- [API Contract](docs/api_contract.md)
- [Comprehensive Project Charter](docs/project_charter.md)
- [Executive Project Charter](docs/executive_charter.md)

AskGov is a synthetic-data educational prototype.
Production authentication and agency deployment are
not implemented.

## Policy Corpus and Evaluation - Week 9

AskGov includes 15 synthetic employee policy documents,
a trusted link registry, a local demonstration intranet
and a 50-item development evaluation dataset.

### Validation

Run the following commands from the project root:

```bash
make test
make eval
make validate
```

### Local Demonstration Intranet

```bash
make intranet
python -m http.server 8001 --bind 127.0.0.1 --directory intranet
```

Open http://127.0.0.1:8001 in a browser.

With the server running, use a second terminal:

```bash
make verify-links
```

### Data Documentation

- [Data Card](docs/data_card.md)
- [Data Quality Notes](practice/week09/data_quality_notes.md)

All data is synthetic. The intranet is a local demonstration
and does not provide production authentication.

Policy reference validation is not a measure of LLM accuracy.


## Week 10 — AI Evaluation and Statistical Foundations

AskGov includes reusable evaluation and statistical
comparison utilities supporting:

- Policy and link Recall@5.
- Exact-match answer accuracy.
- SQL tool/API accuracy.
- Wilson 95% confidence intervals.
- Exact paired McNemar statistical comparisons.
- Missing prediction and invalid input handling.

### Evaluation Demonstrations

Run from the repository root with the virtual environment
activated:

```bash
python practice/week10/probability_demo.py
python practice/week10/classification_metrics.py
python practice/week10/linear_algebra_demo.py
python practice/week10/evaluation_demo.py
python practice/week10/statistics_demo.py
```

### Verified Engineering Results

- 113 automated tests passed.
- 2 optional live ServiceNow tests skipped.
- 20/20 SQL reference evaluations passed.
- 15 synthetic policy documents validated.
- 50 development evaluation records validated.

See [Evaluation Methodology](docs/evaluation_methodology.md)
for statistical methods, evaluation definitions, and limitations.

Demonstration metrics are synthetic and do not represent
measured production AI performance.

## Week 11 — Machine Learning and Information Retrieval

AskGov now includes classical machine learning and lexical
information retrieval components.

### Implemented capabilities

- TF-IDF text vectorization and cosine similarity.
- BM25 document ranking with length normalization.
- Logistic regression using gradient descent.
- TF-IDF logistic regression route classification.
- Uncertainty handling for unfamiliar or ambiguous questions.
- Reusable classification and retrieval baseline evaluation.
- Expanded development evaluation dataset of 100 questions.
- Automated BM25 and route classifier tests.

### Evaluation results

| Metric | Result |
|---|---:|
| Always-policy baseline accuracy | 60.0% |
| TF-IDF route classification accuracy | 90.0% |
| SQL classification recall | 97.5% |
| Policy classification recall | 85.0% |
| Policy Recall@1 | 91.7% |
| Policy Recall@5 | 96.7% |
| Link Recall@5 | 96.7% |
| Uncertain prediction rate | 8.0% |

### Reproduce the evaluation

Run `python scripts/evaluate_baselines.py` from the
repository root with the virtual environment activated.

### Verification

- 125 automated tests passed.
- 2 optional live ServiceNow tests skipped.
- 40/40 SQL reference evaluations passed.
- 100 development evaluation records validated.
- 15 synthetic policy documents and registered links validated.
- Zero exact normalized training/evaluation question overlap.

### Limitations

The evaluation dataset is synthetic and includes 50
paraphrased counterparts of the original 50 questions.
The expanded records are not statistically independent.

Retrieval and classification are evaluated separately.
These results do not establish end-to-end LLM answer
accuracy, production readiness, or authorization.

## Week 12 — Transformers, Tokenization and Embeddings

### Implemented Capabilities

- Byte Pair Encoding (BPE) tokenizer.
- Scaled dot-product self-attention and causal masking.
- Next-character prediction with training and validation.
- Learning curve visualization.
- Local embedding generation using Ollama.
- Dense semantic policy and database schema retrieval.
- Comparative BM25 and dense retrieval evaluation.
- Reproducible Lab B Jupyter Notebook.
- Encrypted Jupyter kernel communication using CurveZMQ.

### Retrieval Performance

| Metric | BM25 | Dense Retrieval |
|---|---:|---:|
| Recall@1 | 91.7% (55/60) | 98.3% (59/60) |
| Recall@5 | 96.7% (58/60) | 100.0% (60/60) |

McNemar p-value: 0.500000.

The observed improvement is not statistically significant.

### Local Model Requirements

- Ollama
- nomic-embed-text:v1.5
- 768-dimensional embeddings

Download the embedding model:

    ollama pull nomic-embed-text:v1.5

### Reproduction Commands

    python -m pip install -e ".[dev]"
    python scripts/embed_corpus.py
    python scripts/demo_dense_retrieval.py
    python scripts/evaluate_retrieval.py
    python scripts/build_lab_b_notebook.py
    make test

Ollama must be running for live embedding and retrieval
experiments. Mock-based unit tests and Lab B do not
require Ollama.

### Supporting Documentation

- [Retrieval Evaluation](docs/retrieval_evaluation_week12.md)
- [Frontier Watch](docs/frontier_watch_week12.md)

All results are based on synthetic development data
and do not establish production readiness.