# Classes
def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return 'Cant divide by 0'
    else:
        return a / b

while True:
    # Input
    print("""Choose your arithmetic operation:
1 - Addition
2 - Subtraction
3 - Multiplication
4 - Division
5 - Exit""")
    choice = int(input(""))
    match choice:
        case 1:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            sum = addition(num1, num2)
            print(f'{sum}')
        case 2:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            difference = subtraction(num1, num2)
            print(f'{difference}')
        case 3:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            product = multiplication(num1, num2)
            print(f'{product}')
        case 4:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            quotient = division(num1, num2)
            print(f'{quotient}')
        case 5:
            print('Shutting down')
            break
        case _:
            print('Please enter a valid choice')
            pass