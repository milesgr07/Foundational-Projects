import random


print(
    "\n=== Number Guessing Game ===\n"
    "I'm thinking of a number between 1 and 100.\n"
    "Try to guess it!\n"
)
random_number = random.randint(1,100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Invalid input. Enter numbers only.")
        continue
    if guess > 100 or guess < 1:
        print("Invalid option. Enter numbers 1-100 only.")
        continue
    if guess > random_number:
        print("Too high! Try again.\n")
        attempts += 1
    elif guess < random_number:
        print("Too low! Try again.\n")
        attempts += 1
    elif guess == random_number:
        attempts += 1
        print(
            "\nCorrect! You guessed the number!\n"
            "Number of attempts: ", (attempts)
        )
        break
