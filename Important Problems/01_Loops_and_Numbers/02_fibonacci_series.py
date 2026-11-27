# Question: Print the first N Fibonacci numbers iteratively.
n = 10
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
