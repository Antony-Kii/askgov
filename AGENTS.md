# AskGov Engineering Rules

## Development

- Define acceptance criteria before implementation.
- Use strict type hints and modular Python code.
- Maintain separation of concerns.
- Keep changes small and reviewable.
- Preserve existing coursework in `practice/`.
- Document dependencies and architectural decisions.

## Data and Security

- Use only synthetic enterprise data and public learning datasets.
- Never commit credentials, secrets, PII or internal government information.
- Enforce authorization through application code, not AI models.
- Deny access by default.
- Reject unverified resource links.

## Database and API Access

- Use read-only database connections for analytics.
- Allow only validated SELECT queries against approved tables and columns.
- Reject write operations and stacked SQL statements.
- Prohibit model-generated SQL against personnel records.
- Access ServiceNow through authorized REST API operations.

## HR Reporting

- Use predefined, parameterized operations.
- Require requester authorization and supervisor approval.
- Prohibit self-approval.
- Keep sensitive HR results out of model context.
- Audit requests, approvals and execution.

## Testing

- Review all Git diffs before committing.
- Test successful operations and failure scenarios.
- Never bypass failing security tests.
- Keep sealed evaluation datasets out of AI assistant context.

Standard commands once package and test configuration are implemented:

```bash
python -m pip install -e .
python -m pytest
```

## Documentation

- Distinguish implemented, planned and simulated functionality.
- Document known limitations.
- Update documentation alongside code changes.
