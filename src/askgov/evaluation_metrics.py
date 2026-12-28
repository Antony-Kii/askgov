
"""Evaluation metrics for AskGov."""

from dataclasses import dataclass


@dataclass
class MetricResult:
    correct: int
    total: int

    @property
    def rate(self) -> float | None:
        if self.total == 0:
            return None

        return self.correct / self.total


def recall_at_k(
    expected: str,
    retrieved: list[str],
    k: int = 5,
) -> bool:
    """Check one expected item against the top k results."""

    if k < 1:
        raise ValueError("k must be at least 1")

    return expected in retrieved[:k]


def exact_match(expected, actual) -> bool:
    """Compare an actual answer against its reference."""

    return expected == actual


def tool_api_match(reference: dict, prediction: dict) -> bool:
    """Verify the API method, endpoint and returned result."""

    return (
        prediction.get("method") == reference["expected_method"]
        and prediction.get("url") == reference["expected_link"]
        and exact_match(
            reference["expected"],
            prediction.get("result"),
        )
    )


def score_predictions(
    references: list[dict],
    predictions: dict[str, dict],
) -> dict[str, MetricResult]:
    """Evaluate AskGov predictions against reference records."""

    metrics = {
        "policy_recall_at_5": MetricResult(0, 0),
        "link_recall_at_5": MetricResult(0, 0),
        "answer_accuracy": MetricResult(0, 0),
        "tool_api_accuracy": MetricResult(0, 0),
    }

    reference_ids = {item["id"] for item in references}

    if len(reference_ids) != len(references):
        raise ValueError("Duplicate reference IDs")

    if set(predictions) - reference_ids:
        raise ValueError("Unknown prediction IDs")

    for reference in references:
        prediction = predictions.get(reference["id"], {})
        route = reference["route"]

        if route not in {"policy", "sql"}:
            raise ValueError(f"Unsupported route: {route}")

        # Evaluate answers for every question.
        metric = metrics["answer_accuracy"]
        metric.total += 1

        metric.correct += int(
            exact_match(
                reference["expected"],
                prediction.get("answer"),
            )
        )

        # Evaluate policy retrieval and source links.
        if route == "policy":
            metric = metrics["policy_recall_at_5"]
            metric.total += 1
            metric.correct += int(
                recall_at_k(
                    reference["expected_source"],
                    prediction.get("retrieved_sources", []),
                )
            )

            metric = metrics["link_recall_at_5"]
            metric.total += 1
            metric.correct += int(
                recall_at_k(
                    reference["expected_link"],
                    prediction.get("retrieved_links", []),
                )
            )

        # Evaluate SQL API execution.
        elif route == "sql":
            metric = metrics["tool_api_accuracy"]
            metric.total += 1
            metric.correct += int(
                tool_api_match(
                    reference,
                    prediction.get("tool", {}),
                )
            )

    return metrics
