from abc import ABC, abstractmethod
employes = []
class Employee(ABC):
    def __init__(self , name , employee_id , salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary
    def show_balance(self):
        return self.__salary
    def update_salary(self , salary):
        self.__salary = salary
    @abstractmethod
    def employee_details(self):
        pass
class Manager(Employee):
    def __init__(self, name, employee_id, salary , department):
        super().__init__(name, employee_id, salary)
        self.department = department 
    def employee_details(self):
        print(f"{'Employee name is :' : <35}{self.name}")
        print(f"{'Employee ID is :' : <35}{self.employee_id}")
        print(f"{'Employee Salary is :' : <35}{self.show_balance()}")
        print(f"{'Employee Department is :' : <35}{self.department}")
class Developer(Employee):
    def __init__(self, name, employee_id, salary , programming_lang):
        super().__init__(name, employee_id, salary)
        self.programming_lang = programming_lang
    def employee_details(self):
        print(f"{'Employee name is :' : <35}{self.name}")
        print(f"{'Employee ID is :' : <35}{self.employee_id}")
        print(f"{'Employee Salary is :' : <35}{self.show_balance()}")
        print(f"{'Employee Programming_language is :' : <35}{self.programming_lang}")
while True:
    print("1 -->  Add Manager")
    print("2 -->  Add Developer")
    print("3 -->  View All Employee")
    print("4 -->  Search for an Employee")
    print("5 -->  Update Salary")
    print("6 -->  Delete Employee")
    print("7 -->  Exit")
    try:
        choice = int(input("Enter Your Choice :"))
    except ValueError:
        print("Please enter a integer")
        continue
    Found = False
    if choice == 1:
        name = input("Enter the name of the Manager :")
        try:
            employee_id = int(input("Enter the Employee_ID of the Manager :"))
            salary = int(input("Enter the Salary of the Manager :"))
        except ValueError:
            print("Please enter integer")
            continue
        department = input("Enter Managers Department :")
        Found = False
        for employee in employes:
            if employee_id == employee.employee_id:
                Found = True
                break
        if not Found:
            employee = Manager(name , employee_id , salary ,department)
            employes.append(employee)
        else:
            print("Employee_ID already present Try Again")
    elif choice == 2:
        name = input("Enter the name of the Developer :")
        try:
            employee_id = int(input("Enter the Employee_ID of the Developer :"))
            salary = int(input("Enter the Salary of the Developer :"))
        except ValueError:
            print("Please enter integer")
            continue
        programming_lang = input("Enter Devleopers programming_languge :")
        Found = False
        for employee in employes:
            if employee_id == employee.employee_id:
                Found = True
                break
        if not Found:
            employee = Developer(name , employee_id , salary , programming_lang)
            employes.append(employee)
        else:
            print("Employee_ID already present Try Again")
    elif choice == 3:
        if not employes:
            print("No Employee Details Found")
        else:
            print("="*20)
            print("  Employee Details")
            print("="*20,"\n")
            print("-"*35)
            for employee in employes:
                employee.employee_details()
                print("-"*35)
    elif choice == 4:
        try:
            Employee_ID = int(input("Enter Employee_ID to be Searched :"))
        except ValueError:
            print("Please enter a integer")
            continue
        for employee in employes:
            if Employee_ID == employee.employee_id:
                print("Searched Employee Details Found","\n")
                print("-"*35)
                employee.employee_details()
                print("-"*35)
                Found = True
                break
        if not Found:
            print("Searched Employee Id Details not Found")
    elif choice == 5:
        try:
            Employee_ID = int(input("Enter Employee_ID whose Salary needs to be Updated :"))
        except ValueError:
            print("Please enter a integer")
            continue
        for employee in employes:
            if Employee_ID == employee.employee_id:
                while True:
                    try:
                        new_salary = int(input("Enter The New Salary to be Entered :"))
                    except ValueError:
                        print("Please enter a integer")
                        continue
                    else:
                        break
                employee.update_salary(new_salary)
                print("Searched Employee Salary has been Updated")
                Found = True
                break
        if not Found:
            print("Searched Employee_Id Details not Found")
    elif choice == 6:
        try:
            Employee_ID = int(input("Enter Employee_ID to be Deleted :"))
        except ValueError:
            print("Please enter a integer")
            continue
        for employee in employes:
            if Employee_ID == employee.employee_id:
                employes.remove(employee)
                print("Searched Employee Details have been Deleted")
                Found = True
                break
        if not Found:
            print("Searched Employee_Id Details not Found")
    elif choice == 7:
        break
print("Program Successfully Exited")