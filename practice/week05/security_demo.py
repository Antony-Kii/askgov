"""Week 5 - Project 4 security verification."""

import sqlite3
from pathlib import Path

from askgov.query_runner import QueryRunner
from askgov.sql_guard import SQLSecurityError


def main() -> None:

    database_path = (
        Path.home() / "Desktop" / "DB" / "Chinook_Sqlite.sqlite"
    )

    runner = QueryRunner(database_path)

    tests = [
        ("Valid SELECT", "SELECT * FROM Artist LIMIT 5;", True),
        ("Valid COUNT", "SELECT COUNT(*) FROM Artist;", True),

        ("INSERT", "INSERT INTO Artist (Name) VALUES ('Test');", False),
        ("UPDATE", "UPDATE Artist SET Name = 'Test';", False),
        ("DELETE", "DELETE FROM Artist;", False),
        ("DROP", "DROP TABLE Artist;", False),
        ("ALTER", "ALTER TABLE Artist ADD COLUMN Test TEXT;", False),

        ("Stacked SQL", "SELECT * FROM Artist; DELETE FROM Artist;", False),
        ("Restricted table", "SELECT * FROM Employee;", False),
        ("Restricted function", "SELECT random();", False),
        ("PRAGMA", "PRAGMA table_info(Artist);", False)
    ]

    passed = 0

    print("=== AskGov SQL Security Tests ===\n")

    for name, query, expected_allowed in tests:

        try:
            rows = runner.run_query(query)
            allowed = True
            detail = f"{len(rows)} rows returned"

        except SQLSecurityError as error:
            allowed = False
            detail = str(error)

        except sqlite3.Error as error:
            print(f"FAIL | {name}: Unexpected SQL error: {error}")
            continue

        if allowed == expected_allowed:
            passed += 1
            print(f"PASS | {name}: {detail}")
        else:
            print(f"FAIL | {name}: Unexpected result")

    print(f"\nTests passed: {passed}/{len(tests)}")

    if passed != len(tests):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
