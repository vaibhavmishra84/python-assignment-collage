#  Employee → Manager (Inheritance + Method Overriding).

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, incentive=10000):
        super().__init__(name, salary)
        self.incentive = incentive

    def calculate_salary(self):
        return self.salary + self.incentive


def main():
    e = Employee("Amit", 60000)
    m = Manager("Neha", 90000)
    print(f"{e.name} → {e.calculate_salary()}")
    print(f"{m.name} → {m.calculate_salary()}")


if __name__ == "__main__":
    main()