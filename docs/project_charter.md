
# AskGov Project Charter v0.1

## Project Information

- Project: AskGov
- Product: Hybrid Enterprise Employee Services Assistant
- Project Lead: Antony K.
- Charter Date: December 24, 2026
- Status: Prototype Development

## Mission

Build a secure, AI-powered enterprise assistant that
enables employees to access authorized organizational
information, IT support services, and HR resources
through natural language.

The ultimate goal is to establish AskGov as a unified,
intelligent employee-services assistant that connects
existing enterprise systems and information sources
through a single conversational interface.

AskGov will enable employees to discover organizational
information, retrieve relevant policies and documents,
access employee services, and receive direct links to
authoritative enterprise resources without having to
manually navigate multiple disconnected platforms.

## Problem Statement

Enterprise employees must navigate multiple disconnected
systems to retrieve information, track support requests,
and locate organizational policies.

This creates inefficiencies, increases administrative
workload, and delays access to essential services.

Currently, employees rely on an Employee Directorate
page that serves as a central directory containing links
to various organizational websites, applications,
employee services, and information repositories.

Although this directory provides a centralized starting
point, employees must still determine which system
contains the information they need, navigate to that
system, and manually search for the appropriate resource.

Organizational information is distributed across multiple
platforms, making information discovery time-consuming,
particularly for employees unfamiliar with the
organization's systems and processes.

AskGov seeks to reduce these barriers by providing a
unified conversational interface while preserving
data security, privacy, and role-based access controls.

## Current Enterprise Environment

The existing enterprise environment includes the
following systems, services, and information sources:

- Employee Directorate Page:
  Central directory linking employees to organizational
  systems, resources, and services.

- Training and Development:
  Employee training, professional development, learning
  resources, and certification opportunities.

- Employee Benefits:
  Benefits information, enrollment resources, and
  employee guidance.

- Timecard Submission:
  Employee time and attendance reporting services.

- Electronic Official Personnel Folder (eOPF):
  Highly sensitive employee personnel records containing
  personally identifiable information (PII).

- IT Self-Service Portal:
  IT service requests, technical support, incident
  reporting, and knowledge-based resources.

- Employee Performance Management:
  Performance management resources, evaluations, and
  related employee services.

- Travel and Expense Management:
  Travel authorizations, expense submissions, reimbursement
  information, and travel-related resources.

- Microsoft SharePoint:
  Organizational policies, procedures, program documents,
  guidance, and enterprise knowledge repositories.

- Maestro:
  Program and project information, organizational
  documentation, and knowledge repositories.

- ServiceNow:
  IT incidents, service requests, knowledge articles,
  telework policies, forms, and other employee-service
  resources.

- Microsoft 365 and Microsoft Teams:
  Enterprise productivity, communication, collaboration,
  and employee engagement platforms.

These systems will serve as potential information sources
and integration targets for AskGov, subject to technical
feasibility, system-owner approval, access permissions,
and security requirements.

## Future-State Product Vision

The ultimate product vision is to embed AskGov within
Microsoft Teams as a Hybrid Enterprise Employee Services
Assistant that employees can interact with directly
through their existing workplace communication platform.

Employees will be able to submit natural language
questions and requests without needing to know which
enterprise system contains the relevant information.

AskGov will identify the employee's intent, determine
the appropriate authorized information source, retrieve
relevant information, and provide a contextual response.

Where applicable, AskGov will provide:

- Direct answers to employee-service questions.
- Links to authoritative policies, documents, and forms.
- Links to the appropriate enterprise application.
- Relevant document summaries.
- Source references and citations.
- Authorized IT incident and service request information.
- Authorized operational and management insights.
- Guidance on organizational processes and procedures.

AskGov will provide an intelligent access layer across
existing enterprise systems rather than replace those
systems or become a new system of record.

## Example Employee Use Cases

Employees could interact with AskGov through Microsoft
Teams using questions such as:

