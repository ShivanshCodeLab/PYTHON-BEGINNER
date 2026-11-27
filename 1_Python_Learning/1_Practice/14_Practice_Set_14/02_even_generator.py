# Question: Write a generator function that yields even numbers up to N.
def evens_up_to(n):
    for i in range(0, n + 1, 2):
        yield i

print(list(evens_up_to(14)))
