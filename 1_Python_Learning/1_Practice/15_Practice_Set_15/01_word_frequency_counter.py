# Question: Count word frequencies in a sentence using collections.Counter.
from collections import Counter

sentence = "python is easy and python is powerful"
freq = Counter(sentence.split())
print(dict(freq))
