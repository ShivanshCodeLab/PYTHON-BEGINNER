# Question: Create a Programmer class storing name, language, and salary for employees.
class Programmer:
    company = "Microsoft"

    def __init__(self, name, lang, salary):
        self.name = name
        self.lang = lang
        self.salary = salary

    def show(self):
        print(f"{self.name} | {self.lang} | {self.salary}")

p = Programmer("Riya", "Python", 120000)
p.show()
