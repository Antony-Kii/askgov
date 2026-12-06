# Week 4 - Project 2
# Exceptions and error handling

filename = input("Enter filename: ")

try:
    with open(filename, "r") as file:
        contents = file.read()

except FileNotFoundError:
    print(f"Error: File '{filename}' does not exist.")

else:
    print("=== File Contents ===")
    print(contents)

finally:
    print("File operation completed.")
