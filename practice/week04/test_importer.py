# Week 4 - Project 3
# Importing reusable functions

import json
from data_utils import load_json

filename = input("Enter JSON filename: ")

try:
    students = load_json(filename)

except FileNotFoundError:
    print(f"Error: {filename} not found.")

except json.JSONDecodeError:
    print("Error: Invalid JSON format.")

else:
    for student in students:
        print(f"{student['name']}: {student['score']}")

    print(f"\nTotal students: {len(students)}")
