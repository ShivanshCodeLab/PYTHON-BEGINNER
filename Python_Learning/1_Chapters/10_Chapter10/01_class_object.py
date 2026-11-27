class Employee:
    company = "TechCorp"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def info(self):
        print(f"{self.name} works at {self.company} | Salary: {self.salary}")

    @staticmethod
    def greet():
        print("Welcome to TechCorp!")

e1 = Employee("Rohan", 75000)
e1.info()
Employee.greet()
