import sqlite3
from pathlib import Path
import httpx
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field, ValidationError
from askgov.observability import log_request
from askgov.query_runner import QueryRunner
from askgov.sql_guard import (
    ALLOWED_COLUMNS,
    ALLOWED_FUNCTIONS,
    SQLAllowlist,
    SQLSecurityError,
)

from askgov.ticket_sources import (
    IncidentSummary,
    LocalTicketSource,
    TicketSource,
)
app = FastAPI(
    title="AskGov API",
    description="Hybrid enterprise employee-services assistant",
    version="0.1.0",
)

app.middleware("http")(log_request)


@app.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "AskGov",
    }


@app.get("/schema")
async def schema() -> SQLAllowlist:
    return SQLAllowlist(
        allowed_columns={
            table: sorted(columns)
            for table, columns in ALLOWED_COLUMNS.items()
        },
        allowed_functions=sorted(ALLOWED_FUNCTIONS),
    )


class QueryRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        str_strip_whitespace=True,
    )

    sql: str = Field(min_length=1, max_length=2000)


class QueryResponse(BaseModel):
    model_config = ConfigDict(
        strict=True,
        allow_inf_nan=False,
    )

    rows: list[list[str | int | float | None]]
    row_count: int


class ErrorResponse(BaseModel):
    detail: str


def get_query_runner() -> QueryRunner:
    database_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "askgov.sqlite"
    )

    return QueryRunner(database_path)


@app.post(
    "/query",
    response_model=QueryResponse,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Unsupported query result",
        },
        403: {
            "model": ErrorResponse,
            "description": "SQL query rejected by security policy",
        },
        500: {
            "model": ErrorResponse,
            "description": "Database query failed",
        },
    },
)
def query(
    request: QueryRequest,
    runner: QueryRunner = Depends(get_query_runner),
) -> QueryResponse:
    try:
        rows = runner.run_query(request.sql)

        return QueryResponse(
            rows=[list(row) for row in rows],
            row_count=len(rows),
        )

    except SQLSecurityError:
        raise HTTPException(
            status_code=403,
            detail="SQL query rejected by security policy.",
        )

    except sqlite3.DatabaseError:
        raise HTTPException(
            status_code=500,
            detail="Database query failed.",
        )

    except ValidationError:
        raise HTTPException(
            status_code=400,
            detail="Unsupported query result.",
        )


DEMO_USER_ID = "a" * 32


class TicketResponse(BaseModel):
    incidents: list[IncidentSummary]


def get_current_user() -> str:
    return DEMO_USER_ID


def get_ticket_source() -> TicketSource:
    return LocalTicketSource(
        allowed_user=DEMO_USER_ID,
        tickets_by_user={
            DEMO_USER_ID: [
                IncidentSummary(
                    number="INC001",
                    priority=2,
                    state="new",
                ),
                IncidentSummary(
                    number="INC002",
                    priority=3,
                    state="in_progress",
                ),
            ],
        },
    )


@app.get(
    "/tickets/me",
    response_model=TicketResponse,
    responses={
        403: {
            "model": ErrorResponse,
            "description": "Ticket access denied",
        },
        503: {
            "model": ErrorResponse,
            "description": "Ticket source unavailable",
        },
    },
)
async def my_tickets(
    user: str = Depends(get_current_user),
    source: TicketSource = Depends(get_ticket_source),
) -> TicketResponse:
    try:
        incidents = await source.get_my_incidents(user)

        return TicketResponse(incidents=incidents)

    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Ticket access denied.",
        )

    except (ValueError, httpx.HTTPError):
        raise HTTPException(
            status_code=503,
            detail="Ticket source unavailable.",
        )
