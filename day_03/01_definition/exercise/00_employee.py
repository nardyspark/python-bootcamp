from os import name


class Employee:
    def __init__(self, name, employee_id):
        print("Employee created!!")
        self.name = name
        self.employee_id = employee_id
        self.tasks= []
        print(self.name, self.employee_id)
    def work (self, task):
       print(f"{self.name} is working on {task}")
    def __str__(self) -> str:
        return f"Employee {self.name} with task: {self.tasks}"
employee1 = Employee(name="Richard", employee_id="001")

employee1.work("slides")
print(employee1)