- Where can I find the current telework policy?
- Can you provide the link to the telework request form?
- Where do I submit my timecard?
- What is the status of my IT support ticket?
- Where can I access my employee benefits information?
- What training opportunities are available to me?
- Where do I submit my travel reimbursement request?
- Where can I access my electronic personnel folder?
- Can you summarize the latest authorized travel policy?
- Where can I find documentation for a specific program?

AskGov will retrieve information from approved sources,
provide relevant answers where authorized, and direct
employees to the appropriate systems or documents.

## Target User Personas

### Employee (Employee)

- View their own IT incidents and service requests.
- Find authorized policies and HR information.
- Ask general employee service questions.
- Discover training and professional development resources.
- Locate employee forms, benefits, and service portals.
- Receive direct links to authoritative organizational
  documents and resources.

### IT Support (IT_Support)

- Review authorized IT service information.
- Analyze incident trends and operational metrics.
- Retrieve relevant troubleshooting resources.
- Access authorized technical knowledge articles.
- Identify recurring IT service issues.
- Support more efficient incident resolution.

### HR Administrator (HR_Admin)

- Retrieve authorized HR policies and procedures.
- Access permitted employee-service information.
- Support routine HR inquiries.
- Locate employee-service forms and administrative guidance.
- Support consistent delivery of HR information.
- Reduce repetitive administrative inquiries.

### HR Supervisor (HR_Supervisor)

- Review authorized aggregate workforce metrics.
- Monitor HR service performance.
- Support management decision-making without
  unnecessary disclosure of employee information.
- Identify recurring HR service issues and trends.
- Review authorized operational reports.

### Executive (Executive)

- Access authorized executive-level organizational insights.
- Review aggregate enterprise operational metrics.
- Retrieve authorized program and project information.
- Access strategic policies, reports, and briefing materials.
- Identify organizational service trends and emerging issues.
- Support data-informed executive decision-making without
  unnecessary exposure of individual employee records.

## Preliminary Security and Privacy Boundaries

AskGov will preserve the security boundaries of the
underlying enterprise systems and enforce authorization
before retrieving or presenting protected information.

Access to AskGov will not independently grant employees
additional permissions within connected enterprise systems.

For highly sensitive systems such as eOPF, the initial
scope will be limited to providing navigation assistance
and authorized links to the official system.

Direct retrieval, storage, indexing, or AI processing of
sensitive personnel records is excluded from the initial
prototype and will require separate security, privacy,
and governance reviews before consideration.

The development and portfolio environments will use
synthetic data, mock enterprise resources, and approved
developer or sandbox environments.

Real employee personnel records, restricted government
information, production credentials, and unauthorized
organizational documents will not be used in the
development or public portfolio environment.


## Product Release Strategy

AskGov will be developed incrementally through three
controlled release slices aligned with the AI Engineer
Roadmap v5.0.

### Release 1 - Enterprise Knowledge Assistant

Target: Week 22, Gate 3

- Natural language policy and knowledge retrieval.
- Retrieval-Augmented Generation (RAG).
- Permission-aware document retrieval.
- Source citations and validated document links.
- Employee resource and service discovery.
- Deployment to a personal Azure sandbox environment.

### Release 2 - Personalized Employee Services

Target: Weeks 23-30, Gate 4

- ServiceNow REST API integration.
- Authorized retrieval of individual employee tickets.
- Identity-aware service access.
- Secure, non-PII IT service analytics.
- Access enforcement through deterministic application code.

### Release 3 - Supervised HR Reporting

Target: Week 30, Gate 4

- Predefined, permission-checked HR reporting operations.
- Human-in-the-loop approval workflows.
- HR Administrator and HR Supervisor authorization.
- Prevention of unauthorized access and self-approval.
- Auditable report requests, approvals, and delivery.
- Approved HR report results delivered directly to the
  authorized interface without passing through the model.

### Long-Term Enterprise Expansion

Future capabilities may include:

- Native Microsoft Teams integration.
- Additional SharePoint and Microsoft Graph integrations.
- Maestro information discovery.
- Employee benefits and training resource navigation.
- Timecard, travel, and performance service navigation.
- Authorized executive-level analytics and reporting.
- Centralized observability and operational dashboards.

