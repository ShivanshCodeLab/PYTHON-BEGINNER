# Question: Fill in a letter template with name and date using string replace().
letter = "Dear <|Name|>,\nYou are selected!\n<|Date|>"
filled = letter.replace("<|Name|>", "Aarav").replace("<|Date|>", "27 Nov 2026")
print(filled)
