"""Automated tests for AskGov SQL security rules."""
import askgov.sql_guard as sql_guard

import pytest

from askgov.sql_guard import (
    SQLSecurityError,
    validate_query,
)


def test_valid_select():
    validate_query("SELECT * FROM Artist;")


@pytest.mark.parametrize(
    "query",
    [
        "INSERT INTO Artist (Name) VALUES ('Test');",
        "UPDATE Artist SET Name = 'Test';",
        "DELETE FROM Artist;",
        "DROP TABLE Artist;",
        "ALTER TABLE Artist ADD COLUMN Test TEXT;",
    ],
)
def test_blocked_sql_operations(query):
    with pytest.raises(SQLSecurityError):
        validate_query(query)


def test_blocked_stacked_sql():
    with pytest.raises(SQLSecurityError):
        validate_query(
            "SELECT * FROM Artist; DELETE FROM Artist;"
        )


def test_empty_query():
    with pytest.raises(SQLSecurityError):
        validate_query("")


def test_missing_allowlist(monkeypatch, tmp_path):
    monkeypatch.setattr(
        sql_guard,
        "files",
        lambda package: tmp_path
    )

    with pytest.raises(sql_guard.SQLSecurityError):
        sql_guard.load_allowlist()


def test_invalid_allowlist(monkeypatch, tmp_path):
    config_file = tmp_path / "sql_allowlist.json"

    config_file.write_text(
        '{"allowed_columns": []}',
        encoding="utf-8"
    )

    monkeypatch.setattr(
        sql_guard,
        "files",
        lambda package: tmp_path
    )

    with pytest.raises(sql_guard.SQLSecurityError):
        sql_guard.load_allowlist()
