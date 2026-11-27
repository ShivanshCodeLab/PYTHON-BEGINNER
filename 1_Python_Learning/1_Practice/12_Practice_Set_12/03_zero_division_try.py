# Question: Handle ZeroDivisionError cleanly when dividing two integers.
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Infinite"

print(divide(10, 2), divide(10, 0))
