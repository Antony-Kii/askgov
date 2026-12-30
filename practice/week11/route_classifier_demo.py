
import json

from pathlib import Path

from askgov.route_classifier import TfidfRouteClassifier


ROOT = Path(__file__).resolve().parents[2]

TRAINING_FILE = ROOT / "data" / "route_training.jsonl"


# Load training data
records = [
    json.loads(line)
    for line in TRAINING_FILE.read_text(
        encoding="utf-8"
    ).splitlines()
    if line.strip()
]

questions = [
    record["question"]
    for record in records
]

routes = [
    record["route"]
    for record in records
]


# Train the classifier
classifier = TfidfRouteClassifier(
    questions,
    routes,
)


print("=== Training Dataset ===")
print(f"Total questions: {len(questions)}")
print(f"Policy questions: {routes.count('policy')}")
print(f"SQL questions: {routes.count('sql')}")
print(f"Vocabulary size: {len(classifier.vocabulary)}")


# Calculate training accuracy
correct = sum(
    classifier.predict(question)[0] == route
    for question, route in zip(questions, routes)
)

print(
    f"Training accuracy: "
    f"{correct / len(questions):.1%}"
)


# Demonstrate predictions
test_questions = [
    "count open incidents",
    "explain employee leave policy",
    "spaceship",
]


print("\n=== AskGov Route Predictions ===")

for question in test_questions:

    route, probability = classifier.predict(question)

    print(f"\nQuestion: {question}")

    if probability is None:
        print("Estimated SQL probability: N/A")
        print("Estimated policy probability: N/A")
    else:
        print(
            f"Estimated SQL probability: "
            f"{probability:.1%}"
        )

        print(
            f"Estimated policy probability: "
            f"{1 - probability:.1%}"
        )

    print(f"Predicted route: {route.upper()}")
