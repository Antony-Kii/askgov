"""Train a tiny next-character prediction model."""

from pathlib import Path
import numpy as np


# Fixed random seed for reproducibility.
rng = np.random.default_rng(42)


# Synthetic training sentences.
training_texts = [
    "employees request annual leave",
    "employees submit leave requests",
    "employees reset passwords",
    "employees request device support",
    "staff report device issues",
    "staff complete training",
    "staff request annual leave",
    "staff submit leave requests"
]


# Separate validation sentences.
validation_texts = [
    "staff request leave",
    "employees submit training requests"
]


# Learn vocabulary from training data only.
vocabulary = sorted(
    set("".join(training_texts))
)

char_to_id = {
    char: index
    for index, char in enumerate(vocabulary)
}

id_to_char = {
    index: char
    for char, index in char_to_id.items()
}

vocab_size = len(vocabulary)


def make_pairs(texts):
    inputs = []
    targets = []

    for text in texts:
        for current, following in zip(
            text,
            text[1:]
        ):
            inputs.append(char_to_id[current])
            targets.append(char_to_id[following])

    return (
        np.array(inputs),
        np.array(targets)
    )


X_train, y_train = make_pairs(training_texts)
X_val, y_val = make_pairs(validation_texts)


print("=== Dataset Summary ===")
print(f"Vocabulary size: {vocab_size}")
print(f"Training sentences: {len(training_texts)}")
print(f"Validation sentences: {len(validation_texts)}")
print(f"Training pairs: {len(X_train)}")
print(f"Validation pairs: {len(X_val)}")


# Initialize trainable model weights.
weights = rng.normal(
    0.0,
    0.01,
    size=(vocab_size, vocab_size)
)


def softmax(logits):
    shifted = logits - np.max(
        logits,
        axis=1,
        keepdims=True
    )

    exp_values = np.exp(shifted)

    return exp_values / exp_values.sum(
        axis=1,
        keepdims=True
    )


def predict_probabilities(inputs):
    logits = weights[inputs]
    return softmax(logits)


def calculate_loss(inputs, targets):
    probabilities = predict_probabilities(
        inputs
    )

    correct_probabilities = probabilities[
        np.arange(len(targets)),
        targets
    ]

    return -np.mean(
        np.log(correct_probabilities)
    )


learning_rate = 2.0
epochs = 500


print("\n=== Initial Model Loss ===")

initial_train_loss = calculate_loss(
    X_train,
    y_train
)

initial_val_loss = calculate_loss(
    X_val,
    y_val
)

print(f"Training loss: {initial_train_loss:.4f}")
print(f"Validation loss: {initial_val_loss:.4f}")


# Store loss values for a later learning-curve plot.
training_history = [initial_train_loss]
validation_history = [initial_val_loss]


print("\n=== Model Training ===")

for epoch in range(1, epochs + 1):

    probabilities = predict_probabilities(
        X_train
    )

    errors = probabilities.copy()

    errors[
        np.arange(len(y_train)),
        y_train
    ] -= 1

    gradient = np.zeros_like(weights)

    np.add.at(
        gradient,
        X_train,
        errors
    )

    gradient /= len(X_train)

    # Gradient descent update.
    weights -= learning_rate * gradient

    train_loss = calculate_loss(
        X_train,
        y_train
    )

    val_loss = calculate_loss(
        X_val,
        y_val
    )

    training_history.append(train_loss)
    validation_history.append(val_loss)

    if epoch % 100 == 0:
        print(
            f"Epoch {epoch}: "
            f"Training loss = {train_loss:.4f}, "
            f"Validation loss = {val_loss:.4f}"
        )


print("\n=== Final Model Performance ===")

train_predictions = np.argmax(
    predict_probabilities(X_train),
    axis=1
)

val_predictions = np.argmax(
    predict_probabilities(X_val),
    axis=1
)

training_accuracy = np.mean(
    train_predictions == y_train
)

validation_accuracy = np.mean(
    val_predictions == y_val
)

print(f"Training accuracy: {training_accuracy:.1%}")
print(f"Validation accuracy: {validation_accuracy:.1%}")


# Predict the next character.
prompt = "annual leav"

last_character = prompt[-1]

probabilities = predict_probabilities(
    np.array([char_to_id[last_character]])
)[0]

top_indices = np.argsort(
    probabilities
)[::-1][:3]


print("\n=== Next-Character Predictions ===")
print(f"Input: {prompt}")

for index in top_indices:
    print(
        f"Character: {id_to_char[index]!r}, "
        f"Probability: {probabilities[index]:.1%}"
    )


assert training_history[-1] < training_history[0]

assert np.allclose(
    probabilities.sum(),
    1.0
)

print("\nNext-character model verification passed.")

# Generate a learning-curve plot.


plot_path = Path(__file__).with_name(
    "next_character_loss.svg"
)

width = 800
height = 500

left = 80
right = 750
top = 60
bottom = 420

max_loss = float(np.ceil(max(
    max(training_history),
    max(validation_history)
)))


def plot_points(history):
    points = []

    for epoch, loss in enumerate(history):

        x = left + (
            epoch / epochs
        ) * (right - left)

        y = bottom - (
            loss / max_loss
        ) * (bottom - top)

        points.append(f"{x:.2f},{y:.2f}")

    return " ".join(points)


svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'width="800" height="500" viewBox="0 0 800 500">',

    '<rect width="800" height="500" fill="white"/>',

    '<text x="400" y="30" text-anchor="middle" '
    'font-size="22" font-family="Arial" '
    'font-weight="bold">'
    'AskGov Next-Character Learning Curve</text>'
]


# Horizontal grid lines and loss labels.
for loss in range(int(max_loss) + 1):

    y = bottom - (
        loss / max_loss
    ) * (bottom - top)

    svg.append(
        f'<line x1="{left}" y1="{y}" '
        f'x2="{right}" y2="{y}" '
        f'stroke="#dddddd"/>'
    )

    svg.append(
        f'<text x="65" y="{y + 5}" '
        f'text-anchor="end" font-size="12">'
        f'{loss}</text>'
    )


# Epoch labels.
for epoch in range(0, epochs + 1, 100):

    x = left + (
        epoch / epochs
    ) * (right - left)

    svg.append(
        f'<text x="{x}" y="442" '
        f'text-anchor="middle" font-size="12">'
        f'{epoch}</text>'
    )


# Training and validation curves.
svg.extend([
    f'<polyline points="{plot_points(training_history)}" '
    'fill="none" stroke="#2563eb" stroke-width="3"/>',

    f'<polyline points="{plot_points(validation_history)}" '
    'fill="none" stroke="#16a34a" stroke-width="3"/>',

    '<text x="400" y="475" text-anchor="middle" '
    'font-size="14">Training Epoch</text>',

    '<text x="20" y="240" text-anchor="middle" '
    'transform="rotate(-90 20 240)" '
    'font-size="14">Cross-Entropy Loss</text>',

    '<text x="500" y="80" fill="#2563eb" '
    'font-size="14">Training Loss</text>',

    '<text x="500" y="100" fill="#16a34a" '
    'font-size="14">Validation Loss</text>',

    '</svg>'
])

plot_path.write_text(
    "\n".join(svg),
    encoding="utf-8"
)

print(f"\nLearning curve saved: {plot_path}")
