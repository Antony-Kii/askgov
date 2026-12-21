import re
from typing import Literal, Protocol

import httpx
from pydantic import BaseModel, Field

from askgov.http_client import get_json


class IncidentSummary(BaseModel):
    number: str
    priority: int = Field(ge=1, le=5)
    state: Literal[
        "new",
        "in_progress",
        "resolved",
        "closed",
    ]


class TicketSource(Protocol):

    async def get_my_incidents(
        self, user: str
    ) -> list[IncidentSummary]:
        ...


class ServiceNowTicketSource:

    STATE_MAP = {
        "1": "new",
        "2": "in_progress",
        "6": "resolved",
        "7": "closed",
    }

    def __init__(
        self,
        client: httpx.AsyncClient,
        allowed_user: str,
    ):
        if not re.fullmatch(r"[0-9a-f]{32}", allowed_user):
            raise ValueError("Invalid ServiceNow user ID")

        self._client = client
        self._allowed_user = allowed_user

    async def get_my_incidents(
        self, user: str
    ) -> list[IncidentSummary]:

        if user != self._allowed_user:
            raise PermissionError("User access denied")

        params = {
            "sysparm_query": f"caller_id={user}",
            "sysparm_fields": "number,priority,state,caller_id",
            "sysparm_display_value": "false",
            "sysparm_limit": "101",
        }

        data = await get_json(
            self._client,
            "/api/now/table/incident",
            params=params,
        )

        records = data.get("result")

        if not isinstance(records, list):
            raise ValueError("Invalid ServiceNow response")

        if len(records) > 100:
            raise ValueError("Incident retrieval limit exceeded")

        incidents = []

        for record in records:
            if not isinstance(record, dict):
                raise ValueError("Invalid incident record")

            caller = record.get("caller_id")

            if (
                not isinstance(caller, dict)
                or caller.get("value") != user
            ):
                raise PermissionError("Incident ownership mismatch")

            state = self.STATE_MAP.get(record.get("state"))

            if state is None:
                raise ValueError("Unsupported incident state")

            incident = IncidentSummary.model_validate({
                "number": record.get("number"),
                "priority": record.get("priority"),
                "state": state,
            })

            incidents.append(incident)

        return incidents


class LocalTicketSource:

    def __init__(
        self,
        allowed_user: str,
        tickets_by_user: dict[str, list[IncidentSummary]],
    ):
        if not re.fullmatch(r"[0-9a-f]{32}", allowed_user):
            raise ValueError("Invalid user ID")

        self._allowed_user = allowed_user
        self._tickets_by_user = tickets_by_user

    async def get_my_incidents(
        self, user: str
    ) -> list[IncidentSummary]:

        if user != self._allowed_user:
            raise PermissionError("User access denied")

        incidents = self._tickets_by_user.get(user, [])

        if len(incidents) > 100:
            raise ValueError("Incident retrieval limit exceeded")

        return [
            incident.model_copy(deep=True)
            for incident in incidents
        ]
