import random

choices = {"s": 1, "w": -1, "g": 0}
names = {1: "Snake", -1: "Water", 0: "Gun"}

while True:
    you_str = input("Choose (s for Snake, w for Water, g for Gun, q to Quit): ").strip().lower()
    if you_str == "q":
        break
    if you_str not in choices:
        print("Invalid choice!")
        continue

    you = choices[you_str]
    comp = random.choice([-1, 0, 1])
    print(f"You chose {names[you]} | Computer chose {names[comp]}")

    if comp == you:
        print("It's a Draw!")
    elif (comp == -1 and you == 1) or (comp == 1 and you == 0) or (comp == 0 and you == -1):
        print("You Win!")
    else:
        print("You Lose!")
