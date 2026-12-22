def distance(num1, choice_2):
    if choice_2 == 1:
        ans = num1 / 1.609344 # km to mi
        return (f'{num1}km = {ans:.2f}mi')
    if choice_2 == 2:
        ans = num1 * 1.609344 # mi to km
        return(f'{num1}mi = {ans:.2f}km')
    
def temperature(num1, choice_2):
    if choice_2 == 1:
            ans = (num1 * (9/5)) + 32 # c to f
            return (f'{num1}°C = {ans:.2f}°F')
    if choice_2 == 2:
        ans = (num1 - 32) * (5/9) # f to c
        return(f'{num1}°F = {ans:.2f}°C')
    
def weight(num1, choice_2):
    if choice_2 == 1:
        ans = num1 * 2.20462 # kg to lb
        return (f'{num1}kg = {ans:.2f}lb')
    if choice_2 == 2:
        ans = num1 / 2.20462 # lb to kg
        return(f'{num1}lb = {ans:.2f}kg')

print("[Welcome to my Unit Converter!]")
while True:
    print(
        "\nSelect a category\n"
        "1: Distance\n"
        "2: Temperature\n"
        "3: Weight\n"
        "4: Exit"
    )
    try:
        choice_1 = int(input("> "))
    except ValueError:
        print("Enter numbers only please!")
        continue
    if choice_1 == 4:
        print("Shutting down...")
        break
    print("\nPick a conversion:\n")
    match choice_1:
        case 1:
            print(
                "1: Kilometers -> Miles\n"
                "2: Miles -> Kilometers"
                )
            try:
                choice_2 = int(input("> "))
            except ValueError:
                print("Enter numbers only please!")
                continue
            try:
                num1 = float(input("\nEnter measurement: "))
            except ValueError:
                print("Enter a numerical value only")
                continue
            final = distance(num1, choice_2)
            print(final)
        case 2:
            print(
                "1: Celsius -> Fahrenheit\n"
                "2: Fahrenheit -> Celsius"
                )
            try:
                choice_2 = int(input("> "))
            except ValueError:
                print("Enter numbers only please!")
                continue
            try:
                num1 = float(input("\nEnter measurement: "))
            except ValueError:
                print("Enter a numerical value only")
                continue
            final = temperature(num1, choice_2)
            print(final)
        case 3:
            print(
                "\n1: Kilograms -> Pounds\n"
                "2: Pounds -> Kilograms"
            )      
            try:
                choice_2 = int(input("> "))
            except ValueError:
                print("Enter numbers only please!")
                continue
            try:
                num1 = float(input("\nEnter measurment: "))
            except TypeError:
                print("Enter a numerical value only")
                continue
            final = weight(num1, choice_2)
            print(final)
    

