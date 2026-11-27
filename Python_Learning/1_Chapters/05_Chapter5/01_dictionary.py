student = {"name": "Ananya", "age": 20, "marks": 91}
student["city"] = "Delhi"
print(student.get("name"))
print(student.get("grade", "Not Assigned"))

for k, v in student.items():
    print(f"{k} -> {v}")
