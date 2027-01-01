"""Demonstrate local semantic embeddings with Ollama."""

import httpx
import numpy as np


MODEL = "nomic-embed-text:v1.5"
API_URL = "http://127.0.0.1:11434/api/embed"


def embed(texts):
    """Convert text into normalized numerical vectors."""

    with httpx.Client(
        timeout=120.0,
        trust_env=False,
    ) as client:
        response = client.post(
            API_URL,
            json={
                "model": MODEL,
                "input": texts,
                "truncate": False,
            },
        )

        response.raise_for_status()

    vectors = np.array(
        response.json()["embeddings"],
        dtype=float,
    )

    assert vectors.ndim == 2
    assert len(vectors) == len(texts)
    assert np.all(np.isfinite(vectors))

    norms = np.linalg.norm(
        vectors,
        axis=1,
        keepdims=True,
    )

    assert np.all(norms > 0)

    return vectors / norms


# Synthetic AskGov policy documents.

documents = {
    "Employee Leave Policy": (
        "Employees may request annual leave "
        "through their supervisor."
    ),
    "Password Reset Policy": (
        "Employees can reset forgotten passwords "
        "through the IT help desk."
    ),
    "Device Support Policy": (
        "Employees should report computer hardware "
        "issues to technical support."
    ),
}


query = "How can I take time off work?"


# Generate document embeddings.

document_vectors = embed([
    f"search_document: {text}"
    for text in documents.values()
])


# Generate the query embedding.

query_vector = embed([
    f"search_query: {query}"
])[0]


# Calculate cosine similarity.

scores = document_vectors @ query_vector

rankings = sorted(
    zip(documents.keys(), scores),
    key=lambda item: (-item[1], item[0]),
)


print("=== Embedding Model ===")
print(f"Model: {MODEL}")
print(f"Documents: {len(documents)}")
print(f"Embedding dimensions: {len(query_vector)}")
print(f"Document matrix shape: {document_vectors.shape}")

print("\n=== Query ===")
print(query)

print("\n=== First Five Query Vector Values ===")
print(np.round(query_vector[:5], 6))

print("\n=== Cosine Similarity Ranking ===")

for name, score in rankings:
    print(f"{name}: {score:.4f}")

print("\n=== Best Matching Policy ===")
print(rankings[0][0])

assert np.allclose(
    np.linalg.norm(document_vectors, axis=1),
    1.0,
)

assert np.isclose(
    np.linalg.norm(query_vector),
    1.0,
)

print("\nEmbedding verification passed.")
