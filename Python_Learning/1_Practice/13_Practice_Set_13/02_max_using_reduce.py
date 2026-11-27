# Question: Find the maximum number in a list using functools.reduce().
from functools import reduce

nums = [14, 88, 23, 95, 41]
maximum = reduce(lambda a, b: a if a > b else b, nums)
print("Max:", maximum)
