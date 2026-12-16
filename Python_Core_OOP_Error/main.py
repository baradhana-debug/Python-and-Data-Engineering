def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])

    return result
    

print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"


emp1 = Employee("Arun", 30000)

print(emp1.get_details())
print("Annual Salary:", emp1.annual_salary())

mgr1 = Manager("Priya", 60000, 5)

print(mgr1.get_details())


# exception handling 
class InvalidSalaryError(Exception):
    pass

class Employee:

    def __init__(self, name, salary):

        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


try:
    emp1 = Employee("Arun", -500)

    print(emp1.get_details())

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


import csv

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

for emp in employees:
    emp["salary"] = int(emp["salary"])

above_50000 = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]
print("Above 50000:", above_50000)

raised_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)

print("Raised Salaries:", raised_salaries)

chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

chennai_names = [
    emp["name"] for emp in chennai_employees
]
print("Chennai:", chennai_names)

# For loop 
salaries = [30000, 45000, 0, 60000, 75000, 90000, 52000]
for salary in salaries:

    if salary == 0:
        continue

    if salary > 85000:
        break

    print("Salary:", salary)
