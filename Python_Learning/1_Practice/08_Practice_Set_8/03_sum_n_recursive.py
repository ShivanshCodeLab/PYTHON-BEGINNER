# Question: Calculate the sum of first N natural numbers using recursion.
def sum_n(n):
    if n <= 0:
        return 0
    return n + sum_n(n - 1)

print("Sum(1..10):", sum_n(10))
