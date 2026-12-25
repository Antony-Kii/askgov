import sqlite3
import json
import logging
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from askgov.api import app, get_query_runner
from askgov.observability import request_logger
from askgov.query_runner import QueryRunner


@pytest.fixture
def capture_request_logs(caplog, monkeypatch):
    monkeypatch.setattr(request_logger, "propagate", True)
    caplog.set_level(logging.INFO, logger=request_logger.name)
    return caplog


def get_events(caplog):
    return [
        json.loads(record.getMessage())
        for record in caplog.records
        if record.name == request_logger.name
    ]


def test_request_logging(capture_request_logs):
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200

    events = get_events(capture_request_logs)

    assert len(events) == 1

    event = events[0]

    assert event["event"] == "http_request"
    assert event["service"] == "AskGov"
    assert event["method"] == "GET"
    assert event["path"] == "/health"
    assert event["status_code"] == 200
    assert event["duration_ms"] >= 0
    assert event["timestamp"]

    assert (
        event["request_id"]
        == response.headers["X-Request-ID"]
    )


def test_unique_request_ids(capture_request_logs):
    with TestClient(app) as client:
        first = client.get("/health")
        second = client.get("/health")

    first_id = first.headers["X-Request-ID"]
    second_id = second.headers["X-Request-ID"]

    assert first_id != second_id

    assert UUID(first_id).version == 4
    assert UUID(second_id).version == 4

    events = get_events(capture_request_logs)

    assert len(events) == 2
    assert events[0]["request_id"] == first_id
    assert events[1]["request_id"] == second_id


def test_security_rejection_logging(
    capture_request_logs, tmp_path, monkeypatch
):
    database_path = tmp_path / "observability.sqlite"

    connection = sqlite3.connect(database_path)

    try:
        connection.execute("""
            CREATE TABLE incident (
                priority INTEGER,
                state TEXT,
                caller_id TEXT
            )
        """)

        connection.execute("""
            INSERT INTO incident
            VALUES (2, 'new', 'EMP001')
        """)

        connection.commit()

    finally:
        connection.close()

    monkeypatch.setitem(
        app.dependency_overrides,
        get_query_runner,
        lambda: QueryRunner(database_path),
    )

    with TestClient(app) as client:
        response = client.post(
            "/query",
            json={"sql": "SELECT caller_id FROM incident;"},
        )

    assert response.status_code == 403

    events = get_events(capture_request_logs)

    assert len(events) == 1
    assert events[0]["status_code"] == 403
    assert events[0]["path"] == "/query"

    assert "caller_id" not in json.dumps(events)


def test_sensitive_data_not_logged(capture_request_logs):
    with TestClient(app) as client:
        response = client.get(
            "/tickets/me",
            params={"private": "PRIVATE_QUERY_MARKER"},
            headers={
                "Authorization": "Bearer PRIVATE_TOKEN_MARKER",
                "X-Request-ID": "PRIVATE_ID_MARKER",
            },
        )

    assert response.status_code == 200

    events = get_events(capture_request_logs)
    logged_data = json.dumps(events)

    assert len(events) == 1
    assert "PRIVATE_QUERY_MARKER" not in logged_data
    assert "PRIVATE_TOKEN_MARKER" not in logged_data
    assert "PRIVATE_ID_MARKER" not in logged_data
    assert "INC001" not in logged_data
    assert "INC002" not in logged_data
