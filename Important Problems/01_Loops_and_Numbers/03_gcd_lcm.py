# Question: Find GCD and LCM of two numbers using Euclidean algorithm.
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

x, y = 24, 36
g = gcd(x, y)
print(f"GCD: {g}, LCM: {(x * y) // g}")
