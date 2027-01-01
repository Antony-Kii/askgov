"""Demonstrate AskGov dense retrieval."""

from askgov.dense_retrieval import DenseIndex

from embed_corpus import (
    load_policy_chunks,
    load_schema_descriptions,
)


def main():

    chunks = load_policy_chunks()

    policy_index = DenseIndex([
        (chunk["doc_id"], chunk["text"])
        for chunk in chunks
    ])

    schema = load_schema_descriptions()

    schema_index = DenseIndex(
        list(schema.items())
    )

    policy_query = "How can I take time off work?"

    schema_query = "Where are IT service disruptions stored?"

    print("=== Dense Policy Retrieval ===")
    print(f"Question: {policy_query}")

    for rank, (doc_id, score) in enumerate(
        policy_index.search(policy_query),
        start=1,
    ):
        print(f"{rank}. {doc_id}: {score:.4f}")

    print("\n=== Dense Schema Retrieval ===")
    print(f"Question: {schema_query}")

    for rank, (table, score) in enumerate(
        schema_index.search(schema_query),
        start=1,
    ):
        print(f"{rank}. {table}: {score:.4f}")

    print("\nDense retrieval demonstration completed.")


if __name__ == "__main__":
    main()
