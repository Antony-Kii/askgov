import os
from getpass import getpass

import asyncio

import httpx
import pytest

from askgov.ticket_sources import (
    IncidentSummary,
    LocalTicketSource,
    ServiceNowTicketSource,
    TicketSource,
)

ALLOWED_USER = "a" * 32
OTHER_USER = "b" * 32


def run_source(handler, user=ALLOWED_USER):
    async def main():
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(handler),
            base_url="https://example.test",
        ) as client:
            source = ServiceNowTicketSource(
                client,
                allowed_user=ALLOWED_USER,
            )

            return await source.get_my_incidents(user)

    return asyncio.run(main())


def test_authorized_incident_retrieval():
    def handler(request):
        assert request.method == "GET"
        assert request.url.path == "/api/now/table/incident"
        assert request.url.params["sysparm_query"] == (
            f"caller_id={ALLOWED_USER}"
        )

        return httpx.Response(
            200,
            json={
                "result": [
                    {
                        "number": "INC0010001",
                        "priority": "4",
                        "state": "1",
                        "caller_id": {
                            "value": ALLOWED_USER
                        },
                    }
                ]
            },
        )

    incidents = run_source(handler)

    assert len(incidents) == 1
    assert incidents[0].number == "INC0010001"
    assert incidents[0].priority == 4
    assert incidents[0].state == "new"


def test_unauthorized_user():
    def handler(request):
        pytest.fail("Unauthorized API request")

    with pytest.raises(PermissionError):
        run_source(handler, user=OTHER_USER)


def test_incident_ownership_mismatch():
    def handler(request):
        return httpx.Response(
            200,
            json={
                "result": [
                    {
                        "number": "INC0010002",
                        "priority": "4",
                        "state": "1",
                        "caller_id": {
                            "value": OTHER_USER
                        },
                    }
                ]
            },
        )

    with pytest.raises(PermissionError):
        run_source(handler)


def test_invalid_user_id():
    with pytest.raises(ValueError):
        ServiceNowTicketSource(
            client=None,
            allowed_user="invalid-user-id",
        )


@pytest.mark.parametrize(
    "payload",
    [
        {"result": {}},
        {"result": [{}] * 101},
        {"result": [None]},
        {
            "result": [
                {
                    "number": "INC0010001",
                    "priority": "4",
                    "state": "999",
                    "caller_id": {
                        "value": ALLOWED_USER
                    },
                }
            ]
        },
    ],
)
def test_invalid_servicenow_response(payload):
    def handler(request):
        return httpx.Response(200, json=payload)

    with pytest.raises(ValueError):
        run_source(handler)


@pytest.mark.parametrize(
    "backend",
    [
        "local",
        "servicenow",
        pytest.param(
            "live",
            marks=pytest.mark.skipif(
                os.getenv("ASKGOV_LIVE_TEST") != "1",
                reason="Live ServiceNow test disabled",
            ),
        ),
    ],
)
def test_ticket_source_contract(backend):

    async def verify(
        source: TicketSource,
        user: str = ALLOWED_USER,
    ):
        incidents = await source.get_my_incidents(user)

        assert len(incidents) == 1
        assert isinstance(incidents[0], IncidentSummary)
        assert incidents[0].number == "INC0010001"
        assert incidents[0].priority == 4
        assert incidents[0].state == "new"

        with pytest.raises(PermissionError):
            await source.get_my_incidents(OTHER_USER)

    async def main():
        if backend == "local":

            source = LocalTicketSource(
                allowed_user=ALLOWED_USER,
                tickets_by_user={
                    ALLOWED_USER: [
                        IncidentSummary(
                            number="INC0010001",
                            priority=4,
                            state="new",
                        )
                    ]
                },
            )

            await verify(source)

        elif backend == "live":
            from practice.week07.servicenow_demo import (
                BASE_URL,
                USERNAME,
                DEMO_USER,
            )

            password = getpass("ServiceNow integration password: ")

            async with httpx.AsyncClient(
                base_url=BASE_URL,
                auth=(USERNAME, password),
                headers={"Accept": "application/json"},
                timeout=5.0,
            ) as client:

                source = ServiceNowTicketSource(
                    client,
                    allowed_user=DEMO_USER,
                )

                await verify(source, DEMO_USER)

        else:

            def handler(request):
                return httpx.Response(
                    200,
                    json={
                        "result": [
                            {
                                "number": "INC0010001",
                                "priority": "4",
                                "state": "1",
                                "caller_id": {
                                    "value": ALLOWED_USER
                                },
                            }
                        ]
                    },
                )

            async with httpx.AsyncClient(
                transport=httpx.MockTransport(handler),
                base_url="https://example.test",
            ) as client:

                source = ServiceNowTicketSource(
                    client,
                    allowed_user=ALLOWED_USER,
                )

                await verify(source)

    asyncio.run(main())
