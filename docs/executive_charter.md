
# AskGov | Executive Project Charter v0.1

**Product:** Hybrid Enterprise Employee Services Assistant  
**Project Lead:** Antony K.  
**Date:** December 24, 2026  
**Status:** Prototype Development  
**Ethics Review:** Approved for personal project development

## Mission and Business Opportunity

Build a secure AI-powered enterprise assistant that
simplifies access to authorized organizational
information, IT services, HR resources, policies,
documents, and employee-service applications.

Employees currently navigate disconnected enterprise
systems, creating inefficiencies and administrative
burdens. AskGov will provide a unified conversational
access layer, ultimately integrated into Microsoft Teams,
without replacing existing systems of record.

## Target Users

Employee, IT Support, HR Administrator, HR Supervisor,
and Executive.

## Product Release Strategy

| Release | Capability | Target |
| --- | --- | --- |
| 1 | Policy retrieval, citations, and resource links | Week 22 |
| 2 | Personalized ServiceNow ticket retrieval | Weeks 23-30 |
| 3 | Supervised HR reporting and approvals | Week 30 |

Future expansion includes native Microsoft Teams
integration, additional enterprise connectors, and
authorized executive analytics.

## Success Criteria

| Metric | Target |
| --- | --- |
| Document retrieval Recall@5 | >=85% |
| AI answer accuracy | >=90% |
| Tool execution accuracy | >=95% |
| P95 retrieval latency | <=2 seconds |
| P95 response latency | <=8 seconds |
| Information discovery time reduction | >=50% |
| Unauthorized disclosures in security tests | 0 |

Evaluation will use 100 development questions,
150 sealed questions, and a security attack suite.

## Architecture and Governance

FastAPI, LLM orchestration, permission-aware RAG,
ServiceNow REST APIs, Microsoft Graph, deterministic
authorization, supervised HR approvals, and Grafana
observability.

The prototype will use synthetic data, personal
equipment, and approved developer environments.

Direct processing of sensitive personnel records,
unauthorized enterprise access, autonomous employment
decisions, and production deployment are excluded.

Ethics approval applies to the personal project within
its approved scope. Any agency pilot requires separate
organizational authorization.

## Investment

Technical lab budget: $1,000, including model APIs
($350), Azure ($350), GPU experiments ($100), and
contingency ($200).

Separate certification estimates: AI-103 ($165) and
AIGP ($799, after Week 48), subject to price verification.

**Detailed reference:** [AskGov Project Charter](project_charter.md)
