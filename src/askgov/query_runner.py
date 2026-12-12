"""Read-only database query execution."""

import sqlite3
from pathlib import Path
from typing import Any

from askgov.sql_guard import (
    SQLSecurityError,
    authorize_sql,
    validate_query
)


class QueryRunner:

    def __init__(self, database_path: Path) -> None:
        self.database_path = database_path

    def run_query(self, query: str) -> list[tuple[Any, ...]]:

        validate_query(query)

        connection = sqlite3.connect(
            self.database_path.resolve().as_uri() + "?mode=ro",
            uri=True
        )

        try:

            connection.set_authorizer(authorize_sql)

            cursor = connection.execute(query)

            return cursor.fetchall()

        except sqlite3.ProgrammingError as error:
            raise SQLSecurityError(str(error)) from error

        except sqlite3.DatabaseError as error:

            if (
                getattr(error, "sqlite_errorcode", None) == sqlite3.SQLITE_AUTH
                or str(error).lower().startswith("not authorized to use function:")
            ):
                raise SQLSecurityError(
                    "Database operation not authorized."
                ) from error

            raise

        finally:
            connection.close()
