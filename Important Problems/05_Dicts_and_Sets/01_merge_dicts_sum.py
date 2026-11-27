# Question: Merge two dictionaries by summing values for common keys.
d1 = {"a": 10, "b": 20}
d2 = {"b": 5, "c": 15}
merged = {k: d1.get(k, 0) + d2.get(k, 0) for k in set(d1) | set(d2)}
print(merged)
