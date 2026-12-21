import asyncio
from unittest.mock import AsyncMock, call

import httpx
import pytest

from askgov.http_client import get_json


@pytest.fixture
def sleep_mock(monkeypatch):
    mock = AsyncMock()
    monkeypatch.setattr(
        "askgov.http_client.asyncio.sleep", mock
    )
    return mock


def run_request(handler):
    async def main():
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(handler),
            base_url="https://example.test",
        ) as client:
            return await get_json(client, "/tickets")

    return asyncio.run(main())


@pytest.mark.parametrize("status", [429, 500, 503])
def test_retry_success(status, sleep_mock):
    statuses = iter([status, status, 200])

    def handler(request):
        return httpx.Response(
            next(statuses), json={"success": True}
        )

    assert run_request(handler) == {"success": True}

    assert sleep_mock.await_args_list == [
        call(0.5),
        call(1.0),
    ]


def test_retry_limit(sleep_mock):
    def handler(request):
        return httpx.Response(503)

    with pytest.raises(httpx.HTTPStatusError):
        run_request(handler)

    assert sleep_mock.await_count == 2


@pytest.mark.parametrize("status", [401, 403, 404])
def test_no_retry(status, sleep_mock):
    def handler(request):
        return httpx.Response(status)

    with pytest.raises(httpx.HTTPStatusError):
        run_request(handler)

    sleep_mock.assert_not_awaited()


def test_timeout_retry(sleep_mock):
    attempts = iter([False, True])

    def handler(request):
        if not next(attempts):
            raise httpx.ReadTimeout(
                "Request timed out", request=request
            )

        return httpx.Response(
            200, json={"success": True}
        )

    assert run_request(handler) == {"success": True}
    sleep_mock.assert_awaited_once_with(0.5)
