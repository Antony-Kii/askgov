# AskGov — Engineering Learning Log

Technical learning, practical exercises and development milestones.
## Development Environment

| Component | Specification |
|---|---|
| Computer | MacBook Pro |
| Processor | Apple M5 Pro |
| Unified memory | 64 GB |
| SSD | 4 TB |
| Python | 3.14.10 |
| IDE | Visual Studio Code |
| Version control | Git and GitHub |

## Week 1 — Python and SQL Foundations

### Chinook Sample Database
I downloaded and explored the Chinook SQLite sample database using DB Browser for SQLite.

**Source:** https://github.com/lerocha/chinook-database

### Five Tables Identified
1. Album — Music albums
2. Artist — Musicians and bands
3. Customer — Customer records
4. Invoice — Customer purchases
5. Track — Individual music tracks

### Tools Used
- Python
- Visual Studio Code
- GitHub Desktop
- DB Browser for SQLite

### Learning Goals
- Learn Python fundamentals
- Understand relational databases
- Practice SQL queries
- Develop AI engineering skills

## Week 3 — Python Collections and Data Analysis

Completed Python exercises covering lists, dictionaries, sets, and comprehensions.

### CSV Record Analyzer
Built `csv_analyzer.py` to read and analyze a synthetic music sales dataset. Features include record counting, sales totals, unique genre identification, and frequency analysis.

### AskData SQL Results Analyzer
Built `askdata_analysis.py` to analyze results from the Chinook SQLite database.

Features:
- Read-only SQL query execution
- Conversion of SQL rows into Python dictionaries
- Row and column summaries
- Observed data type identification
- Unique-value counts and frequency analysis
- Basic query validation and SQL error handling
- Analysis of up to 100 retrieved rows per query

**Database source:** https://github.com/lerocha/chinook-database

**Setup:** Download the Chinook SQLite database and update the `database_path` variable in `askdata_analysis.py` to match its location on your computer.
## Week 4 — File Handling, Reliability and Model Fundamentals

### Learning accomplishments

- Python file handling: reading, writing and appending.
- Exception handling using try, except, else and finally.
- JSON and CSV data processing.
- Reusable Python modules and functions.
- SQLite database exception handling.
- Persistent SQL query history with timestamps.
- Statistical language modeling and weighted random sampling.

### AskData Version 4

Implemented a command-line SQL query runner with:

- SQLite database connectivity.
- Read-only database connection.
- Persistent JSON query history.
- Query execution timestamps.
- Successful and unsuccessful query logging.
- Graceful SQL error handling.

### Testing results

- Successful SQL queries: 2
- Handled SQL errors: 2
- Saved query records: 4
- Application crashes during testing: 0

### Home Model Lab A

Built a character-level unigram language model using Python.

Training and generation experiments:

| Training data | Output length | Result |
|---|---:|---|
| Hello World | 50 | Generated text using learned character probabilities |
| aaaaab | 100 | Learned probabilities of 83.33% for a and 16.67% for b |

The model demonstrates statistical learning, probability distributions and weighted sampling. It does not use neural networks or contextual language understanding.

## Week 5 — Object-Oriented Programming and Package Architecture

### Project 1 — Repository Migration

- Renamed the GitHub repository from askdata to askgov.
- Renamed the local repository and updated its Git remote.
- Preserved previous coursework and commit history.
- Reconnected VS Code and GitHub Desktop.
- Updated product documentation.
- Established engineering and security rules in AGENTS.md.
- Separated learning documentation from the product README.
## Week 5 — Software Engineering Foundations

- Migrated the repository to AskGov.
- Implemented Python classes and typed methods.
- Created an installable Python package.
- Implemented Pydantic v2 data validation.
- Refactored JSON and CSV importers.
- Implemented a typed QueryRunner.
- Added SQLGlot statement validation.
- Enforced SQLite table and column restrictions.
- Created four synthetic ServiceNow-style tables.
- Generated 34 synthetic enterprise records.
- Passed 22 functionality and security tests.

