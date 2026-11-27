# Question: Rotate a list to the right by K steps.
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3 % len(nums)
rotated = nums[-k:] + nums[:-k]
print(rotated)
