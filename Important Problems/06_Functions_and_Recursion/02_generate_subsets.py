# Question: Generate all subsets (power set) of a list using recursion.
def subsets(nums):
    res = [[]]
    for x in nums:
        res += [curr + [x] for curr in res]
    return res

print(subsets([1, 2, 3]))
