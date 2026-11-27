import json
from pathlib import Path

DB_PATH = Path("students.json")

def load_db():
    if DB_PATH.exists():
        return json.loads(DB_PATH.read_text(encoding="utf-8"))
    return []

def save_db(data):
    DB_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")

students = load_db()

while True:
    print("\n1. Add\n2. View All\n3. Search Roll\n4. Sort by Marks\n5. Delete\n0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        roll = int(input("Roll No: "))
        name = input("Name: ").strip()
        marks = float(input("Marks: "))
        students.append({"roll": roll, "name": name, "marks": marks})
        save_db(students)
    elif ch == "2":
        for s in students:
            print(f"{s['roll']} | {s['name']} | {s['marks']}")
    elif ch == "3":
        r = int(input("Roll No: "))
        found = next((s for s in students if s["roll"] == r), None)
        print(found if found else "Not found")
    elif ch == "4":
        students.sort(key=lambda s: s["marks"], reverse=True)
        save_db(students)
        print("Sorted by marks descending.")
    elif ch == "5":
        r = int(input("Roll No to delete: "))
        students = [s for s in students if s["roll"] != r]
        save_db(students)
    elif ch == "0":
        break
