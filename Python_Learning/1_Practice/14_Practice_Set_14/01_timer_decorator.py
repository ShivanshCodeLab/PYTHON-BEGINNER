# Question: Write a decorator that measures how long a function takes to execute.
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        res = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {(end - start) * 1000:.3f} ms")
        return res
    return wrapper

@timer
def compute():
    return sum(range(100000))

print("Sum:", compute())
