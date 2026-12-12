# Week 5 - Project 2
# AskGov QueryRunner class

import sqlite3
from pathlib import Path


class QueryRunner:

    def __init__(self, database_path: Path) -> None:
        self.database_path = database_path

    def run_query(self, query: str) -> list[tuple]:
        connection = sqlite3.connect(
            self.database_path.resolve().as_uri() + "?mode=ro",
            uri=True
        )

        try:
            cursor = connection.cursor()
            cursor.execute(query)

            return cursor.fetchall()

        finally:
            connection.close()


def display_results(rows: list[tuple]) -> None:
    for row in rows:
        print(row)

    print(f"\nRows returned: {len(rows)}")


def main() -> None:
    database_path = (
        Path.home() / "Desktop" / "DB" / "Chinook_Sqlite.sqlite"
    )

    runner = QueryRunner(database_path)

    print("=== AskGov QueryRunner ===")

    query = "SELECT * FROM Artist LIMIT 5;"

    try:
        results = runner.run_query(query)

        display_results(results)

    except sqlite3.Error as error:
        print(f"SQL Error: {error}")


if __name__ == "__main__":
    main()
