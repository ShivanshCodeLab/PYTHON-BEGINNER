questions = [
    ("Which keyword defines a function in Python?", ["A. func", "B. def", "C. function"], "B"),
    ("What is the output of 5 // 2?", ["A. 2.5", "B. 2", "C. 3"], "B"),
    ("Which data type is immutable?", ["A. list", "B. dict", "C. tuple"], "C"),
    ("How do you create an empty set?", ["A. {}", "B. set()", "C. []"], "B"),
]

score = 0
for q, opts, ans in questions:
    print("\n" + q)
    for o in opts:
        print(o)
    user = input("Your answer (A/B/C): ").strip().upper()
    if user == ans:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer: {ans}")

print(f"\nFinal Score: {score}/{len(questions)}")
