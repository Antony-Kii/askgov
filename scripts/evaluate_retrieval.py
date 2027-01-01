"""Compare BM25 and dense retrieval on the AskGov dataset."""

import json
from pathlib import Path

from askgov.bm25 import BM25Index
from askgov.dense_retrieval import DenseIndex
from askgov.embeddings import MODEL
from askgov.evaluation_metrics import recall_at_k
from askgov.evaluation_statistics import (
    wilson_interval,
    mcnemar_test,
)

from embed_corpus import load_policy_chunks


ROOT = Path(__file__).resolve().parents[1]

EVAL_FILE = ROOT / "eval" / "dev.jsonl"


def load_policy_questions():

    with EVAL_FILE.open(encoding="utf-8") as file:

        questions = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    return [
        item for item in questions
        if item["route"] == "policy"
    ]


def report_metric(name, results):

    correct = sum(results.values())
    total = len(results)

    lower, upper = wilson_interval(
        correct,
        total,
    )

    print(
        f"{name}: "
        f"{correct / total:.1%} "
        f"({correct}/{total})"
    )

    print(
        f"  95% CI: {lower:.1%} to {upper:.1%}"
    )


def main():

    chunks = load_policy_chunks()

    questions = load_policy_questions()

    assert len(questions) == 60

    assert len({
        item["id"] for item in questions
    }) == 60

    # Both systems receive identical document text.

    chunk_documents = {
        str(i): chunk["text"]
        for i, chunk in enumerate(chunks)
    }

    chunk_to_document = {
        str(i): chunk["doc_id"]
        for i, chunk in enumerate(chunks)
    }

    bm25 = BM25Index(chunk_documents)

    dense = DenseIndex([
        (chunk["doc_id"], chunk["text"])
        for chunk in chunks
    ])

    bm25_at_1 = {}
    bm25_at_5 = {}

    dense_at_1 = {}
    dense_at_5 = {}

    misses = []

    for item in questions:

        question_id = item["id"]
        question = item["question"]
        expected = item["expected_source"]

        assert expected in chunk_to_document.values()

        # Search BM25 and remove duplicate document IDs.

        bm25_ranked = bm25.search(
            question,
            top_k=len(chunks),
        )

        bm25_ids = list(dict.fromkeys(
            chunk_to_document[chunk_id]
            for chunk_id, _ in bm25_ranked
        ))[:5]

        # Search dense retrieval.

        dense_ranked = dense.search(
            question,
            top_k=5,
        )

        dense_ids = [
            doc_id
            for doc_id, _ in dense_ranked
        ]

        bm25_at_1[question_id] = recall_at_k(
            expected, bm25_ids, k=1
        )

        bm25_at_5[question_id] = recall_at_k(
            expected, bm25_ids, k=5
        )

        dense_at_1[question_id] = recall_at_k(
            expected, dense_ids, k=1
        )

        dense_at_5[question_id] = recall_at_k(
            expected, dense_ids, k=5
        )

        if not dense_at_5[question_id]:
            misses.append(
                (question_id, question, expected)
            )

    print("=== Retrieval Evaluation Dataset ===")

    print(f"Embedding model: {MODEL}")
    print(f"Policy questions: {len(questions)}")
    print(f"Policy chunks: {len(chunks)}")

    print("\n=== BM25 Retrieval ===")

    report_metric("Recall@1", bm25_at_1)
    report_metric("Recall@5", bm25_at_5)

    print("\n=== Dense Retrieval ===")

    report_metric("Recall@1", dense_at_1)
    report_metric("Recall@5", dense_at_5)

    print("\n=== Paired Recall@5 Comparison ===")

    comparison = mcnemar_test(
        bm25_at_5,
        dense_at_5,
    )

    print(f"Both correct: {comparison.both_correct}")
    print(f"BM25 only: {comparison.baseline_only}")
    print(f"Dense only: {comparison.candidate_only}")
    print(f"Both incorrect: {comparison.both_incorrect}")

    print(
        f"McNemar p-value: {comparison.p_value:.6f}"
    )

    if comparison.p_value < 0.05:
        print("Statistically significant difference.")
    else:
        print("No statistically significant difference.")

    print("\n=== Dense Retrieval Recall@5 Misses ===")

    if not misses:
        print("None")

    for question_id, question, expected in misses:

        print(f"{question_id}: {question}")
        print(f"Expected document: {expected}")

    print("\nRetrieval evaluation completed.")


if __name__ == "__main__":
    main()
