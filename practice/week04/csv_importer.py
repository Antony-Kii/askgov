# Week 4 - Project 3
# CSV importing and JSON conversion

import csv
import json


def load_students(filename):
    students = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            student = {
                "name": row["name"],
                "score": int(row["score"])
            }

            students.append(student)

    return students


def save_json(students, filename):
    with open(filename, "w") as file:
        json.dump(students, file, indent=4)


try:
    students = load_students("students.csv")

    save_json(students, "imported_students.json")

except FileNotFoundError:
    print("Error: CSV file not found.")

except (ValueError, KeyError, TypeError, csv.Error):
    print("Error: Invalid CSV data.")

else:
    print("CSV imported successfully.")

    for student in students:
        print(f"{student['name']}: {student['score']}")

    print(f"\nTotal students: {len(students)}")
    print("JSON file saved successfully.")
