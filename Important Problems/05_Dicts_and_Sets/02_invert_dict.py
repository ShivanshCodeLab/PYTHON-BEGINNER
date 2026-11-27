# Question: Invert a dictionary (swap keys and values, grouping duplicate values).
from collections import defaultdict
d = {"a": 1, "b": 2, "c": 1}
inv = defaultdict(list)
for k, v in d.items():
    inv[v].append(k)
print(dict(inv))
