
"""Evaluate AskGov classification and retrieval baselines."""

import json
import tomllib

from collections import Counter
from pathlib import Path

from askgov.bm25 import BM25Index, tokenize
from askgov.route_classifier import TfidfRouteClassifier
from askgov.evaluation_metrics import recall_at_k
from askgov.evaluation_statistics import (
    wilson_interval,
    mcnemar_test,
)


ROOT = Path(__file__).resolve().parents[1]


def load_jsonl(path):

    return [
        json.loads(line)
        for line in path.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]


training = load_jsonl(
    ROOT / "data" / "route_training.jsonl"
)

evaluation = load_jsonl(
    ROOT / "eval" / "dev.jsonl"
)


# Check for exact normalized question overlap
training_questions = {
    " ".join(tokenize(item["question"]))
    for item in training
}

evaluation_questions = {
    " ".join(tokenize(item["question"]))
    for item in evaluation
}

overlap = training_questions & evaluation_questions

if overlap:
    raise ValueError(
        f"Training and evaluation overlap: {overlap}"
    )


# Train the classifier using training data only
classifier = TfidfRouteClassifier(
    [item["question"] for item in training],
    [item["route"] for item in training],
)


# Load the AskGov policy corpus
documents = {}
links = {}

for path in sorted(
    (ROOT / "corpus" / "policies").glob("*.md")
):

    text = path.read_text(encoding="utf-8")

    _, metadata_text, body = text.split("+++", 2)

    metadata = tomllib.loads(metadata_text)

    doc_id = metadata["doc_id"]

    documents[doc_id] = (
        metadata["title"] + "\n" + body
    )

    links[doc_id] = metadata["source_url"]


index = BM25Index(documents)


# Classification evaluation
baseline_results = {}
classifier_results = {}
route_counts = Counter()

uncertain = 0

for item in evaluation:

    question_id = item["id"]
    expected_route = item["route"]

    predicted_route, _ = classifier.predict(
        item["question"]
    )

    baseline_results[question_id] = (
        expected_route == "policy"
    )

    classifier_results[question_id] = (
        predicted_route == expected_route
    )

    route_counts[
        (expected_route, predicted_route)
    ] += 1

    if predicted_route == "uncertain":
        uncertain += 1


# Retrieval evaluation
policy_questions = [
    item
    for item in evaluation
    if item["route"] == "policy"
]

policy_top1 = 0
policy_top5 = 0
link_top5 = 0

for item in policy_questions:

    results = index.search(
        item["question"],
        top_k=5,
    )

    retrieved_sources = [
        doc_id
        for doc_id, score in results
    ]

    retrieved_links = [
        links[doc_id]
        for doc_id in retrieved_sources
    ]

    policy_top1 += int(
        recall_at_k(
            item["expected_source"],
            retrieved_sources,
            k=1,
        )
    )

    policy_top5 += int(
        recall_at_k(
            item["expected_source"],
            retrieved_sources,
            k=5,
        )
    )

    link_top5 += int(
        recall_at_k(
            item["expected_link"],
            retrieved_links,
            k=5,
        )
    )


# Statistical reporting
def report(name, correct, total):

    accuracy = correct / total

    lower, upper = wilson_interval(
        correct,
        total,
    )

    print(
        f"{name}: {accuracy:.1%} "
        f"({correct}/{total})"
    )

    print(
        f"  95% CI: "
        f"{lower:.1%} to {upper:.1%}"
    )


print("=== Evaluation Dataset ===")

print(f"Training questions: {len(training)}")
print(f"Evaluation questions: {len(evaluation)}")
print(f"Policy documents: {len(documents)}")
print(f"Training/evaluation overlap: {len(overlap)}")


print("\n=== Route Classification ===")

report(
    "Always-policy baseline",
    sum(baseline_results.values()),
    len(evaluation),
)

report(
    "TF-IDF classifier accuracy",
    sum(classifier_results.values()),
    len(evaluation),
)

print(f"Uncertain predictions: {uncertain}")


print("\n=== Classification Outcomes ===")

for (expected, predicted), count in sorted(
    route_counts.items()
):
    print(
        f"Expected {expected}, "
        f"predicted {predicted}: {count}"
    )


print("\n=== BM25 Retrieval Evaluation ===")

report(
    "Policy Recall@1",
    policy_top1,
    len(policy_questions),
)

report(
    "Policy Recall@5",
    policy_top5,
    len(policy_questions),
)

report(
    "Link Recall@5",
    link_top5,
    len(policy_questions),
)


print("\n=== Paired Model Comparison ===")

comparison = mcnemar_test(
    baseline_results,
    classifier_results,
)

print(f"Both correct: {comparison.both_correct}")
print(f"Baseline only: {comparison.baseline_only}")
print(f"Classifier only: {comparison.candidate_only}")
print(f"Both incorrect: {comparison.both_incorrect}")

print(
    f"McNemar p-value: "
    f"{comparison.p_value:.4f}"
)

if comparison.p_value < 0.05:
    print("Statistically significant difference.")
else:
    print("No statistically significant difference.")
