import asyncio
import json

import httpx

from askgov.http_client import get_json


async def main():
    async with httpx.AsyncClient(
        base_url="http://127.0.0.1:8765"
    ) as client:

        data = await get_json(
            client,
            "/ticket_summary.json",
        )

        print("Request successful")
        print(json.dumps(data, indent=4))


if __name__ == "__main__":
    asyncio.run(main())
