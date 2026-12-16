
"""Automated tests for AskGov data importers."""

from pathlib import Path

from askgov.importer import (
    load_students_csv,
    load_students_json,
)


def test_load_valid_csv(tmp_path: Path):
    path = tmp_path / "students.csv"

    path.write_text(
        "name,score\nJordan,95\nTaylor,88\n",
        encoding="utf-8",
    )

    students = load_students_csv(path)

    assert len(students) == 2
    assert students[0].name == "Jordan"
    assert students[0].score == 95


def test_load_valid_json(tmp_path: Path):
    path = tmp_path / "students.json"

    path.write_text(
        '[{"name": "Alex", "score": 97}]',
        encoding="utf-8",
    )

    students = load_students_json(path)

    assert len(students) == 1
    assert students[0].name == "Alex"
    assert students[0].score == 97
