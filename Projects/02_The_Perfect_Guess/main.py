import random

target = random.randint(1, 100)
guesses = 0

while True:
    try:
        guess = int(input("Guess the number (1-100): "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    guesses += 1
    if guess < target:
        print("Higher number please!")
    elif guess > target:
        print("Lower number please!")
    else:
        print(f"Correct! You guessed {target} in {guesses} attempts.")
        break
