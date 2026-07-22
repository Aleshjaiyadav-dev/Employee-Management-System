from .employee import Employee
class Manager(Employee):
    def __init__(self, name, employee_id, salary , department):
        super().__init__(name, employee_id, salary)
        self.department = department 
    def employee_details(self):
        print(f"{'Employee name is :' : <35}{self.name}")
        print(f"{'Employee ID is :' : <35}{self.employee_id}")
        print(f"{'Employee Salary is :' : <35}{self.show_balance()}")
        print(f"{'Employee Department is :' : <35}{self.department}")