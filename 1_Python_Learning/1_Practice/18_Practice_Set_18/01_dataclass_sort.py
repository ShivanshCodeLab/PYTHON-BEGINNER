# Question: Sort a list of dataclass Student objects by marks descending.
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    marks: int

students = [Student("Aman", 78), Student("Riya", 94), Student("Neha", 85)]
students.sort(key=lambda s: s.marks, reverse=True)
print(students)
