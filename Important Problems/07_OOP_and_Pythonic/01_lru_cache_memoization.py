# Question: Optimize recursive Fibonacci using functools.lru_cache memoization.
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print("fib(40):", fib(40))
