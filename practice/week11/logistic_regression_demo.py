
import numpy as np


# Features:
# Column 1 = SQL-related word count
# Column 2 = policy-related word count

X = np.array([
    [0, 1],
    [0, 2],
    [1, 0],
    [2, 0],
], dtype=float)


# Correct classifications:
# 0 = Policy
# 1 = SQL

y = np.array([0, 0, 1, 1], dtype=float)


# Sigmoid activation function
def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# Binary cross-entropy loss
def calculate_loss(X, y, weights, bias):
    z = X @ weights + bias

    return np.mean(
        np.logaddexp(0, z) - y * z
    )


# Initialize model parameters
weights = np.zeros(X.shape[1])

bias = 0.0

learning_rate = 0.5

epochs = 100

total_samples = len(y)


print("=== Initial Model Parameters ===")

print("Weights:", weights)
print("Bias:", bias)

print(
    f"Initial loss: "
    f"{calculate_loss(X, y, weights, bias):.4f}"
)


# Calculate the initial gradient
predictions = sigmoid(X @ weights + bias)

errors = predictions - y

gradient_weights = (
    X.T @ errors
) / total_samples

gradient_bias = np.mean(errors)


print("\n=== First Gradient Calculation ===")

print("Initial predictions:", predictions)
print("Prediction errors:", errors)
print("Weight gradients:", gradient_weights)
print("Bias gradient:", gradient_bias)


# Train the model
print("\n=== Model Training ===")

for epoch in range(1, epochs + 1):

    predictions = sigmoid(
        X @ weights + bias
    )

    errors = predictions - y

    gradient_weights = (
        X.T @ errors
    ) / total_samples

    gradient_bias = np.mean(errors)

    # Gradient descent update
    weights -= learning_rate * gradient_weights

    bias -= learning_rate * gradient_bias

    if epoch in [1, 25, 50, 75, 100]:

        loss = calculate_loss(
            X, y, weights, bias
        )

        print(f"Epoch {epoch}: Loss = {loss:.4f}")


print("\n=== Final Model Parameters ===")

print("Weights:", np.round(weights, 4))
print(f"Bias: {bias:.4f}")


# Training accuracy
final_predictions = sigmoid(
    X @ weights + bias
)

predicted_classes = (
    final_predictions >= 0.5
).astype(int)

accuracy = np.mean(predicted_classes == y)

print(f"Training accuracy: {accuracy:.1%}")


# Demonstrate new numerical inputs
print("\n=== Model Predictions ===")

new_questions = [
    ("SQL-related example", [2, 0]),
    ("Policy-related example", [0, 2]),
    ("Ambiguous example", [0, 0]),
]

for name, features in new_questions:

    probability = sigmoid(
        np.array(features) @ weights + bias
    )

    if np.isclose(probability, 0.5):
        classification = "Uncertain"
    elif probability > 0.5:
        classification = "SQL"
    else:
        classification = "Policy"

    print(
        f"{name}: "
        f"SQL probability = {probability:.1%}, "
        f"Classification = {classification}"
    )
