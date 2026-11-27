# Question: Check if a number is an Armstrong number (sum of digits raised to number of digits equals the number).
n = 153
digits = [int(d) for d in str(n)]
p = len(digits)
print(n, "is Armstrong:" , sum(d ** p for d in digits) == n)
