# AskGov API Contract v0.1

## Purpose

Provide controlled access to enterprise services
and synthetic ticket information.

## Planned Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Service availability |
| GET | /schema | Permitted database metadata |
| POST | /query | Read-only SQL queries |
| GET | /tickets/me | Authenticated user's incidents |

## Ticket Connector

Interface: TicketSource.get_my_incidents(user)

Supported data sources:
- Local synthetic SQLite database
- ServiceNow Table API

Example successful response:

```json
{
    "incidents": [
        {
            "number": "INC001",
            "priority": 2,
            "state": "new"
        }
    ]
}
```

## Proposed Aggregate Reporting

Report: Open incidents by department.

SQL operations:
- JOIN incident and sys_user using caller_id.
- Filter new and in_progress incidents.
- GROUP BY department.
- COUNT matching incidents.

Example aggregate response:

```json
{
    "IT": 3,
    "HR": 3
}
```

This report is restricted to authorized reporting users.
The existing SQL allowlist remains unchanged.

## HTTP Status Codes

- 200: Successful request
- 400: Invalid request
- 401: Authentication required or invalid
- 403: Access forbidden
- 404: Resource not found
- 429: Rate limit exceeded
- 500: Internal server error
- 503: Service temporarily unavailable

## Security Requirements

- Read-only database and ServiceNow access.
- Enforce authorization in application code.
- Use the authenticated identity for personal tickets.
- Never trust an employee ID supplied by a language model.
- Keep credentials outside source code.
- Preserve existing SQL security restrictions.

## Reliability Requirements

- Configure HTTP timeouts.
- Use bounded retries for transient GET failures.
- Test HTTP 429 and retryable 5xx responses.
- Apply exponential backoff.
- Return structured error responses.
