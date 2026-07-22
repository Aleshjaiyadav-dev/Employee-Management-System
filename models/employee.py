from abc import ABC, abstractmethod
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