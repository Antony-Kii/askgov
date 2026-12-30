
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Literal
import json
import tomllib

from pydantic import BaseModel, ConfigDict, Field


class PolicyMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid")

    doc_id: str = Field(pattern=r"^[a-z0-9-]+$")
    title: str = Field(min_length=1)
    category: Literal["IT", "HR", "Telework", "Training"]
    source_url: str
    owner: str = Field(min_length=1)
    acl_tier: Literal["employee"]
    effective_date: date
    version: str = Field(pattern=r"^\d+\.\d+$")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_week09(root):
    corpus_dir = root / "corpus" / "policies"
    documents = {}
    expected_registry = {}

    # Validate policy documents.
    for path in sorted(corpus_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")

        require(
            text.startswith("+++\n"),
            f"Missing metadata: {path.name}"
        )

        header, body = text[4:].split("\n+++\n", 1)

        metadata = PolicyMetadata.model_validate(
            tomllib.loads(header)
        )

        doc_id = metadata.doc_id

        require(
            doc_id == path.stem,
            f"Document ID mismatch: {path.name}"
        )

        require(
            doc_id not in documents,
            f"Duplicate document ID: {doc_id}"
        )

        require(
            bool(body.strip()),
            f"Empty document: {doc_id}"
        )

        require(
            metadata.source_url ==
            f"http://127.0.0.1:8001/policies/{doc_id}.html",
            f"Invalid source URL: {doc_id}"
        )

        documents[doc_id] = body

        expected_registry[doc_id] = {
            **metadata.model_dump(mode="json"),
            "source_path": path.relative_to(root).as_posix()
        }

    require(
        len(documents) == 15,
        "Expected 15 policy documents"
    )

    # Validate the link registry.
    registry = json.loads(
        (root / "corpus" / "link_registry.json").read_text(
            encoding="utf-8"
        )
    )

    require(
        registry.get("version") == "1.0",
        "Invalid registry version"
    )

    require(
        registry.get("links") == expected_registry,
        "Registry does not match corpus"
    )

    # Validate the evaluation dataset.
    items = [
        json.loads(line)
        for line in (
            root / "eval" / "dev.jsonl"
        ).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    require(len(items) == 100, "Expected 100 questions")

    require(
        len({item["id"] for item in items}) == len(items),
        "Duplicate evaluation IDs"
    )

    counts = Counter()
    policy_counts = Counter()

    for item in items:
        item_id = item["id"]
        route = item.get("route")

        require(
            isinstance(item.get("question"), str)
            and bool(item["question"].strip()),
            f"Missing question: {item_id}"
        )

        require(
            route in {"sql", "policy"},
            f"Invalid route: {item_id}"
        )

        counts[route] += 1

        if route == "sql":
            require(
                isinstance(item.get("expected"), list)
                and isinstance(item.get("sql"), str)
                and bool(item["sql"].strip()),
                f"Invalid SQL record: {item_id}"
            )

            require(
                item.get("expected_source") ==
                "data/askgov.sqlite",
                f"Invalid SQL source: {item_id}"
            )

            require(
                item.get("expected_link") ==
                "http://127.0.0.1:8000/query"
                and item.get("expected_method") == "POST",
                f"Invalid SQL endpoint: {item_id}"
            )

        else:
            source = item.get("expected_source")
            answer = item.get("expected")

            require(
                source in documents,
                f"Unknown policy source: {item_id}"
            )

            require(
                item.get("expected_link") ==
                expected_registry[source]["source_url"]
                and item.get("expected_method") == "GET",
                f"Invalid expected link: {item_id}"
            )

            require(
                isinstance(answer, str)
                and bool(answer.strip())
                and answer in documents[source],
                f"Unsupported reference answer: {item_id}"
            )

            policy_counts[source] += 1

    require(
        counts["sql"] == 40,
        "Expected 40 SQL questions"
    )

    require(
        counts["policy"] == 60,
        "Expected 60 policy questions"
    )

    require(
        policy_counts == Counter({
            doc_id: 4 for doc_id in documents
        }),
        "Expected four questions per policy"
    )

    return {
        "documents": len(documents),
        "links": len(registry["links"]),
        "sql_questions": counts["sql"],
        "policy_questions": counts["policy"],
        "total_questions": len(items)
    }


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]

    results = validate_week09(root)

    print("=== Week 11 Validation Summary ===")

    for key, value in results.items():
        print(f"{key}: {value}")

    print("\nAll validation checks passed.")
