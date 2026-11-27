import re

text = "Contact: rahul99@example.com or support@site.in, Phone: 9876543210"
emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
phones = re.findall(r"\b\d{10}\b", text)
masked = re.sub(r"\d", "*", "Pin: 1234")

print("Emails:", emails)
print("Phones:", phones)
print("Masked:", masked)
