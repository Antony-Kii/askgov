"""Tests for the AskGov TF-IDF route classifier."""

import json
from pathlib import Path

import pytest

from askgov.route_classifier import TfidfRouteClassifier


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def classifier():
    training_file = (
        ROOT / "data" / "route_training.jsonl"
    )

    records = [
        json.loads(line)
        for line in training_file.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]

    return TfidfRouteClassifier(
        [item["question"] for item in records],
        [item["route"] for item in records]
    )


def test_sql_route_prediction(classifier):
    route, probability = classifier.predict(
        "count open incidents"
    )

    assert route == "sql"
    assert 0.55 < probability <= 1.0


def test_policy_route_prediction(classifier):
    route, probability = classifier.predict(
        "explain employee leave policy"
    )

    assert route == "policy"
    assert 0.0 <= probability < 0.45


def test_unknown_vocabulary(classifier):
    route, probability = classifier.predict(
        "spaceship"
    )

    assert route == "uncertain"
    assert probability is None


def test_empty_question(classifier):
    route, probability = classifier.predict("")

    assert route == "uncertain"
    assert probability is None


def test_mismatched_training_data():
    with pytest.raises(ValueError):
        TfidfRouteClassifier(
            ["employee leave", "count incidents"],
            ["policy"]
        )


def test_single_class_training_data():
    with pytest.raises(ValueError):
        TfidfRouteClassifier(
            ["employee leave", "password reset"],
            ["policy", "policy"]
        )
