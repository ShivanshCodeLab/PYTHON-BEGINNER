# Question: Detect double spaces in a string and replace them with a single space.
text = "Python  is  awesome"
print("Double space index:", text.find("  "))
print("Cleaned:", text.replace("  ", " "))
