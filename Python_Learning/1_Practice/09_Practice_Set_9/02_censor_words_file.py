# Question: Replace a list of censored words in a file with "#####".
text = "This is a bad and ugly example."
for bad in ["bad", "ugly"]:
    text = text.replace(bad, "#####")
print(text)
