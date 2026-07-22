# Employee Management System

A command-line Employee Management System built in Python to practice advanced Object-Oriented Programming, modular programming, packages, virtual environments, and dependency management.

---

## Features

- Add Managers
- Add Developers
- View all employees
- Search for an employee by Employee ID
- Update employee salary
- Delete employee records
- Prevent duplicate Employee IDs
- Handle invalid user input
- Organized using multiple Python modules and packages
- Uses a virtual environment for project isolation
- Uses `requirements.txt` for dependency management

---

## Project Structure

```text
Employee-Management-System/
│
├── models/
│   ├── __init__.py
│   ├── employee.py
│   ├── employee_manager.py
│   └── employee_developer.py
│
├── services/
│   ├── __init__.py
│   └── employee_services.py
│
├── python_main.py
├── requirements.txt
├── .gitignore
└── README.md

OOP Concepts Demonstrated
1. Inheritance
Manager and Developer inherit common attributes and behavior from the Employee class.
Employee
├── Manager
└── Developer
2. Polymorphism
Both Manager and Developer implement their own version of the employee_details() method.
The same method call behaves differently depending on the type of employee object.
3. Encapsulation
The employee salary is stored as a private attribute:
__salary
The salary is accessed and modified through controlled methods instead of being accessed directly.
4. Abstraction
The Employee class is an abstract class.
The employee_details() method is defined as an abstract method, meaning every child class must provide its own implementation.
The project uses:
ABC
abstractmethod
from Python's built-in abc module.
Employee Types
Manager
Stores:
Name
Employee ID
Salary
Department
Developer
Stores:
Name
Employee ID
Salary
Programming Language
Menu Options
1. Add Manager
2. Add Developer
3. View All Employees
4. Search for an Employee
5. Update Salary
6. Delete Employee
7. Exit
Technologies Used
Python
Object-Oriented Programming
Modules
Packages
Virtual Environments
pip
NumPy
requirements.txt
abc module
Git and GitHub
Virtual Environment
This project uses a virtual environment to keep its dependencies isolated from other Python projects.
The virtual environment folder is:
.venv/
It is intentionally excluded from GitHub using .gitignore.
Instead of uploading the entire virtual environment, the project's dependencies are recorded in:
requirements.txt
Installation and Setup
1. Clone the Repository
git clone https://github.com/Aleshjaiyadav-dev/Employee-Management-System.git
2. Navigate to the Project Folder
cd Employee-Management-System
3. Create a Virtual Environment
python -m venv .venv
If the python command does not work on Windows, use:
py -m venv .venv
4. Activate the Virtual Environment
Windows Command Prompt
.venv\Scripts\activate.bat
Windows PowerShell
.\.venv\Scripts\Activate.ps1
If PowerShell blocks script execution, you can use:
.\.venv\Scripts\activate.bat
5. Install Project Dependencies
pip install -r requirements.txt
6. Run the Program
python python_main.py
On Windows, you can also use:
py python_main.py
7. Deactivate the Virtual Environment
deactivate
Dependency Management
The project's dependencies are stored in:
requirements.txt
To install all dependencies:
pip install -r requirements.txt
To generate or update the file after installing packages:
pip freeze > requirements.txt
This allows another developer to recreate the required Python environment for the project.
What I Learned
Through this project, I practiced:
Python and OOP
Creating classes and objects
Creating abstract classes
Using abstract methods
Inheritance
Method overriding
Polymorphism
Encapsulation using private attributes
Controlled access to private data
Managing different types of objects inside a single list
Project Organization
Dividing a large program into multiple modules
Creating and using Python packages
Using __init__.py
Understanding relative imports
Understanding package imports
Avoiding circular imports
Separating the main program from service logic
Environment and Dependency Management
Creating virtual environments
Activating and deactivating virtual environments
Installing packages using pip
Using requirements.txt
Using .gitignore to exclude .venv and unnecessary Python files
General Programming
Building a menu-driven command-line application
Handling invalid user input
Preventing duplicate records
Searching, updating, and deleting records
Organizing code for better maintainability
Future Improvements
Possible future improvements include:
Persistent data storage using JSON or a database
A graphical user interface
Better input validation
Employee sorting and filtering
More employee types
Unit testing
A proper database system
A web-based version of the application
Author
Alesh Jaiyadav
This project was created as part of my journey toward learning Python, Data Science, Artificial Intelligence, and Machine Learning.

### One important correction before you push:
Your old README had:

```bash
cd Employee-Management-System-OOP
python main.py
But your current project uses:
cd Employee-Management-System
python python_main.py