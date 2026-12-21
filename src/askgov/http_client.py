import asyncio
from typing import Any

import httpx


RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


async def get_json(
    client: httpx.AsyncClient,
    path: str,
    *,
    params: dict[str, str] | None = None,
    max_attempts: int = 3,
) -> dict[str, Any]:

    if not 1 <= max_attempts <= 5:
        raise ValueError("Invalid number of attempts")

    for attempt in range(max_attempts):
        delay = 0.5 * (2 ** attempt)

        try:
            response = await client.get(
                path,
                params=params,
                timeout=5.0,
            )
            response.raise_for_status()

        except httpx.HTTPStatusError as error:
            if (
                error.response.status_code
                not in RETRYABLE_STATUS_CODES
                or attempt == max_attempts - 1
            ):
                raise

            retry_after = error.response.headers.get("Retry-After")

            if retry_after is not None:
                if not retry_after.isdecimal() or len(retry_after) > 4:
                    raise

                delay = max(delay, int(retry_after))

                if delay > 10:
                    raise

        except (httpx.TimeoutException, httpx.NetworkError):
            if attempt == max_attempts - 1:
                raise

        else:
            data = response.json()

            if not isinstance(data, dict):
                raise ValueError("Expected a JSON object")

            return data

        await asyncio.sleep(delay)

    raise RuntimeError("Request attempts exhausted")
