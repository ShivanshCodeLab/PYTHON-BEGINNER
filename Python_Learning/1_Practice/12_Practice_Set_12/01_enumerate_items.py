# Question: Print the 3rd, 5th, and 7th elements from a list using enumerate().
items = [10, 20, 30, 40, 50, 60, 70, 80]
for idx, val in enumerate(items):
    if idx in (2, 4, 6):
        print(f"Index {idx}: {val}")
