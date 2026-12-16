"""SQL access restrictions for AskGov."""

import json
import sqlite3
from importlib.resources import files

import sqlglot
from sqlglot import exp
from sqlglot.errors import SqlglotError

from pydantic import BaseModel, ConfigDict


class SQLSecurityError(ValueError):
    """Raised when a query violates security rules."""


class SQLAllowlist(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )

    allowed_columns: dict[str, list[str]]
    allowed_functions: list[str]


def load_allowlist() -> SQLAllowlist:
    try:
        config_file = files("askgov").joinpath(
            "sql_allowlist.json"
        )

        data = json.loads(
            config_file.read_text(encoding="utf-8")
        )

        return SQLAllowlist.model_validate(data)

    except (OSError, ValueError) as error:
        raise SQLSecurityError(
            "Unable to load SQL allowlist configuration."
        ) from error


allowlist = load_allowlist()

ALLOWED_COLUMNS = {
    table: set(columns)
    for table, columns in allowlist.allowed_columns.items()
}

ALLOWED_FUNCTIONS = set(allowlist.allowed_functions)


def validate_query(query: str) -> None:
    if not query.strip():
        raise SQLSecurityError(
            "SQL query cannot be empty."
        )

    try:
        statements = sqlglot.parse(
            query,
            read="sqlite"
        )

    except SqlglotError as error:
        raise SQLSecurityError(
            "Invalid SQL statement."
        ) from error

    if len(statements) != 1:
        raise SQLSecurityError(
            "Only one SQL statement is permitted."
        )

    statement = statements[0]

    if not isinstance(statement, exp.Select):
        raise SQLSecurityError(
            "Only SELECT queries are permitted."
        )


def authorize_sql(
    action: int,
    arg1: str | None,
    arg2: str | None,
    database: str | None,
    source: str | None
) -> int:

    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK

    if action == sqlite3.SQLITE_READ:
        table = (arg1 or "").lower()
        column = (arg2 or "").lower()

        if table in ALLOWED_COLUMNS:
            if database == "main" and column in ALLOWED_COLUMNS[table]:
                return sqlite3.SQLITE_OK

            if database in ("main", None) and column == "":
                return sqlite3.SQLITE_OK

        return sqlite3.SQLITE_DENY

    if action == sqlite3.SQLITE_FUNCTION:

        function = (arg2 or "").lower()

        if function in ALLOWED_FUNCTIONS:
            return sqlite3.SQLITE_OK

    return sqlite3.SQLITE_DENY
