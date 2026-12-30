
"""BM25 lexical document retrieval for AskGov."""

import math
import re

from collections import Counter


def tokenize(text: str) -> list[str]:
    """Convert text into lowercase word tokens."""

    return re.findall(r"\b\w+\b", text.lower())


class BM25Index:
    """Rank documents using the BM25 retrieval algorithm."""

    def __init__(
        self,
        documents: dict[str, str],
        k1: float = 1.5,
        b: float = 0.75,
    ):
        if not documents:
            raise ValueError("Documents cannot be empty")

        if not math.isfinite(k1) or k1 <= 0:
            raise ValueError("k1 must be finite and positive")

        if not 0 <= b <= 1:
            raise ValueError("b must be between 0 and 1")

        self.k1 = k1
        self.b = b

        self.term_counts = {
            doc_id: Counter(tokenize(text))
            for doc_id, text in documents.items()
        }

        self.document_lengths = {
            doc_id: sum(counts.values())
            for doc_id, counts in self.term_counts.items()
        }

        self.total_documents = len(documents)

        self.average_document_length = (
            sum(self.document_lengths.values())
            / self.total_documents
        )

        if self.average_document_length == 0:
            raise ValueError("All documents are empty")

        document_frequency = Counter()

        for counts in self.term_counts.values():
            document_frequency.update(counts.keys())

        self.idf = {
            word: math.log1p(
                (self.total_documents - frequency + 0.5)
                / (frequency + 0.5)
            )
            for word, frequency in document_frequency.items()
        }

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[tuple[str, float]]:
        """Return the highest-scoring matching documents."""

        if top_k < 1:
            raise ValueError("top_k must be at least 1")

        query_terms = sorted(set(tokenize(query)))

        results = []

        for doc_id, counts in self.term_counts.items():
            document_length = self.document_lengths[doc_id]

            score = 0.0

            for word in query_terms:
                frequency = counts.get(word, 0)

                if frequency == 0:
                    continue

                numerator = frequency * (self.k1 + 1)

                denominator = frequency + self.k1 * (
                    1 - self.b
                    + self.b
                    * document_length
                    / self.average_document_length
                )

                score += (
                    self.idf[word]
                    * numerator
                    / denominator
                )

            if score > 0:
                results.append((doc_id, score))

        results.sort(
            key=lambda item: (-item[1], item[0])
        )

        return results[:top_k]
