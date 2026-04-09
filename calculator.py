#AUTHOR: BELLO SHAMSUDEEN
#PROJECT: CALCULATOR PROGRAM

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        print("MATH ERROR!! Cannot divide by zero.")
        return None
    return a / b


def square_root(a):
    if a < 0:
        print("MATH ERROR!! Cannot take square root of negative number.")
        return None
    return math.sqrt(a)


def modulo(a, b):
    return a % b


def exponent(a, b):
    return a ** b


def factorial(a):
    if a < 0 or int(a) != a:
        print("MATH ERROR!! Enter a positive whole number!")
        return None
    return math.factorial(int(a))


def end(user_name):
    end_choice = input("Do you want to end the calculation? (yes/no): ").lower()
    if end_choice == "yes":
        print(f"Thanks {user_name} for trying out the calculator program!")
        exit()
    else:
        print("Kindly continue with the calculator.\n")


# Program Start
print("=" * 40, "SIMPLE CLI CALCULATOR v1", "=" * 40)
print()

user_name = input("Enter your username: ") or "New Guest"
print(f"\nWelcome, {user_name}!")
input("Press ENTER to continue...\n")

print("=" * 10, "PROGRAM INTRO", "=" * 10)
print(f"""
This calculator performs:
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Square Root
6. Modulo
7. Exponent
8. Factorial
""")

input("Press ENTER to start...\n")

# Main Loop
while True:
    print("\n=================== SELECT OPERATION ===================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square Root")
    print("6. Modulo")
    print("7. Exponent")
    print("8. Factorial")
    print("9. Exit\n")

    try:
        op_choice = int(input("Enter choice (1-9): \n"))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if op_choice == 9:
        end(user_name)
        continue

    if op_choice == 5 or op_choice == 8:
        try:
            a = float(input("Enter the number: "))
        except ValueError:
            print("Invalid input!")
            continue

        if op_choice == 5:
            result = square_root(a)
        else:
            result = factorial(a)

    else:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input!")
            continue

        if op_choice == 1:
            result = add(a, b)
        elif op_choice == 2:
            result = subtract(a, b)
        elif op_choice == 3:
            result = multiply(a, b)
        elif op_choice == 4:
            result = divide(a, b)
        elif op_choice == 6:
            result = modulo(a, b)
        elif op_choice == 7:
            result = exponent(a, b)
        else:
            print("Invalid choice!")
            continue

    if result is not None:
        print("Result:", result)