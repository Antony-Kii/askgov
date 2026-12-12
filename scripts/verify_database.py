"""Verify AskGov enterprise database and security."""

from pathlib import Path

from askgov.query_runner import QueryRunner
from askgov.sql_guard import SQLSecurityError


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "askgov.sqlite"


def main() -> None:
    runner = QueryRunner(DB_PATH)

    valid_tests = [
        (
            "Office locations",
            "SELECT COUNT(*) FROM cmn_location;",
            [(4,)],
        ),
        (
            "Total incidents",
            "SELECT COUNT(*) FROM incident;",
            [(12,)],
        ),
        (
            "New incidents",
            "SELECT COUNT(*) FROM incident WHERE state = 'new';",
            [(3,)],
        ),
        (
            "Total service requests",
            "SELECT COUNT(*) FROM sc_request;",
            [(8,)],
        ),
        (
            "Pending requests",
            "SELECT COUNT(*) FROM sc_request WHERE request_state = 'pending';",
            [(3,)],
        ),
    ]

    denied_tests = [
        ("Employee profiles", "SELECT * FROM sys_user;"),
        ("Employee count", "SELECT COUNT(*) FROM sys_user;"),
        ("Incident caller", "SELECT caller_id FROM incident;"),
        ("Requester identity", "SELECT requested_for FROM sc_request;"),
        ("Ticket description", "SELECT short_description FROM incident;"),
        ("Unauthorized modification", "UPDATE incident SET state = 'closed';"),
    ]

    passed = 0

    print("=== AskGov Enterprise Database Tests ===\n")

    for name, query, expected in valid_tests:
        result = runner.run_query(query)

        if result == expected:
            passed += 1
            print(f"PASS | {name}: {result[0][0]}")
        else:
            print(f"FAIL | {name}: {result}")

    for name, query in denied_tests:
        try:
            runner.run_query(query)
        except SQLSecurityError:
            passed += 1
            print(f"PASS | {name}: Access denied")
        else:
            print(f"FAIL | {name}: Unauthorized access")

    total = len(valid_tests) + len(denied_tests)

    print(f"\nTests passed: {passed}/{total}")

    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
