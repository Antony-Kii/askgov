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

