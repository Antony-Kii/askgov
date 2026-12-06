# Week 4 - Project 1
# Reading data from a file

with open("students.txt", "r") as file:
    contents = file.read()

print("=== Saved Students ===")
print(contents)
