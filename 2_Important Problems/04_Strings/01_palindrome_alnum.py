# Question: Check if a string is a palindrome ignoring spaces, punctuation, and case.
s = "A man, a plan, a canal: Panama"
clean = "".join(ch.lower() for ch in s if ch.isalnum())
print("Palindrome:", clean == clean[::-1])
