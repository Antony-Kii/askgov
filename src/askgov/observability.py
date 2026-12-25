import json
import logging
import time
from datetime import UTC, datetime
from uuid import uuid4

from fastapi import Request


request_logger = logging.getLogger("askgov.requests")
request_logger.setLevel(logging.INFO)
request_logger.propagate = False

if not request_logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    request_logger.addHandler(handler)


async def log_request(request: Request, call_next):
    request_id = uuid4().hex
    request.state.request_id = request_id

    start_time = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)

        status_code = response.status_code

        response.headers["X-Request-ID"] = request_id

        return response

    finally:
        duration_ms = (
            time.perf_counter() - start_time
        ) * 1000

        route = request.scope.get("route")

        event = {
            "timestamp": datetime.now(UTC).isoformat(),
            "event": "http_request",
            "service": "AskGov",
            "request_id": request_id,
            "method": request.method,
            "path": getattr(route, "path", None) or "unmatched",
            "status_code": status_code,
            "duration_ms": round(duration_ms, 2),
        }

        request_logger.info(json.dumps(event))
