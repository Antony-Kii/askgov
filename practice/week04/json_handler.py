# Week 4 - Project 3
# Working with JSON files

import json

students = [
    {"name": "Jordan", "score": 95},
    {"name": "Taylor", "score": 88},
    {"name": "Morgan", "score": 92},
    {"name": "Alex", "score": 97}
]

# Save data to JSON
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("JSON file saved successfully.")

# Read data from JSON
with open("students.json", "r") as file:
    data = json.load(file)

print("\n=== Student Results ===")

for student in data:
    print(f"{student['name']}: {student['score']}")

print(f"\nTotal students: {len(data)}")
