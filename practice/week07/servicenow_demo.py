import asyncio
import json
from getpass import getpass

import httpx

from askgov.ticket_sources import ServiceNowTicketSource


BASE_URL = "https://dev517074.service-now.com"
USERNAME = "askgov.integration"
DEMO_USER = "e09d2e2d53919350f3e57ab0a0490eb3"


async def main():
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

        incidents = await source.get_my_incidents(DEMO_USER)

        print(json.dumps(
            {
                "incidents": [
                    incident.model_dump()
                    for incident in incidents
                ]
            },
            indent=4,
        ))


if __name__ == "__main__":
    asyncio.run(main())
