# Question: Create a Calculator class to find square, cube, and square root of a number.
import math

class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        return self.n ** 2

    def cube(self):
        return self.n ** 3

    def sqrt(self):
        return math.sqrt(self.n)

c = Calculator(16)
print(c.square(), c.cube(), c.sqrt())
