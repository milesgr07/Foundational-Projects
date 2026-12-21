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



# Input & Output
while True:
    print("""Choose an operation:
1 - Addition
2 - Subtraction
3 - Multiplication
4 - Division
5 - Exit""")
    choice = int(input(""))
    if choice in range(1,6):
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        match choice:
            case 1:
                result = addition(num1, num2)
                print(f'{result}')
            case 2:
                diff = subtraction(num1, num2)
                print(f'{diff}')
            case 3:
                prod = multiplication(num1, num2)
                print(f'{prod}')
            case 4:
                quot = division(num1, num2)
                print(f'{quot}')
    elif choice == 5:
        print('Shutting down...')
        break
    else:
        print("Choice is invalid. Please select an operation")