The portfolio implementation will use a Teams-style
web interface. Native Microsoft Teams integration is
a stretch goal using an independently authorized test
environment.

A real organizational deployment will require separate
authorization, system-owner approval, and governance
reviews.

## Success Criteria and Performance Targets

### AI Quality and Security Metrics

| Metric | Target |
| --- | --- |
| Policy and document retrieval Recall@5 | >=85% |
| Answer accuracy | >=90% |
| Tool and API execution accuracy | >=95% |
| Valid and authorized source links | 100% |
| Unauthorized data disclosures in security tests | 0 |
| Unauthorized HR approvals in security tests | 0 |

### Operational and Business Metrics

| Metric | Target |
| --- | --- |
| P95 retrieval latency | <=2 seconds |
| P95 end-to-end response latency | <=8 seconds |
| Information discovery time reduction | >=50% |
| Benchmark employee task completion | >=90% |
| Cost per 1,000 queries | Measure and optimize |

These targets are initial prototype objectives and
will be evaluated under documented test conditions.

Business efficiency will be measured using simulated
employee tasks, comparing manual information discovery
against AskGov-assisted information discovery.

Production performance commitments will not be made
without representative operational testing.

## Evaluation Strategy

AskGov will maintain two separate evaluation datasets:

- Development evaluation dataset: 100 questions.
- Sealed evaluation dataset: 150 questions.

The evaluation framework will measure retrieval quality,
answer accuracy, tool execution accuracy, security,
latency, and operational cost.

Accuracy and retrieval results will include appropriate
confidence intervals. Model comparisons will use paired
statistical tests where applicable.

The sealed evaluation dataset will not be used for
prompt development, model fine-tuning, or routine
development testing.

Security validation will include unauthorized access
attempts, identity manipulation, prompt injection,
and attempts to retrieve restricted information.

Security violations will block release regardless
of overall AI accuracy.

## Portfolio and Enterprise Deployment Strategy

The portfolio implementation will represent a fictional
organization called Meridian Employee Services Agency.

All employee records, policies, tickets, office
locations, and organizational documents used in the
prototype will be synthetic.

The prototype will demonstrate enterprise AI engineering
capabilities without relying on actual agency systems,
accounts, credentials, or organizational data.

The portfolio and potential CIO demonstration will
clearly distinguish real technical integrations from
simulated enterprise services.

Any future production implementation will be treated
as a separate, formally authorized organizational
initiative.



## Observability and Operational Monitoring

AskGov will incorporate Grafana as a core engineering
deliverable for application observability, AI performance
monitoring, security monitoring, and operational analysis.

The proposed observability technology stack includes:

- OpenTelemetry for application instrumentation.
- Prometheus for time-series metrics.
- Grafana Loki for centralized application logging.
- Grafana Tempo for distributed request tracing.
- Grafana for dashboards, visualization, and alerting.

Observability dashboards will be developed incrementally
throughout the engineering roadmap.

### Application Operations Dashboard

- API request volume and throughput.
- API availability and success rates.
- HTTP response status distribution.
- P50 and P95 response latency.
- Application errors and resource utilization.

### AI Model Performance Dashboard

- Answer accuracy from evaluation runs.
- Document retrieval Recall@5.
- Model inference latency.
- Token consumption and estimated inference costs.
- Tool execution accuracy.
- Model comparison and evaluation results.

### Security and Governance Dashboard

- Unauthorized access attempts and access denials.
- SQL security policy rejections.
- Prompt injection security test outcomes.
- HR approval and rejection events.
- Security regression test results.

### Enterprise Integration Dashboard

- ServiceNow API availability and response latency.
- Document retrieval and indexing performance.
- Database connectivity.
- External API failures and retry events.

Telemetry will exclude sensitive employee information,
raw prompts containing protected information, personnel
records, credentials, and restricted document contents.

Grafana access will be restricted to authorized
operational and administrative users.

The final portfolio demonstration will include live
operational dashboards using synthetic data and
documented performance measurements.


## Security and Governance Principles

AskGov will follow a security-by-design and
privacy-by-design engineering approach.

The following controls are mandatory:

