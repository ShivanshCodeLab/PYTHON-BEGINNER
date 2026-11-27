# Question: Detect if a comment contains common spam phrases.
comment = "Click this link to make a lot of money now!"
spam_words = ["make a lot of money", "buy now", "subscribe this", "click this"]
is_spam = any(word in comment.lower() for word in spam_words)
print("Spam detected:" , is_spam)
