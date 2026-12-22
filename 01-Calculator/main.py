# Functions
def addition(num1, num2):
    return num1 + num2

def subtraction(num1, num2):
    return num1 - num2

def multiplication(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        return 'Cannot divide by 0'
    return num1 / num2


operations = {
    1: addition,
    2: subtraction,
    3: multiplication,
    4: division
}
while True:
    print(
        "\nChoose an operation:\n"
        "1 - Addition\n"
        "2 - Subtraction\n"
        "3 - Multiplication\n"
        "4 - Division\n"
        "5 - Exit"
    )
    try:
        choice = int(input("> "))
    except ValueError:
        print("Invalid choice. Please enter a number 1-5.")
    if choice == 5:
        print("Shutting down...")
        break

    operation = operations.get(choice)
    if operation is None:
        print("Choice is invalid. Please select an operation.")
        continue
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    try:
        result = operation(num1, num2)
    except ZeroDivisionError as exc:
        print(exc)
    else:
        print(result)