"""Tests for AskGov dense retrieval."""

import numpy as np
import pytest

import askgov.dense_retrieval as retrieval

from askgov.dense_retrieval import DenseIndex


@pytest.fixture
def mock_embeddings(monkeypatch):

    vectors = {
        "annual leave": [1.0, 0.0],
        "leave requests": [0.8, 0.6],
        "password reset": [0.0, 1.0],
        "time off work": [1.0, 0.0],
        "matching policy": [1.0, 0.0],
    }

    def fake_embed(
        texts,
        task="search_document",
    ):

        return np.asarray([
            vectors[text] for text in texts
        ], dtype=float)

    monkeypatch.setattr(
        retrieval,
        "embed_texts",
        fake_embed,
    )


def test_dense_document_ranking(mock_embeddings):

    index = DenseIndex([
        ("hr-leave", "annual leave"),
        ("it-password", "password reset"),
    ])

    results = index.search("time off work")

    assert results[0][0] == "hr-leave"
    assert results[0][1] == pytest.approx(1.0)


def test_dense_duplicate_documents(mock_embeddings):

    index = DenseIndex([
        ("hr-leave", "annual leave"),
        ("hr-leave", "leave requests"),
        ("it-password", "password reset"),
    ])

    results = index.search("time off work")

    document_ids = [
        doc_id for doc_id, _ in results
    ]

    assert document_ids.count("hr-leave") == 1
    assert len(results) == 2
    assert results[0][1] == pytest.approx(1.0)


def test_dense_top_k_limit(mock_embeddings):

    index = DenseIndex([
        ("hr-leave", "annual leave"),
        ("it-password", "password reset"),
    ])

    results = index.search(
        "time off work",
        top_k=1,
    )

    assert len(results) == 1
    assert results[0][0] == "hr-leave"


def test_dense_deterministic_ties(mock_embeddings):

    index = DenseIndex([
        ("policy-b", "annual leave"),
        ("policy-a", "matching policy"),
    ])

    results = index.search("time off work")

    assert results[0][0] == "policy-a"
    assert results[1][0] == "policy-b"


def test_dense_empty_corpus():

    with pytest.raises(
        ValueError,
        match="At least one document",
    ):
        DenseIndex([])


def test_dense_invalid_top_k(mock_embeddings):

    index = DenseIndex([
        ("hr-leave", "annual leave"),
    ])

    with pytest.raises(
        ValueError,
        match="top_k must be positive",
    ):
        index.search(
            "time off work",
            top_k=0,
        )
