import random
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
special_characters = "!@#$%^&*()-_=+[]{};:,.<>?/|~"




print("[Welcome to my Password Generator!]\n")

# Input
while True:
    try:
        length = int(input("Choose password length (# of Characters): "))
    except ValueError:
        print("Please enter a valid length for your password.")
        continue
    upper = input("Do you want uppercase letters (Y/N): ")
    lower = input("Do you want lowercase letters (Y/N)").upper()
    num = input("Do you want numbers (Y/N): ").upper()
    sp_char = input("Do you want special characters (Y/N): ").upper()

    # Logic
    for i in range(1, length)





