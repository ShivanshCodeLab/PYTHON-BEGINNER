# Question: Print the contents of the current directory using the built-in os module.
import os

for item in os.listdir("."):
    print(item)
