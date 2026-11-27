from functools import reduce

nums = [1, 2, 3, 4, 5, 6]
squares = list(map(lambda x: x * x, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))
total = reduce(lambda a, b: a + b, nums)

print("Squares:", squares)
print("Evens:", evens)
print("Total:", total)
print("Joined:", " | ".join(map(str, evens)))
