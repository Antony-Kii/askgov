"""Embed AskGov policies and database schema descriptions."""

import sqlite3
import tomllib
from contextlib import closing
from pathlib import Path

from askgov.embeddings import MODEL, embed_texts


ROOT = Path(__file__).resolve().parents[1]

POLICY_DIR = ROOT / "corpus" / "policies"

DATABASE = ROOT / "data" / "askgov.sqlite"


def load_policy_chunks():
    """Load and divide policy documents into chunks."""

    chunks = []

    for path in sorted(POLICY_DIR.glob("*.md")):

        text = path.read_text(encoding="utf-8")

        _, header, body = text.split("+++", 2)

        metadata = tomllib.loads(header)

        words = body.split()

        chunk_size = 180
        overlap = 30

        for start in range(
            0,
            len(words),
            chunk_size - overlap,
        ):
            end = start + chunk_size

            chunk = " ".join(words[start:end])

            chunks.append({
                "doc_id": metadata["doc_id"],
                "title": metadata["title"],
                "text": metadata["title"] + "\n" + chunk,
            })

            if end >= len(words):
                break

    return chunks


def load_schema_descriptions():
    """Read database table and column information."""

    descriptions = {}

    table_purposes = {
        "incident": "IT incidents and service disruptions",
        "sc_request": "Employee service requests",
        "sys_user": "User and employee information",
        "cmn_location": "Office and geographic locations",
    }

    uri = DATABASE.resolve().as_uri() + "?mode=ro"

    with closing(
        sqlite3.connect(uri, uri=True)
    ) as connection:

        tables = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
            """
        ).fetchall()

        for (table,) in tables:

            columns = connection.execute(
                """
                SELECT name, type
                FROM pragma_table_info(?)
                """,
                (table,),
            ).fetchall()

            column_text = ", ".join(
                f"{name} ({kind})"
                for name, kind in columns
            )

            purpose = table_purposes.get(
                table,
                "Database table",
            )

            descriptions[table] = (
                f"Table: {table}. "
                f"Purpose: {purpose}. "
                f"Columns: {column_text}."
            )

    return descriptions


def main():

    chunks = load_policy_chunks()

    schema = load_schema_descriptions()

    policy_vectors = embed_texts([
        chunk["text"]
        for chunk in chunks
    ])

    schema_vectors = embed_texts(
        list(schema.values())
    )

    print("=== AskGov Local Embedding Summary ===")

    print(f"Model: {MODEL}")

    print(
        "Policy documents:",
        len({chunk["doc_id"] for chunk in chunks}),
    )

    print(f"Policy chunks: {len(chunks)}")
    print(f"Database tables: {len(schema)}")

    print(
        f"Policy embedding shape: {policy_vectors.shape}"
    )

    print(
        f"Schema embedding shape: {schema_vectors.shape}"
    )

    print("\n=== Embedded Database Tables ===")

    for table in schema:
        print(f"- {table}")

    assert len({
        chunk["doc_id"] for chunk in chunks
    }) == 15

    assert len(schema) == 4

    print("\nCorpus embedding verification passed.")


if __name__ == "__main__":
    main()
