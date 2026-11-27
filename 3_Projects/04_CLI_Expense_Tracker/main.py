import csv
from pathlib import Path

CSV_PATH = Path("expenses.csv")

def add_expense():
    date = input("Date (YYYY-MM-DD): ").strip()
    cat = input("Category (Food/Travel/Bills): ").strip()
    amt = float(input("Amount: "))
    note = input("Note: ").strip()
    is_new = not CSV_PATH.exists()
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["Date", "Category", "Amount", "Note"])
        writer.writerow([date, cat, f"{amt:.2f}", note])
    print("Expense saved!")

def view_expenses():
    if not CSV_PATH.exists():
        print("No expenses recorded yet.")
        return
    total = 0.0
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"{row['Date']} | {row['Category']} | {row['Amount']} | {row['Note']}")
            total += float(row["Amount"])
    print(f"Total Spent: {total:.2f}")

while True:
    print("\n1. Add Expense\n2. View & Total\n0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        add_expense()
    elif ch == "2":
        view_expenses()
    elif ch == "0":
        break