### Security Boundary

SQLite uses a read-only database connection,
SQLGlot validation and an SQLite authorizer.

SQLite does not provide a dedicated database user.
Production database roles, identity-based access
and resource limits remain future requirements.
## Week 6 - Testing and Quality Assurance

### Project 4: Configurable SQL Allowlist

- Externalized SQL security rules into sql_allowlist.json.
- Implemented strict Pydantic configuration validation.
- Implemented fail-closed configuration loading.
- Preserved existing SQL authorization controls.
- Verified missing and invalid configuration rejection.
- Achieved 28 passing automated pytest tests.
- Achieved 94% SQL guard statement coverage.
- Passed all 22 existing regression checks.
- Configured JSON inclusion in Python package distribution.
- Successfully built and installed an AskGov wheel.
- Verified configuration loading in an independent environment.
### Project 5: Debugging Assessment

- Reproduced an intentional Python logic error.
- Diagnosed an AssertionError using pytest.
- Corrected a comparison operator.
- Passed all 29 tests during the assessment.
- Removed temporary assessment files and branch.
- Independent 30-minute criterion not verified.

### Project 6: Final Verification

- Passed all 28 permanent automated tests.
- Achieved 94% SQL guard test coverage.
- Exceeded the 90% coverage requirement.
- Completed GitHub pull request #1 and merged into main.
- Verified configurable SQL table and column restrictions.
- Verified package configuration and installation.

## Week 7 — SQL, REST APIs, Async I/O and Evaluation

### Learning Objectives
- Execute enterprise SQL queries using joins and aggregations.
- Understand HTTP, REST APIs and JSON responses.
- Implement asynchronous API connections.
- Build secure enterprise data connectors.
- Establish an AI evaluation dataset.

### Implementation Completed
- Developed enterprise SQL queries.
- Documented the API contract.
- Built a reusable asynchronous HTTP client using HTTPX.
- Implemented timeouts, exponential backoff and retries.
- Configured a dedicated ServiceNow integration account.
- Verified live ServiceNow REST API connectivity.
- Implemented caller-level authorization and read-only access.
- Developed the IncidentSummary Pydantic model.
- Created the TicketSource protocol.
- Implemented ServiceNowTicketSource and LocalTicketSource.
- Implemented automated connector contract tests.
- Created 20 gold evaluation items in eval/dev.jsonl.
- Developed scripts/verify_eval.py to validate reference answers.

### Testing and Verification
- Offline regression suite: 46 passed, 1 intentionally skipped.
- Live connector test suite: 11 passed.
- ServiceNow incident retrieval: HTTP 200.
- Unauthorized incident retrieval: no records returned.
- Unauthorized update attempt: HTTP 403.
- Gold evaluation items: 20/20 passed.
- Reference evaluation accuracy: 100%.

### Technical Concepts Learned
- REST APIs and HTTP status codes
- HTTP Basic authentication
- Asynchronous programming (async/await)
- HTTPX and exponential backoff
- Data normalization
- Authentication versus authorization
- Principle of least privilege
- Defense in depth
- Python protocols
- Mock API responses
- Parameterized testing
- Contract testing
- JSONL files
- Gold evaluation datasets
- Automated evaluation and answer validation

### AskGov Architecture Progress
AskGov now supports two data retrieval capabilities:

1. Secure local SQL database retrieval.
2. Live ServiceNow REST API retrieval.

Both capabilities have automated testing and security controls.

A local ServiceNow stand-in enables offline development
using the same TicketSource interface.

The gold evaluation dataset establishes a verified baseline
for measuring future LLM accuracy.

### Current Limitations
- Synthetic development data only.
- Fixed-user ServiceNow integration prototype.
- Production employee authentication not implemented.
- SLA evaluation requires additional database fields.
- LLM answer accuracy has not yet been evaluated.


