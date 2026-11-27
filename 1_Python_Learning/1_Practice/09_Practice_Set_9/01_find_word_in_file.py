# Question: Write a file and check whether it contains the word "python".
with open("poem_check.txt", "w", encoding="utf-8") as f:
    f.write("Learning python is fun and practical.")

with open("poem_check.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("Contains 'python':", "python" in text.lower())
