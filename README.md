Employee Management System

A command-line Employee Management System built in Python to practice advanced Object-Oriented Programming concepts.

Features

- Add Managers
- Add Developers
- View all employees
- Search for an employee by Employee ID
- Update employee salary
- Delete employee records
- Prevent duplicate Employee IDs
- Handle invalid user input

OOP Concepts Demonstrated

1. Inheritance

"Manager" and "Developer" inherit common attributes and behavior from the "Employee" class.

Employee
├── Manager
└── Developer

2. Polymorphism

Both "Manager" and "Developer" implement their own version of the "employee_details()" method.

The same method call behaves differently depending on the type of employee object.

3. Encapsulation

Employee salary is stored as a private attribute:

__salary

The salary is accessed and modified through controlled methods instead of directly accessing the attribute.

4. Abstraction

The "Employee" class is an abstract class, and "employee_details()" is defined as an abstract method.

Every child class must provide its own implementation of "employee_details()".

Employee Types

Manager

Stores:

- Name
- Employee ID
- Salary
- Department

Developer

Stores:

- Name
- Employee ID
- Salary
- Programming Language

Menu Options

1. Add Manager
2. Add Developer
3. View All Employees
4. Search for an Employee
5. Update Salary
6. Delete Employee
7. Exit

Technologies Used

- Python
- Object-Oriented Programming
- "abc" module

How to Run

1. Clone this repository:

git clone https://github.com/Aleshjaiyadav-dev/Employee-Management-System.gitgi

2. Navigate to the project folder:

cd Employee-Management-System-OOP

3. Run the Python program:

python main.py

What I Learned

Through this project, I practiced:

- Creating abstract classes
- Using abstract methods
- Inheritance
- Method overriding
- Polymorphism
- Encapsulation using private attributes
- Using getter and update methods to control access to data
- Managing different types of objects inside a single list
- Building a menu-driven command-line application
- Handling invalid user input