## Week 8 - FastAPI Services and AskGov Project Charter

Implementation completion date: December 25, 2026.

### Technical Accomplishments

- Implemented a FastAPI backend with four API endpoints:
  - GET /health
  - GET /schema
  - POST /query
  - GET /tickets/me
- Integrated secure SQL execution and allowlist enforcement.
- Validated live ServiceNow REST API integration.
- Implemented structured JSON logging, request correlation
  IDs, and request latency tracking.
- Implemented automated API and observability tests.
- Created a Makefile for standardized testing, database
  initialization, and reference evaluations.
- Resolved clean-clone reproducibility and test isolation
  issues through temporary database fixtures.

### Product and Governance Accomplishments

- Completed the comprehensive AskGov project charter.
- Completed the executive project charter.
- Defined five enterprise user personas and three
  incremental product releases.
- Established Microsoft Teams as the long-term
  employee interaction platform.
- Defined security, privacy, and data governance boundaries.
- Documented federal ethics approval for the personal project.
- Incorporated Grafana into the observability roadmap.
- Established AI evaluation and operational performance targets.

### Verified Engineering Results

- Automated tests: 74 passed, 2 optional live tests skipped.
- Live ServiceNow integration tests: 2 of 2 passed individually.
- API and observability statement coverage: 100%
  in the Week 8 coverage assessment.
- Reference evaluation: 20 of 20 passed.
- Clean-clone reproducibility: Passed.
- Automatic synthetic database generation: Passed.

### Key Engineering Lessons

- FastAPI converts Python functions into REST API endpoints.
- Middleware enables centralized request processing and logging.
- Dependency injection improves testability and modularity.
- Pytest fixtures isolate test resources.
- HTTP status codes communicate API outcomes.
- Makefiles standardize engineering workflows.
- Clean-clone testing exposes hidden dependencies.
- Statement coverage does not guarantee complete correctness.

### Gate 1 Status

- Implementation and reproducibility requirements: Passed.
- Project charter: Completed and committed.
- Formal independent coding assessment: Deferred by project lead.
- Formal technical knowledge verification: Outstanding.
- Overall formal Gate 1 assessment: Pending completion
  of outstanding assessment requirements.


## Week 9 - NumPy, pandas, Data Quality and Corpus Design

Date: December 26, 2026

### Projects Implemented

1. NumPy and pandas numerical and structured data analysis.
2. Synthetic data profiling, cleaning and leakage documentation.
3. Versioned corpus of 15 synthetic employee policy documents.
4. Trusted link registry and local demonstration intranet.
5. Development evaluation dataset expanded from 20 to 50 items.
6. Pydantic corpus validation, automated tests and data card.

### Verified Results

- Original automated tests: 74 passing.
- New automated tests: 7 passing.
- Total automated tests: 81 passing, 2 optional live tests skipped.
- SQL reference evaluation: 20/20 passing.
- Policy corpus: 15 validated documents.
- Link registry: 15/15 policy URLs verified.
- Development dataset: 20 SQL and 30 policy questions.

### Key Engineering Lessons

- NumPy supports numerical computation.
- pandas supports structured data analysis and cleaning.
- Data leakage can artificially inflate model performance.
- Metadata supports document provenance and governance.
- Trusted link registries constrain source URL selection.
- Schema validation helps prevent malformed data.
- Data cards communicate dataset limitations and intended use.
- Reference-data validation does not establish LLM accuracy.

### Assessment Status

Week 9 implementation and local validation passed.
Clean-clone verification passed on December 26, 2026.
All 81 automated tests passed, the database was regenerated,
all 50 evaluation records were validated, and the intranet
was regenerated without changes to tracked files.


## Week 10 — Probability, Statistics, Linear Algebra and AI Evaluation

### Learning Objectives

