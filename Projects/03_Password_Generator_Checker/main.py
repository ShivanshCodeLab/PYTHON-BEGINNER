import secrets
import string

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(chars) for _ in range(length))

def check_strength(pw):
    score = 0
    if len(pw) >= 8:
        score += 1
    if any(c.islower() for c in pw) and any(c.isupper() for c in pw):
        score += 1
    if any(c.isdigit() for c in pw):
        score += 1
    if any(c in "!@#$%^&*()-_=+" for c in pw):
        score += 1
    levels = {0: "Very Weak", 1: "Weak", 2: "Medium", 3: "Strong", 4: "Very Strong"}
    return levels[score]

while True:
    print("\n1. Generate Password\n2. Check Password Strength\n0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        n = int(input("Length (e.g. 12): "))
        pw = generate_password(max(4, n))
        print("Generated:", pw, "| Strength:", check_strength(pw))
    elif ch == "2":
        pw = input("Enter password: ")
        print("Strength:", check_strength(pw))
    elif ch == "0":
        break
