# Question: Validate whether an email address matches a basic regex pattern.
import re

def is_valid_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.\w{2,}$"
    return bool(re.match(pattern, email))

for e in ["user@example.com", "invalid-email@", "dev.99@site.in"]:
    print(e, "->", is_valid_email(e))
