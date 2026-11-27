nums = [1, 2, 3, 4, 5, 6]
evens_sq = [x * x for x in nums if x % 2 == 0]
sq_dict = {x: x * x for x in range(1, 5)}

print("Even squares:", evens_sq)
print("Dict comp:", sq_dict)

for idx, val in enumerate(["a", "b", "c"], start=1):
    print(f"{idx}: {val}")
