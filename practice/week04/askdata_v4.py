# Week 4 - Project 4
# AskData SQL execution and query history

import sqlite3
from pathlib import Path
from query_history import save_query

DB_PATH = Path.home() / "Desktop" / "DB" / "Chinook_Sqlite.sqlite"


def run_query(query):
    connection = None

    try:
        database = Path(DB_PATH).expanduser()
        connection = sqlite3.connect(
            database.resolve().as_uri() + "?mode=ro",
            uri=True
        )

        cursor = connection.cursor()
        cursor.execute(query)

        rows = cursor.fetchall()

        for row in rows:
            print(row)

        message = f"{len(rows)} rows returned."
        status = "success"

        print(f"\n{message}")

    except sqlite3.Error as error:
        message = str(error)
        status = "error"

        print(f"SQL Error: {message}")

    finally:
        if connection is not None:
            connection.close()

    try:
        save_query(query, status, message)

    except (OSError, ValueError) as error:
        print(f"History error: {error}")


print("=== AskData Version 4 ===")

while True:
    query = input("\nEnter SQL query or 'exit': ").strip()

    if query.lower() == "exit":
        print("Goodbye!")
        break

    if not query:
        print("Please enter a SQL query.")
        continue

    run_query(query)
