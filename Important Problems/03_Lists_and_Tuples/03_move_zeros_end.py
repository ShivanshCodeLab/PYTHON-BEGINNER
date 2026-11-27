# Question: Move all zeros to the end of a list while keeping non-zero order intact.
nums = [0, 1, 0, 3, 12, 0, 5]
pos = 0
for i in range(len(nums)):
    if nums[i] != 0:
        nums[pos], nums[i] = nums[i], nums[pos]
        pos += 1
print(nums)
