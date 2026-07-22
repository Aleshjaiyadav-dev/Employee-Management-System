from models.employee_manager import Manager
from models.employee_developer import Developer
def add_manager(employees):
    name = input("Enter the name of the Manager :")
    try:
        employee_id = int(input("Enter the Employee_ID of the Manager :"))
        salary = int(input("Enter the Salary of the Manager :"))
    except ValueError:
        print("Please enter integer")
        return
    department = input("Enter Managers Department :")
    for employee in employees:
        if employee_id == employee.employee_id:
            print("Employee_ID already present Try Again")
            break
    else:
        employee = Manager(name , employee_id , salary ,department)
        employees.append(employee)
def add_developer(employees):
    name = input("Enter the name of the Developer :")
    try:
        employee_id = int(input("Enter the Employee_ID of the Developer :"))
        salary = int(input("Enter the Salary of the Developer :"))
    except ValueError:
        print("Please enter integer")
        return
    programming_lang = input("Enter Devleopers programming_languge :")
    for employee in employees:
        if employee_id == employee.employee_id:
            print("Employee_ID already present Try Again")
            break
    else:
        employee = Developer(name , employee_id , salary , programming_lang)
        employees.append(employee)
def view_allemployee(employees):
    if not employees:
            print("No Employee Details Found")
    else:
        print("="*20)
        print("  Employee Details")
        print("="*20,"\n")
        print("-"*35)
        for employee in employees:
            employee.employee_details()
            print("-"*35)
def search_employee(employees):
    try:
        Employee_ID = int(input("Enter Employee_ID to be Searched :"))
    except ValueError:
        print("Please enter a integer")
        return
    for employee in employees:
        if Employee_ID == employee.employee_id:
            print("Searched Employee Details Found","\n")
            print("-"*35)
            employee.employee_details()
            print("-"*35)
            break
    else:
        print("Searched Employee Id Details not Found")
def update_salary(employees):
    try:
        Employee_ID = int(input("Enter Employee_ID whose Salary needs to be Updated :"))
    except ValueError:
        print("Please enter a integer")
        return
    for employee in employees:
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
            break
    else:
        print("Searched Employee_Id Details not Found")
def delete_employee(employees):
    try:
        Employee_ID = int(input("Enter Employee_ID to be Deleted :"))
    except ValueError:
        print("Please enter a integer")
        return
    for employee in employees:
        if Employee_ID == employee.employee_id:
            employees.remove(employee)
            print("Searched Employee Details have been Deleted")
            break
    else:
        print("Searched Employee_Id Details not Found")