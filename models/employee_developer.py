from .employee import Employee
class Developer(Employee):
    def __init__(self, name, employee_id, salary , programming_lang):
        super().__init__(name, employee_id, salary)
        self.programming_lang = programming_lang
    def employee_details(self):
        print(f"{'Employee name is :' : <35}{self.name}")
        print(f"{'Employee ID is :' : <35}{self.employee_id}")
        print(f"{'Employee Salary is :' : <35}{self.show_balance()}")
        print(f"{'Employee Programming_language is :' : <35}{self.programming_lang}")