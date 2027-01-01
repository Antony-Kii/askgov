"""Tests for AskGov local embeddings."""

import json

import httpx
import numpy as np
import pytest

from askgov.embeddings import (
    MODEL,
    embed_texts,
)


def test_embedding_normalization(monkeypatch):

    def handler(request):

        payload = json.loads(request.content)

        assert payload["model"] == MODEL

        assert payload["input"] == [
            "search_document: employee leave"
        ]

        assert payload["truncate"] is False

        vector = [0.0] * 768
        vector[0] = 3.0
        vector[1] = 4.0

        return httpx.Response(
            200,
            json={"embeddings": [vector]},
        )

    original_client = httpx.Client

    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kwargs: original_client(
            transport=httpx.MockTransport(handler),
            **kwargs,
        ),
    )

    result = embed_texts(["employee leave"])

    assert result.shape == (1, 768)

    assert np.isclose(
        np.linalg.norm(result[0]),
        1.0,
    )

    assert np.isclose(result[0][0], 0.6)
    assert np.isclose(result[0][1], 0.8)


def test_invalid_embedding_task():

    with pytest.raises(ValueError):
        embed_texts(
            ["employee leave"],
            task="invalid_task",
        )


def test_empty_embedding_input():

    with pytest.raises(ValueError):
        embed_texts([])


def test_blank_embedding_text():

    with pytest.raises(ValueError):
        embed_texts(["   "])


def test_invalid_embedding_shape(monkeypatch):

    def handler(request):

        return httpx.Response(
            200,
            json={"embeddings": [[1.0, 2.0]]},
        )

    original_client = httpx.Client

    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kwargs: original_client(
            transport=httpx.MockTransport(handler),
            **kwargs,
        ),
    )

    with pytest.raises(
        ValueError,
        match="Unexpected embedding shape",
    ):
        embed_texts(["employee leave"])


def test_zero_length_embedding(monkeypatch):

    def handler(request):

        return httpx.Response(
            200,
            json={
                "embeddings": [[0.0] * 768]
            },
        )

    original_client = httpx.Client

    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kwargs: original_client(
            transport=httpx.MockTransport(handler),
            **kwargs,
        ),
    )

    with pytest.raises(
        ValueError,
        match="Zero-length embedding",
    ):
        embed_texts(["employee leave"])
