# Question: Filter numbers divisible by 5 from a list using filter() and lambda.
nums = [12, 25, 33, 45, 50, 61]
div5 = list(filter(lambda x: x % 5 == 0, nums))
print(div5)
