import os
from getpass import getpass
import sqlite3
from pathlib import Path
import httpx
import pytest
from fastapi.testclient import TestClient

from askgov.api import (
    app,
    DEMO_USER_ID,
    get_query_runner,
    get_current_user,
    get_ticket_source,
)
from askgov.query_runner import QueryRunner
from askgov.ticket_sources import (
    IncidentSummary,
    LocalTicketSource,
    ServiceNowTicketSource,
)


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "service": "AskGov",
    }


def test_schema_endpoint():
    with TestClient(app) as client:
        response = client.get("/schema")

    assert response.status_code == 200

    assert response.json() == {
        "allowed_columns": {
            "artist": ["artistid", "name"],
            "cmn_location": [
                "city", "name", "state", "sys_id"
            ],
            "incident": ["priority", "state"],
            "sc_request": ["request_state"],
        },
        "allowed_functions": ["count"],
    }


def test_schema_restricts_sensitive_metadata():
    with TestClient(app) as client:
        response = client.get("/schema")

    assert response.status_code == 200

    columns = response.json()["allowed_columns"]

    assert "sys_user" not in columns
    assert "caller_id" not in columns["incident"]
    assert "short_description" not in columns["incident"]
    assert "requested_for" not in columns["sc_request"]


@pytest.fixture
def query_client(tmp_path, monkeypatch):
    database_path = tmp_path / "test_api.sqlite"

    connection = sqlite3.connect(database_path)

    try:
        connection.executescript("""
            CREATE TABLE incident (
                priority INTEGER,
                state TEXT,
                caller_id TEXT
            );

            INSERT INTO incident VALUES
                (1, 'new', 'EMP001'),
                (2, 'in_progress', 'EMP002'),
                (3, 'closed', 'EMP003');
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
        yield client


def test_query_endpoint(query_client):
    response = query_client.post(
        "/query",
        json={"sql": "SELECT COUNT(*) FROM incident;"},
    )

    assert response.status_code == 200

    assert response.json() == {
        "rows": [[3]],
        "row_count": 1,
    }


@pytest.mark.parametrize(
    "sql",
    [
        "SELECT caller_id FROM incident;",
        "SELECT random();",
        "DELETE FROM incident;",
    ],
)
def test_query_security(query_client, sql):
    response = query_client.post(
        "/query",
        json={"sql": sql},
    )

    assert response.status_code == 403

    assert response.json() == {
        "detail": "SQL query rejected by security policy."
    }


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"sql": "   "},
        {"sql": 123},
        {"sql": "SELECT 1;", "extra": True},
        {"sql": "x" * 2001},
    ],
)
def test_query_invalid_request(query_client, payload):
    response = query_client.post(
        "/query",
        json=payload,
    )

    assert response.status_code == 422


def test_query_database_failure(tmp_path, monkeypatch):
    database_path = tmp_path / "missing.sqlite"

    monkeypatch.setitem(
        app.dependency_overrides,
        get_query_runner,
        lambda: QueryRunner(database_path),
    )

    with TestClient(app) as client:
        response = client.post(
            "/query",
            json={"sql": "SELECT COUNT(*) FROM incident;"},
        )

    assert response.status_code == 500

    assert response.json() == {
        "detail": "Database query failed."
    }


def test_query_unsupported_result(query_client):
    response = query_client.post(
        "/query",
        json={"sql": "SELECT 1e999;"},
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Unsupported query result."
    }


def test_query_error_documentation():
    with TestClient(app) as client:
        response = client.get("/openapi.json")

    assert response.status_code == 200

    responses = response.json()["paths"]["/query"]["post"]["responses"]

    assert {"200", "400", "403", "422", "500"} <= responses.keys()


def test_default_query_runner():
    runner = get_query_runner()

    expected_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "askgov.sqlite"
    )

    assert isinstance(runner, QueryRunner)
    assert runner.database_path == expected_path


def test_my_tickets_endpoint():
    with TestClient(app) as client:
        response = client.get("/tickets/me")

    assert response.status_code == 200

    assert response.json() == {
        "incidents": [
            {
                "number": "INC001",
                "priority": 2,
                "state": "new",
            },
            {
                "number": "INC002",
                "priority": 3,
                "state": "in_progress",
            },
        ]
    }


def test_ticket_identity_override_attempt():
    with TestClient(app) as client:
        original = client.get("/tickets/me")

        attempted = client.get(
            "/tickets/me",
            params={"user": "b" * 32},
        )

    assert attempted.status_code == 200
    assert attempted.json() == original.json()


def test_ticket_access_denied(monkeypatch):
    monkeypatch.setitem(
        app.dependency_overrides,
        get_current_user,
        lambda: "b" * 32,
    )

    with TestClient(app) as client:
        response = client.get("/tickets/me")

    assert response.status_code == 403

    assert response.json() == {
        "detail": "Ticket access denied."
    }


def test_ticket_retrieval_limit(monkeypatch):
    incidents = [
        IncidentSummary(
            number=f"INC{i:04d}",
            priority=2,
            state="new",
        )
        for i in range(101)
    ]

    monkeypatch.setitem(
        app.dependency_overrides,
        get_ticket_source,
        lambda: LocalTicketSource(
            allowed_user=DEMO_USER_ID,
            tickets_by_user={DEMO_USER_ID: incidents},
        ),
    )

    with TestClient(app) as client:
        response = client.get("/tickets/me")

    assert response.status_code == 503

    assert response.json() == {
        "detail": "Ticket source unavailable."
    }


@pytest.mark.parametrize(
    "scenario, expected_status",
    [
        ("success", 200),
        ("ownership_mismatch", 403),
        ("invalid_response", 503),
        ("upstream_error", 503),
    ],
)
def test_servicenow_api_integration(
    monkeypatch, scenario, expected_status
):
    def handler(request):
        assert request.method == "GET"

        assert request.url.path == (
            "/api/now/table/incident"
        )

        assert request.url.params["sysparm_query"] == (
            f"caller_id={DEMO_USER_ID}"
        )

        if scenario == "upstream_error":
            return httpx.Response(401)

        if scenario == "invalid_response":
            return httpx.Response(
                200,
                json={"result": "invalid"},
            )

        caller = (
            "b" * 32
            if scenario == "ownership_mismatch"
            else DEMO_USER_ID
        )

        return httpx.Response(
            200,
            json={
                "result": [
                    {
                        "number": "INC0010001",
                        "priority": "4",
                        "state": "1",
                        "caller_id": {"value": caller},
                    }
                ]
            },
        )

    async def override_ticket_source():
        async with httpx.AsyncClient(
            base_url="https://servicenow.example",
            transport=httpx.MockTransport(handler),
        ) as client:
            yield ServiceNowTicketSource(
                client=client,
                allowed_user=DEMO_USER_ID,
            )

    monkeypatch.setitem(
        app.dependency_overrides,
        get_ticket_source,
        override_ticket_source,
    )

    with TestClient(app) as client:
        response = client.get("/tickets/me")

    assert response.status_code == expected_status

    if scenario == "success":
        assert response.json() == {
            "incidents": [
                {
                    "number": "INC0010001",
                    "priority": 4,
                    "state": "new",
                }
            ]
        }
    elif scenario == "ownership_mismatch":
        assert response.json() == {
            "detail": "Ticket access denied."
        }
    else:
        assert response.json() == {
            "detail": "Ticket source unavailable."
        }


@pytest.mark.skipif(
    os.getenv("ASKGOV_LIVE_TEST") != "1",
    reason="Live ServiceNow API test disabled",
)
def test_live_servicenow_api(monkeypatch):
    from practice.week07.servicenow_demo import (
        BASE_URL,
        USERNAME,
        DEMO_USER,
    )

    password = getpass(
        "ServiceNow integration password: "
    )

    async def override_ticket_source():
        async with httpx.AsyncClient(
            base_url=BASE_URL,
            auth=(USERNAME, password),
            headers={"Accept": "application/json"},
            timeout=5.0,
        ) as client:
            yield ServiceNowTicketSource(
                client=client,
                allowed_user=DEMO_USER,
            )

    monkeypatch.setitem(
        app.dependency_overrides,
        get_current_user,
        lambda: DEMO_USER,
    )

    monkeypatch.setitem(
        app.dependency_overrides,
        get_ticket_source,
        override_ticket_source,
    )

    with TestClient(app) as client:
        response = client.get("/tickets/me")

    assert response.status_code == 200

    assert response.json() == {
        "incidents": [
            {
                "number": "INC0010001",
                "priority": 4,
                "state": "new",
            }
        ]
    }
