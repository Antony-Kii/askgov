"""Import and validate structured data."""
import csv
import json
from pathlib import Path

from askgov.models import StudentRecord


def load_students_json(path: Path) -> list[StudentRecord]:

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Expected a list of student records.")

    return [
        StudentRecord.model_validate(record)
        for record in data
    ]


def load_students_csv(path: Path) -> list[StudentRecord]:
    students: list[StudentRecord] = []

    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            record = {
                "name": row["name"],
                "score": int(row["score"]),
            }

            student = StudentRecord.model_validate(record)
            students.append(student)

    return students
