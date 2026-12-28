
from askgov.evaluation_statistics import (
    wilson_interval,
    mcnemar_test,
)


# Part 1: Wilson confidence intervals

print("=== Wilson 95% Confidence Intervals ===")

samples = [
    (24, 30),
    (80, 100),
    (120, 150),
]

for correct, total in samples:
    accuracy = correct / total

    lower, upper = wilson_interval(correct, total)

    width = upper - lower

    print(f"\nSample size: {total}")
    print(f"Correct answers: {correct}")
    print(f"Accuracy: {accuracy:.1%}")
    print(f"95% CI: {lower:.1%} to {upper:.1%}")
    print(f"CI width: {width * 100:.1f} percentage points")


# Part 2: Paired model comparison

baseline = {
    f"q{i:02d}": i <= 8
    for i in range(1, 21)
}

candidate = {
    f"q{i:02d}": i <= 6 or 9 <= i <= 18
    for i in range(1, 21)
}

result = mcnemar_test(baseline, candidate)

baseline_accuracy = sum(baseline.values()) / len(baseline)
candidate_accuracy = sum(candidate.values()) / len(candidate)

print("\n=== Paired Model Comparison ===")

print(f"Baseline accuracy: {baseline_accuracy:.1%}")
print(f"Candidate accuracy: {candidate_accuracy:.1%}")

print(f"\nBoth correct: {result.both_correct}")
print(f"Baseline only: {result.baseline_only}")
print(f"Candidate only: {result.candidate_only}")
print(f"Both incorrect: {result.both_incorrect}")

print(f"\nMcNemar p-value: {result.p_value:.4f}")

if result.p_value < 0.05:
    print("Difference is statistically significant.")
else:
    print("Difference is not statistically significant.")
