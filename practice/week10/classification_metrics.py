
import numpy as np

# Synthetic service ticket classification
true_positives = 80
false_positives = 90
false_negatives = 20
true_negatives = 810

# Confusion matrix
# Rows: actual non-urgent, actual urgent
# Columns: predicted non-urgent, predicted urgent

matrix = np.array([
    [true_negatives, false_positives],
    [false_negatives, true_positives]
])

tn, fp, fn, tp = matrix.ravel()

# Calculate classification metrics
accuracy = (tp + tn) / matrix.sum()

precision = tp / (tp + fp)

recall = tp / (tp + fn)

specificity = tn / (tn + fp)

f1_score = (
    2 * precision * recall
    / (precision + recall)
)

# Display results
print("=== Confusion Matrix ===")
print(matrix)

print("\n=== Classification Metrics ===")

print(f"Accuracy: {accuracy:.1%}")
print(f"Precision: {precision:.1%}")
print(f"Recall: {recall:.1%}")
print(f"Specificity: {specificity:.1%}")
print(f"F1 Score: {f1_score:.1%}")

# Compare against a majority-class baseline
baseline_accuracy = (tn + fp) / matrix.sum()
baseline_recall = 0.0

print("\n=== Majority-Class Baseline ===")
print(f"Accuracy: {baseline_accuracy:.1%}")
print(f"Recall: {baseline_recall:.1%}")
