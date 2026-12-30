
from pathlib import Path
import json
import shutil

import pytest

from askgov.corpus_validation import validate_week09

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def sample_project(tmp_path):
    shutil.copytree(ROOT / "corpus", tmp_path / "corpus")
    shutil.copytree(ROOT / "eval", tmp_path / "eval")
    return tmp_path


def read_eval(root):
    path = root / "eval" / "dev.jsonl"

    items = [
        json.loads(line)
        for line in path.read_text().splitlines()
        if line.strip()
    ]

    return path, items


def write_eval(path, items):
    path.write_text(
        "".join(json.dumps(item) + "\n" for item in items)
    )


def test_valid_week11_corpus(sample_project):
    result = validate_week09(sample_project)

    assert result["documents"] == 15
    assert result["links"] == 15
    assert result["sql_questions"] == 40
    assert result["policy_questions"] == 60
    assert result["total_questions"] == 100


def test_missing_policy_metadata(sample_project):
    path = (
        sample_project / "corpus" / "policies"
        / "it-password-reset.md"
    )

    lines = path.read_text().splitlines()

    path.write_text(
        "\n".join(
            line for line in lines
            if not line.startswith("owner =")
        ) + "\n"
    )

    with pytest.raises(ValueError, match="owner"):
        validate_week09(sample_project)


def test_invalid_access_tier(sample_project):
    path = (
        sample_project / "corpus" / "policies"
        / "it-password-reset.md"
    )

    path.write_text(
        path.read_text().replace(
            'acl_tier = "employee"',
            'acl_tier = "invalid"'
        )
    )

    with pytest.raises(ValueError, match="acl_tier"):
        validate_week09(sample_project)


def test_registry_url_mismatch(sample_project):
    path = (
        sample_project / "corpus" / "link_registry.json"
    )

    registry = json.loads(path.read_text())

    registry["links"]["it-password-reset"]["source_url"] = (
        "https://example.com/incorrect"
    )

    path.write_text(json.dumps(registry))

    with pytest.raises(
        ValueError, match="Registry does not match corpus"
    ):
        validate_week09(sample_project)


def test_duplicate_evaluation_id(sample_project):
    path, items = read_eval(sample_project)

    items[-1]["id"] = items[0]["id"]

    write_eval(path, items)

    with pytest.raises(
        ValueError, match="Duplicate evaluation IDs"
    ):
        validate_week09(sample_project)


def test_unsupported_policy_answer(sample_project):
    path, items = read_eval(sample_project)

    item = next(
        item for item in items if item["route"] == "policy"
    )

    item["expected"] = "An invented unsupported answer."

    write_eval(path, items)

    with pytest.raises(
        ValueError, match="Unsupported reference answer"
    ):
        validate_week09(sample_project)


def test_invalid_policy_link(sample_project):
    path, items = read_eval(sample_project)

    item = next(
        item for item in items if item["route"] == "policy"
    )

    item["expected_link"] = "https://example.com/incorrect"

    write_eval(path, items)

    with pytest.raises(
        ValueError, match="Invalid expected link"
    ):
        validate_week09(sample_project)
