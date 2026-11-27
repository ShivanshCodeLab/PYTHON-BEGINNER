import random

words = ["python", "decorator", "generator", "dictionary", "recursion", "inheritance"]
secret = random.choice(words)
guessed = set()
lives = 6

while lives > 0:
    display = " ".join(c if c in guessed else "_" for c in secret)
    print(f"\nWord: {display} | Lives: {lives}")
    if "_" not in display:
        print("You Won!")
        break
    letter = input("Guess a letter: ").strip().lower()
    if len(letter) != 1 or not letter.isalpha():
        print("Enter a single alphabet.")
        continue
    if letter in guessed:
        print("Already guessed!")
    elif letter in secret:
        guessed.add(letter)
    else:
        guessed.add(letter)
        lives -= 1
        print("Wrong guess!")
else:
    print(f"Game Over! Word was: {secret}")
