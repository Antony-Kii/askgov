"""Build the AskGov synthetic enterprise database."""

import sqlite3
from pathlib import Path

from askgov.models import Employee, ServiceTicket


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "askgov.sqlite"
SCHEMA_PATH = ROOT / "data" / "schema.sql"


def main() -> None:
    if DB_PATH.exists():
        raise FileExistsError("Database already exists. Build cancelled.")

    locations = [
        ("LOC001", "Building A", "Frederick", "MD"),
        ("LOC002", "Building B", "Rockville", "MD"),
        ("LOC003", "Building C", "Arlington", "VA"),
        ("LOC004", "Building D", "Washington", "DC"),
    ]

    names = [
        "Jordan", "Taylor", "Morgan", "Alex", "Chris",
        "Casey", "Riley", "Jamie", "Drew", "Cameron",
    ]

    departments = ["IT", "HR", "Finance", "Operations"]

    descriptions = [
        "Password reset",
        "Unable to access employee portal",
        "Laptop connectivity issue",
        "Software installation request",
        "Email synchronization issue",
        "VPN connection issue",
    ]

    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

        with connection:
            connection.executemany(
                "INSERT INTO cmn_location VALUES (?, ?, ?, ?)", locations
            )

            for i, name in enumerate(names, start=1):
                role = "employee"
                if i == 2:
                    role = "hr_admin"
                elif i == 3:
                    role = "supervisor"

                employee = Employee(
                    employee_id=f"EMP{i:03d}",
                    name=name,
                    department=departments[(i - 1) % 4],
                    role=role,
                )
                location = locations[(i - 1) % 4][0]

                connection.execute(
                    "INSERT INTO sys_user VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        employee.employee_id,
                        employee.name,
                        employee.department,
                        employee.role,
                        location,
                        int(employee.active),
                    ),
                )

            states = ["new", "in_progress", "resolved", "closed"]

            for i in range(1, 13):
                ticket = ServiceTicket(
                    ticket_id=f"INC{i:07d}",
                    employee_id=f"EMP{((i - 1) % 10) + 1:03d}",
                    short_description=descriptions[(i - 1) % 6],
                    priority=((i - 1) % 5) + 1,
                    status=states[(i - 1) % 4],
                )

                connection.execute(
                    "INSERT INTO incident VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        f"INCID{i:03d}",
                        ticket.ticket_id,
                        ticket.employee_id,
                        ticket.short_description,
                        ticket.priority,
                        ticket.status,
                    ),
                )

            request_types = [
                "Equipment request",
                "Software access",
                "Training request",
                "Office supplies",
            ]
            request_states = ["pending", "approved", "completed"]

            for i in range(1, 9):
                connection.execute(
                    "INSERT INTO sc_request VALUES (?, ?, ?, ?, ?)",
                    (
                        f"REQID{i:03d}",
                        f"REQ{i:07d}",
                        f"EMP{i:03d}",
                        request_types[(i - 1) % 4],
                        request_states[(i - 1) % 3],
                    ),
                )

        print("AskGov database created successfully.")

        for table in ("cmn_location", "sys_user", "incident", "sc_request"):
            count = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {count} records")

        print(f"\nDatabase: {DB_PATH}")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
