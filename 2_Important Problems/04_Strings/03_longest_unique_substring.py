# Question: Find the length of the longest substring without repeating characters.
s = "abcabcbb"
last = {}
start = best = 0
for i, ch in enumerate(s):
    if ch in last and last[ch] >= start:
        start = last[ch] + 1
    last[ch] = i
    best = max(best, i - start + 1)
print("Longest unique length:", best)
