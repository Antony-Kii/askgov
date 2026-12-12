# Week 5 - Project 3
# AskGov importer demonstration

from pathlib import Path

from askgov.importer import load_students_csv


def main() -> None:

    path = (
        Path("practice/week04/students.csv")
    )

    try:
        students = load_students_csv(path)

        print("=== Imported Student Records ===")

        for student in students:
            print(f"{student.name}: {student.score}")

        print(f"\nTotal students: {len(students)}")

    except (OSError, ValueError) as error:
        print(f"Import failed: {error}")


if __name__ == "__main__":
    main()
