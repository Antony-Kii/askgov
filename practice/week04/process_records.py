# Week 4 - Project 1
# Processing individual file records

with open("students.txt", "r") as file:
    lines = file.readlines()

students = []

for line in lines:
    students.append(line.strip())

print("=== Student Records ===")

for number, student in enumerate(students, start=1):
    print(f"{number}. {student}")

print(f"\nTotal students: {len(students)}")
