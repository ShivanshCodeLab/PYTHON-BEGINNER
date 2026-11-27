from collections import Counter, defaultdict
from datetime import datetime, timedelta

counts = Counter("mississippi")
print("Top 2 chars:", counts.most_common(2))

groups = defaultdict(list)
for word in ["cat", "car", "dog", "deer"]:
    groups[word[0]].append(word)
print("Grouped:", dict(groups))

today = datetime.now()
next_week = today + timedelta(days=7)
print("7 days later:", next_week.strftime("%Y-%m-%d"))
