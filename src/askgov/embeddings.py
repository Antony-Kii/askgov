"""Local embedding generation for AskGov."""

import httpx
import numpy as np


MODEL = "nomic-embed-text:v1.5"
API_URL = "http://127.0.0.1:11434/api/embed"
EMBEDDING_DIMENSIONS = 768


def embed_texts(
    texts: list[str],
    task: str = "search_document",
) -> np.ndarray:
    """Generate normalized embeddings locally."""

    if task not in {"search_document", "search_query"}:
        raise ValueError("Invalid embedding task")

    if not texts or any(not text.strip() for text in texts):
        raise ValueError("Embedding texts cannot be empty")

    inputs = [
        f"{task}: {text}"
        for text in texts
    ]

    with httpx.Client(
        timeout=120.0,
        trust_env=False,
    ) as client:

        response = client.post(
            API_URL,
            json={
                "model": MODEL,
                "input": inputs,
                "truncate": False,
            },
        )

        response.raise_for_status()

    vectors = np.asarray(
        response.json()["embeddings"],
        dtype=float,
    )

    expected_shape = (
        len(texts),
        EMBEDDING_DIMENSIONS,
    )

    if vectors.shape != expected_shape:
        raise ValueError("Unexpected embedding shape")

    if not np.all(np.isfinite(vectors)):
        raise ValueError("Invalid embedding values")

    norms = np.linalg.norm(
        vectors,
        axis=1,
        keepdims=True,
    )

    if np.any(norms == 0):
        raise ValueError("Zero-length embedding")

    return vectors / norms
