# Week 4 - Project 2
# Handling multiple exceptions

try:
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))

    result = number1 / number2

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

else:
    print(f"{number1}/{number2} = {result}")

finally:
    print("Calculation completed.")
