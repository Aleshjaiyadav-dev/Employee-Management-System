import services.employee_services
employees = []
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
    if choice == 1:
        services.employee_services.add_manager(employees)
    elif choice == 2:
        services.employee_services.add_developer(employees)
    elif choice == 3:
        services.employee_services.view_allemployee(employees)
    elif choice == 4:
        services.employee_services.search_employee(employees)
    elif choice == 5:
        services.employee_services.update_salary(employees)
    elif choice == 6:
        services.employee_services.delete_employee(employees)
    elif choice == 7:
        break
print("Program Successfully Exited")