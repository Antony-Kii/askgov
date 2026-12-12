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
