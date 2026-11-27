# Question: Find the second largest distinct element in a list in one pass.
nums = [12, 35, 1, 10, 34, 1, 35]
first = second = float("-inf")
for x in nums:
    if x > first:
        second = first
        first = x
    elif first > x > second:
        second = x
print("Second largest:", second)
