
import pytest

from askgov.evaluation_statistics import (
    wilson_interval,
    mcnemar_test,
)


# Wilson confidence interval tests

@pytest.mark.parametrize(
    "correct, total, expected_lower, expected_upper",
    [
        (24, 30, 0.627, 0.905),
        (80, 100, 0.711, 0.867),
        (120, 150, 0.729, 0.856),
    ],
)
def test_wilson_interval(
    correct, total, expected_lower, expected_upper
):
    lower, upper = wilson_interval(correct, total)

    assert lower == pytest.approx(expected_lower, abs=0.0005)
    assert upper == pytest.approx(expected_upper, abs=0.0005)


def test_wilson_zero_successes():
    lower, upper = wilson_interval(0, 10)

    assert lower == pytest.approx(0.0)
    assert upper == pytest.approx(0.2775, abs=0.0005)


def test_wilson_all_successes():
    lower, upper = wilson_interval(10, 10)

    assert lower == pytest.approx(0.7225, abs=0.0005)
    assert upper == pytest.approx(1.0)


@pytest.mark.parametrize(
    "correct, total",
    [
        (0, 0),
        (-1, 10),
        (11, 10),
    ],
)
def test_wilson_invalid_inputs(correct, total):
    with pytest.raises(ValueError):
        wilson_interval(correct, total)


# McNemar statistical comparison tests

def test_mcnemar_known_example():
    baseline = {
        f"q{i:02d}": i <= 8
        for i in range(1, 21)
    }

    candidate = {
        f"q{i:02d}": i <= 6 or 9 <= i <= 18
        for i in range(1, 21)
    }

    result = mcnemar_test(baseline, candidate)

    assert result.both_correct == 6
    assert result.baseline_only == 2
    assert result.candidate_only == 10
    assert result.both_incorrect == 2

    assert result.p_value == pytest.approx(0.03857421875)
    assert result.p_value < 0.05


def test_mcnemar_identical_models():
    baseline = {"q1": True, "q2": False}

    result = mcnemar_test(baseline, baseline)

    assert result.both_correct == 1
    assert result.both_incorrect == 1
    assert result.baseline_only == 0
    assert result.candidate_only == 0
    assert result.p_value == 1.0


def test_mcnemar_equal_disagreements():
    baseline = {"q1": True, "q2": False}
    candidate = {"q1": False, "q2": True}

    result = mcnemar_test(baseline, candidate)

    assert result.baseline_only == 1
    assert result.candidate_only == 1
    assert result.p_value == 1.0


def test_mcnemar_mismatched_questions():
    baseline = {"q1": True}
    candidate = {"q2": True}

    with pytest.raises(ValueError, match="same question IDs"):
        mcnemar_test(baseline, candidate)


def test_mcnemar_empty_results():
    with pytest.raises(ValueError, match="empty"):
        mcnemar_test({}, {})


@pytest.mark.parametrize(
    "baseline, candidate",
    [
        ({"q1": 1}, {"q1": True}),
        ({"q1": True}, {"q1": "correct"}),
    ],
)
def test_mcnemar_invalid_result_types(baseline, candidate):
    with pytest.raises(ValueError):
        mcnemar_test(baseline, candidate)
