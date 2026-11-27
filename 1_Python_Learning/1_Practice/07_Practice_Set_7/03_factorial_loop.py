# Question: Calculate the factorial of a number using a for loop.
n = 6
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"{n}! = {fact}")
