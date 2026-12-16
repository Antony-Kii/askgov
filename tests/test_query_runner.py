"""Automated database authorization tests."""

import sqlite3
from pathlib import Path

import pytest

from askgov.query_runner import QueryRunner
from askgov.sql_guard import SQLSecurityError


@pytest.fixture
def database_path(tmp_path: Path) -> Path:
    path = tmp_path / "test_askgov.sqlite"

    connection = sqlite3.connect(path)

    try:
        connection.executescript("""
            CREATE TABLE incident (
                priority INTEGER,
                state TEXT,
                caller_id TEXT,
                short_description TEXT
            );

            INSERT INTO incident VALUES (
                2, 'new', 'EMP001', 'Password reset'
            );

            CREATE TABLE sys_user (
                name TEXT
            );

            INSERT INTO sys_user VALUES ('Jordan');
        """)

        connection.commit()

    finally:
        connection.close()

    return path


def test_allowed_query(database_path):
    runner = QueryRunner(database_path)

    result = runner.run_query(
        "SELECT COUNT(*) FROM incident;"
    )

    assert result == [(1,)]


@pytest.mark.parametrize(
    "query",
    [
        "SELECT * FROM sys_user;",
        "SELECT COUNT(*) FROM sys_user;",
        "SELECT caller_id FROM incident;",
        "SELECT short_description FROM incident;",
        "SELECT random();",
        "PRAGMA table_info(incident);",
    ],
)
def test_unauthorized_query(database_path, query):
    runner = QueryRunner(database_path)

    with pytest.raises(SQLSecurityError):
        runner.run_query(query)
