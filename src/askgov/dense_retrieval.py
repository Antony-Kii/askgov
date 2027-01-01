"""Dense semantic retrieval for AskGov."""

from askgov.embeddings import embed_texts


class DenseIndex:
    """Search documents using cosine similarity."""

    def __init__(
        self,
        documents: list[tuple[str, str]],
    ):

        if not documents:
            raise ValueError(
                "At least one document is required"
            )

        self.document_ids = [
            doc_id for doc_id, _ in documents
        ]

        self.document_vectors = embed_texts([
            text for _, text in documents
        ])

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[tuple[str, float]]:

        if top_k < 1:
            raise ValueError("top_k must be positive")

        query_vector = embed_texts(
            [query],
            task="search_query",
        )[0]

        scores = self.document_vectors @ query_vector

        # Keep the highest scoring chunk per document.
        best_scores = {}

        for doc_id, score in zip(
            self.document_ids,
            scores,
        ):

            best_scores[doc_id] = max(
                best_scores.get(doc_id, float("-inf")),
                float(score),
            )

        rankings = sorted(
            best_scores.items(),
            key=lambda item: (-item[1], item[0]),
        )

        return rankings[:top_k]
