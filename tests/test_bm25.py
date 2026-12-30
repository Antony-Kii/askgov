"""Tests for the AskGov BM25 retrieval component."""

import pytest

from askgov.bm25 import BM25Index


@pytest.fixture
def index():
    documents = {
        "leave": "employee leave request annual leave",
        "password": "employee password reset account",
        "device": "employee device support request",
    }

    return BM25Index(documents)


def test_bm25_document_ranking(index):
    results = index.search(
        "employee leave request",
        top_k=3
    )

    document_ids = [
        doc_id for doc_id, score in results
    ]

    assert document_ids == [
        "leave",
        "device",
        "password"
    ]

    assert results[0][1] == pytest.approx(
        1.900,
        abs=0.001
    )


def test_bm25_unknown_query(index):
    assert index.search("spaceship") == []


def test_bm25_empty_query(index):
    assert index.search("") == []


def test_bm25_top_k_limit(index):
    results = index.search(
        "employee leave request",
        top_k=1
    )

    assert len(results) == 1
    assert results[0][0] == "leave"


def test_bm25_deterministic_ties():
    index = BM25Index({
        "document_b": "employee leave",
        "document_a": "employee leave"
    })

    results = index.search("leave")

    assert results[0][0] == "document_a"
    assert results[1][0] == "document_b"
    assert results[0][1] == results[1][1]


def test_bm25_invalid_top_k(index):
    with pytest.raises(ValueError):
        index.search("employee", top_k=0)
