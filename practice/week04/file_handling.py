# Week 4 - Project 1
# Appending data to a file

name = input("Enter your name: ")

with open("students.txt", "a") as file:
    file.write(name + "\n")

print("Name saved successfully.")