- Conditional probability and Bayes' theorem.
- Confusion matrices and classification metrics.
- Accuracy, precision, recall, specificity, and F1 score.
- Majority-class baseline comparisons.
- Vector dot products and matrix multiplication.
- Cosine similarity and vector projection.
- Recall@5 and exact-match answer evaluation.
- Tool/API correctness evaluation.
- Wilson 95% confidence intervals.
- Paired McNemar statistical testing.

### Engineering Deliverables

- Five Python practice demonstrations.
- Reusable evaluation metrics module.
- Reusable statistical evaluation module.
- Evaluation methodology documentation.
- 32 new automated evaluation tests.

### Verified Results

- Previous automated tests: 81 passing.
- New automated tests: 32 passing.
- Total automated tests: 113 passing.
- Optional live ServiceNow tests: 2 skipped.
- SQL reference evaluation: 20/20 passing.
- Policy corpus: 15 validated documents.
- Development evaluation dataset: 50 validated questions.

### Statistical Demonstration

Observed accuracy remained at 80% across three sample sizes.

| Sample Size | Wilson 95% CI | CI Width |
|---:|---|---:|
| 30 | 62.7%-90.5% | 27.8 percentage points |
| 100 | 71.1%-86.7% | 15.5 percentage points |
| 150 | 72.9%-85.6% | 12.7 percentage points |

The synthetic paired model comparison demonstrated:

- Baseline accuracy: 40%.
- Candidate accuracy: 80%.
- Exact McNemar p-value: 0.0386.
- Statistically significant difference at the 5% threshold.

### Key Engineering Lessons

- High accuracy can conceal poor minority-class performance.
- Precision and recall measure different types of errors.
- Cosine similarity supports vector-based document retrieval.
- Retrieval accuracy and answer accuracy are distinct metrics.
- Larger representative evaluation samples reduce uncertainty.
- Paired statistical testing helps identify meaningful changes.
- Statistical significance does not establish production readiness.
- Regression testing helps detect unintended software changes.

### Assessment Status

Week 10 implementation and local regression testing passed
on December 28, 2026.

Clean-clone reproducibility verification passed on December 28, 2026.

All 113 automated tests passed, 2 optional live ServiceNow tests
were skipped, the database was regenerated successfully, and
all 50 development evaluation records were validated.

The evaluation metrics, Wilson confidence intervals, and exact
McNemar test reproduced their expected demonstration results
in a freshly installed Python environment.

GitHub integration is tracked through the Week 10 pull request.

All AI evaluation demonstration results are synthetic.
The deferred formal Gate 1 assessment remains outstanding.

## Week 11 — Machine Learning and Information Retrieval

### Learning objectives

- Understand term frequency and inverse document frequency.
- Understand cosine similarity and lexical document ranking.
- Implement BM25 retrieval.
- Understand logistic regression, sigmoid activation,
  loss functions and gradient descent.
- Develop a text-based binary route classifier.
- Evaluate models against a majority-class baseline.
- Apply statistical evaluation methods introduced in Week 10.
- Understand uncertainty handling and data leakage prevention.

### Practice implementations

- practice/week11/tfidf_demo.py
- practice/week11/bm25_demo.py
- practice/week11/logistic_regression_demo.py
- practice/week11/route_classifier_demo.py

### AskGov engineering implementations

- src/askgov/bm25.py
- src/askgov/route_classifier.py
- data/route_training.jsonl
- scripts/evaluate_baselines.py
- scripts/extend_week11_eval.py
- tests/test_bm25.py
- tests/test_route_classifier.py

### Evaluation dataset

- 16 separate synthetic classifier training questions.
- 8 SQL and 8 policy training questions.
- 100 development evaluation questions.
- 40 SQL and 60 policy evaluation questions.
- 15 synthetic policy documents.
- 4 question formulations per policy document.
- Zero exact normalized training/evaluation overlap.

The original 50 evaluation records were preserved.
The additional 50 records are paraphrased counterparts
with unchanged reference answers.

