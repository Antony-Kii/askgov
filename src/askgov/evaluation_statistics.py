
"""Statistical evaluation utilities for AskGov."""

from dataclasses import dataclass
from math import comb, sqrt


def wilson_interval(
    correct: int,
    total: int,
) -> tuple[float, float]:
    """Calculate a 95% Wilson confidence interval."""

    if total <= 0:
        raise ValueError("Total must be greater than zero")

    if not 0 <= correct <= total:
        raise ValueError("Invalid number of correct results")

    z = 1.959963984540054
    proportion = correct / total

    denominator = 1 + z**2 / total

    center = (
        proportion + z**2 / (2 * total)
    ) / denominator

    margin = (
        z * sqrt(
            proportion * (1 - proportion) / total
            + z**2 / (4 * total**2)
        )
    ) / denominator

    lower = max(0.0, center - margin)
    upper = min(1.0, center + margin)

    return lower, upper


@dataclass(frozen=True)
class McNemarResult:
    both_correct: int
    baseline_only: int
    candidate_only: int
    both_incorrect: int
    p_value: float


def mcnemar_test(
    baseline: dict[str, bool],
    candidate: dict[str, bool],
) -> McNemarResult:
    """Perform an exact two-sided paired McNemar test."""

    if not baseline:
        raise ValueError("Evaluation results cannot be empty")

    if baseline.keys() != candidate.keys():
        raise ValueError(
            "Models must evaluate the same question IDs"
        )

    both_correct = 0
    baseline_only = 0
    candidate_only = 0
    both_incorrect = 0

    for question_id in baseline:
        old_correct = baseline[question_id]
        new_correct = candidate[question_id]

        if not isinstance(old_correct, bool):
            raise ValueError("Expected boolean baseline result")

        if not isinstance(new_correct, bool):
            raise ValueError("Expected boolean candidate result")

        if old_correct and new_correct:
            both_correct += 1

        elif old_correct and not new_correct:
            baseline_only += 1

        elif not old_correct and new_correct:
            candidate_only += 1

        else:
            both_incorrect += 1

    discordant = baseline_only + candidate_only

    if discordant == 0:
        p_value = 1.0

    else:
        smaller = min(baseline_only, candidate_only)

        probability = sum(
            comb(discordant, i)
            for i in range(smaller + 1)
        ) / (2**discordant)

        p_value = min(1.0, 2 * probability)

    return McNemarResult(
        both_correct=both_correct,
        baseline_only=baseline_only,
        candidate_only=candidate_only,
        both_incorrect=both_incorrect,
        p_value=p_value,
    )
