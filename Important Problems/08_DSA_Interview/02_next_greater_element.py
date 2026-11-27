# Question: Find the Next Greater Element for each element using a monotonic stack.
nums = [4, 5, 2, 10, 8]
res = [-1] * len(nums)
stack = []
for i in range(len(nums) - 1, -1, -1):
    while stack and stack[-1] <= nums[i]:
        stack.pop()
    res[i] = stack[-1] if stack else -1
    stack.append(nums[i])
print(res)