- Identity verification before protected resource access.
- Role-based access control and least privilege.
- Authorization enforcement through deterministic code.
- Permission-aware document retrieval.
- Source-level access restrictions.
- Read-only SQL access for approved non-PII analytics.
- ServiceNow access through authorized REST API operations.
- Human approval for sensitive HR reporting operations.
- Prevention of unauthorized access and self-approval.
- Output validation and sensitive information protection.
- Prompt injection and security regression testing.
- Audit logging and operational monitoring.
- Fail-closed behavior when authorization cannot be verified.

The AI model will interpret user intent but will not
independently determine access permissions.

Access authorization will be enforced by the application
and underlying enterprise systems.

Executive status will not automatically grant unrestricted
access to sensitive employee information.

## Data Management Policy

The portfolio and development environments will use
100% synthetic enterprise data.

Permitted development data includes:

- Synthetic employee records.
- Fictional organizational policies and documents.
- Synthetic IT incidents and service requests.
- Simulated HR reporting data.
- Publicly available, appropriately licensed resources.
- Data from approved personal developer environments.

Prohibited development data includes:

- Actual employee personnel records.
- Government or organizational production data.
- Restricted or classified information.
- Production authentication credentials.
- Unauthorized organizational documents.
- Actual employee personally identifiable information.

Credentials and API keys will be protected through
appropriate secret management mechanisms and excluded
from source control.

## Portfolio Scope and Non-Goals

The AskGov portfolio is an independently developed
educational and engineering demonstrator.

The portfolio will not:

- Connect to unauthorized government or enterprise systems.
- Process actual employee personnel records.
- Replace existing enterprise systems of record.
- Perform autonomous personnel or employment decisions.
- Execute unauthorized modifications to enterprise records.
- Allow AI models to independently override access controls.
- Use actual agency branding or represent itself as an
  officially approved government application.
- Claim production authorization or security certification.
- Represent simulated evaluation results as actual results.

Native production Microsoft Teams integration and
deployment within an actual government environment are
outside the initial portfolio scope.

## Project Budget and Resource Management

The technical lab budget is limited to $1,000.

| Budget Category | Allocation |
| --- | --- |
| AI model API usage | $350 |
| Azure cloud hosting | $350 |
| Cloud GPU experiments | $100 |
| Contingency reserve | $200 |
| Total technical lab budget | $1,000 |

Budget management controls include:

- Establish API spending controls before model usage.
- Configure an Azure budget alert at $50 per month.
- Monitor cloud costs and stop idle resources.
- Record actual project expenditures weekly.
- Document justification for contingency spending.
- Prioritize local development and inference where practical.

Grafana and its supporting observability components will
initially be implemented locally where practical.

Any additional hosted observability expenditure must
remain within the authorized personal project budget.

Cloud budget alerts will be treated as monitoring
controls, not automatic spending limits.

## Certification and Professional Development Budget

Certification expenses are separate from the technical
lab budget.

- AI-103: Approximately $165, subject to price verification.
- AIGP: Approximately $799, planned after Week 48,
  subject to price verification.

Potential employer training reimbursement opportunities
will be explored through applicable approval processes.

## Federal Ethics and Professional Boundaries

AskGov is an independently developed educational project
using personal equipment, personal resources, and
synthetic data.

The project will be kept separate from official agency
systems, accounts, credentials, and production data.

Any potential workplace demonstration, outside professional
activity, commercialization, or organizational adoption
will be subject to applicable ethics guidance and
required approvals.

### Ethics Review Status

- Status: APPROVED
- Ethics inquiry: Completed.
- Personal AI engineering and portfolio project:
  Approved by the agency ethics office.

The project will continue to operate within the scope
and conditions of the ethics approval.

AskGov will remain an independently developed project
using personal equipment, personal resources, and
synthetic data.

Any future commercialization, organizational adoption,
or production deployment will be subject to applicable
ethics guidance and separate approvals where required.

A future agency pilot will require appropriate sponsorship,
system ownership, security, privacy, records management,
accessibility, and AI governance reviews.

The portfolio's governance documentation demonstrates
engineering preparedness and does not constitute formal
government authorization.