### Evaluation comparison

| Metric | 50 questions | 100 questions |
|---|---:|---:|
| Baseline accuracy | 60.0% | 60.0% |
| Route accuracy | 92.0% | 90.0% |
| Policy Recall@1 | 93.3% | 91.7% |
| Policy Recall@5 | 96.7% | 96.7% |
| Link Recall@5 | 96.7% | 96.7% |
| Uncertain predictions | 3 | 8 |

### Key engineering lessons

- TF-IDF gives greater importance to distinctive terms.
- BM25 accounts for term frequency saturation and
  document length.
- Logistic regression learns classification weights
  through optimization.
- Training accuracy does not establish generalization.
- Uncertainty handling helps avoid forced classifications.
- Retrieval recall and route accuracy measure different
  system components.
- Larger development datasets may reveal model weaknesses.
- Exact duplicate detection does not eliminate semantic
  data leakage.
- Correlated paraphrases limit statistical inference.
- Regression testing protects existing application behavior.

### Verification status

- 12 new automated tests passed.
- 125 total automated tests passed.
- 2 optional live ServiceNow tests skipped.
- 40/40 SQL reference evaluations passed.
- All corpus validation checks passed.

Week 11 implementation, local regression testing and
clean-clone reproducibility verification passed.

The fresh environment reproduced all 125 passing automated
tests, 40 SQL reference evaluations, 100 development records,
and the expected classification and retrieval metrics.

GitHub merge and formal closeout remain pending.

The deferred formal Gate 1 assessment remains outstanding.

## Week 12 — Transformers, Tokenization and Embeddings

### Learning Objectives

- Understand tokenization and attention mechanisms.
- Implement a reproducible next-character predictor.
- Generate local semantic embeddings.
- Compare keyword and dense retrieval approaches.
- Understand open-weight models and quantization.
- Secure local notebook kernel communication.

### Experimental Results

- BPE token reduction: 48.4%.
- Next-character training loss: 3.0899 to 1.4097.
- Next-character training accuracy: 46.2%.
- Next-character validation accuracy: 51.0%.
- Policy documents embedded: 15.
- Database schema descriptions embedded: 4.
- Embedding dimensions: 768.
- Dense Recall@1: 98.3%.
- Dense Recall@5: 100.0%.
- BM25 Recall@5: 96.7%.
- McNemar p-value: 0.500000.

### Automated Testing

- Embedding tests: 6 passed.
- Dense retrieval tests: 6 passed.
- Full regression suite: 137 passed, 2 skipped.

### Reproducibility and Security

- Lab B notebook executed twice successfully.
- Fixed-seed output comparison passed.
- Learning curve SHA-256 comparison passed.
- CurveZMQ encryption compatibility verified.
- TCP kernel encryption enforced.
- Encrypted notebook executions verified.

### Engineering Lessons

Dense retrieval can recover relevant documents even
when user questions use different terminology.

Retrieval accuracy must be distinguished from answer
accuracy and statistical significance.

Reproducibility, dependency management and security
are essential engineering responsibilities.

### Governance

Results are limited to synthetic development data.

The deferred formal Gate 1 assessment remains
outstanding.

### Verification Status

- Implementation commit: 4a614be.
- Clean-clone verification: Passed.
- Fresh Python virtual environment installation: Passed.
- Dependency compatibility: Passed.
- Regression suite: 137 passed, 2 skipped.
- SQL evaluation and corpus validation: Passed.
- Dense Recall@1 reproduced: 98.3%.
- Dense Recall@5 reproduced: 100.0%.
- Encrypted Jupyter kernel execution: Passed.
- Fixed-seed notebook reproducibility: Passed.
- Learning curve SHA-256 comparison: Passed.

Clean-clone verification reused the locally installed
Ollama runtime and Nomic Embed Text model.

Formal GitHub merge and Week 12 closeout pending.