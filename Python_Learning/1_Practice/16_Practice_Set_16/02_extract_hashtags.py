# Question: Extract all hashtags from a social media post using re.findall().
import re

post = "Learning #Python and #DSA today! #100DaysOfCode"
tags = re.findall(r"#\w+", post)
print(tags)
