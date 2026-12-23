import secrets

uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
special_characters = "!@#$%^&*()-_=+[]{};:,.<>?/|~"

def get_yes_no(prompt):
    while True:
        answer = input(prompt).upper()

        if answer == "Y":
            return True
        elif answer == "N":
            return False
        else:
            print("Invalid input. Please enter Y or N.")

def generate_password(length, character_pool):
    password = ""
    for i in range(length):
        password += secrets.choice(character_pool)
    return password

    print("\n=== Password Generator ===")

while True:
    try:
        length = int(input("\nEnter desired password length: "))

        if length <= 0:
            print("Password length must be greater than zero.")
            continue
        break
    except ValueError:
        print("Please enter a valid number.")

upper = get_yes_no("Include uppercase letters? (Y/N): ")
lower = get_yes_no("Include lowercase letters? (Y/N): ")
include_numbers = get_yes_no("Include numbers? (Y/N): ")
special = get_yes_no("Include special characters? (Y/N): ")

character_pool = ""

if upper:
    character_pool += uppercase

if lower:
    character_pool += lowercase

if include_numbers:
    character_pool += numbers

if special:
    character_pool += special_characters

if not character_pool:
    print("You must select at least one character category.")

else:
    password = generate_password(length, character_pool)

print("\n=== Generated Password ===")
print(password)
print(f"Password length: {length}")