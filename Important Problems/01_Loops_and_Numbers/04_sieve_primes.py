# Question: Find all prime numbers up to N using the Sieve of Eratosthenes.
n = 50
prime = [True] * (n + 1)
prime[0] = prime[1] = False
for p in range(2, int(n ** 0.5) + 1):
    if prime[p]:
        for m in range(p * p, n + 1, p):
            prime[m] = False
print([i for i in range(n + 1) if prime[i]])
