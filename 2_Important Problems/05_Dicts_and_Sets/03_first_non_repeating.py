# Question: Find the first non-repeating character in a string.
from collections import Counter
s = "swiss"
freq = Counter(s)
ans = next((ch for ch in s if freq[ch] == 1), None)
print("First unique:", ans)
