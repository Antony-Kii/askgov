
import pytest

from askgov.evaluation_metrics import (
    recall_at_k,
    exact_match,
    tool_api_match,
    score_predictions,
)


# Recall@5 tests

@pytest.mark.parametrize(
    "retrieved, expected_result",
    [
        (["correct"], True),
        (["a", "b", "c", "d", "correct"], True),
        (["a", "b", "c", "d", "e", "correct"], False),
        ([], False),
    ],
)
def test_recall_at_five(retrieved, expected_result):
    assert recall_at_k("correct", retrieved) == expected_result


def test_invalid_k():
    with pytest.raises(ValueError):
        recall_at_k("correct", ["correct"], k=0)


# Exact-match accuracy tests

def test_exact_match():
    assert exact_match("Correct answer", "Correct answer")
    assert not exact_match("Correct answer", "Wrong answer")

    assert exact_match(
        [{"ticket_count": 12}],
        [{"ticket_count": 12}],
    )

    assert not exact_match(
        [{"ticket_count": 12}],
        [{"ticket_count": 5}],
    )


# Reference evaluation records

@pytest.fixture
def references():
    return [
        {
            "id": "policy_001",
            "route": "policy",
            "expected_source": "hr-leave",
            "expected_link": (
                "http://127.0.0.1:8001/policies/hr-leave.html"
            ),
            "expected": "Submit a leave request.",
        },
        {
            "id": "sql_001",
            "route": "sql",
            "expected_method": "POST",
            "expected_link": "http://127.0.0.1:8000/query",
            "expected": [{"ticket_count": 12}],
        },
    ]


# Tool/API accuracy tests

@pytest.mark.parametrize(
    "method, url, result, expected_result",
    [
        (
            "POST",
            "http://127.0.0.1:8000/query",
            [{"ticket_count": 12}],
            True,
        ),
        (
            "GET",
            "http://127.0.0.1:8000/query",
            [{"ticket_count": 12}],
            False,
        ),
        (
            "POST",
            "http://127.0.0.1:8000/wrong",
            [{"ticket_count": 12}],
            False,
        ),
        (
            "POST",
            "http://127.0.0.1:8000/query",
            [{"ticket_count": 5}],
            False,
        ),
    ],
)
def test_tool_api_match(
    references, method, url, result, expected_result
):
    prediction = {
        "method": method,
        "url": url,
        "result": result,
    }

    assert tool_api_match(
        references[1], prediction
    ) == expected_result


# Combined evaluation tests

def test_score_predictions(references):
    predictions = {
        "policy_001": {
            "retrieved_sources": ["hr-benefits", "hr-leave"],
            "retrieved_links": ["https://example.com/wrong"],
            "answer": "Submit a leave request.",
        },
        "sql_001": {
            "answer": [{"ticket_count": 5}],
            "tool": {
                "method": "POST",
                "url": "http://127.0.0.1:8000/query",
                "result": [{"ticket_count": 12}],
            },
        },
    }

    results = score_predictions(references, predictions)

    assert results["policy_recall_at_5"].rate == 1.0
    assert results["link_recall_at_5"].rate == 0.0
    assert results["answer_accuracy"].rate == 0.5
    assert results["tool_api_accuracy"].rate == 1.0

    assert results["answer_accuracy"].correct == 1
    assert results["answer_accuracy"].total == 2


def test_missing_predictions(references):
    results = score_predictions(references, {})

    for metric in results.values():
        assert metric.rate == 0.0
        assert metric.correct == 0
        assert metric.total > 0


def test_empty_references():
    results = score_predictions([], {})

    for metric in results.values():
        assert metric.rate is None
        assert metric.total == 0


def test_policy_only_evaluation(references):
    results = score_predictions([references[0]], {})

    assert results["answer_accuracy"].total == 1
    assert results["tool_api_accuracy"].rate is None


def test_duplicate_reference_ids(references):
    duplicate = [references[0], references[0]]

    with pytest.raises(ValueError, match="Duplicate"):
        score_predictions(duplicate, {})


def test_unknown_prediction_ids(references):
    with pytest.raises(ValueError, match="Unknown"):
        score_predictions(references, {"unknown": {}})


def test_unsupported_route(references):
    references[0]["route"] = "invalid"

    with pytest.raises(ValueError, match="Unsupported"):
        score_predictions(references, {})
