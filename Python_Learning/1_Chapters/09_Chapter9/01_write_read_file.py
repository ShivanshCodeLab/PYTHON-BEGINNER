with open("sample_note.txt", "w", encoding="utf-8") as f:
    f.write("Line 1: Learning Python File I/O\n")
    f.write("Line 2: Using with statement\n")

with open("sample_note.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(content)
