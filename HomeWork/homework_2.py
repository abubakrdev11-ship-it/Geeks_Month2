# from abc import ABC, abstractmethod
# from functools import wraps


# def log_salary_change(func):
#     @wraps(func)
#     def wrapper(self, new_salary):
#         old_salary = self._Employee__base_salary
#         func(self, new_salary)
#         print(f"Зарплата сотрудника изменилась с {old_salary} на {new_salary}")
#     return wrapper


# class Employee(ABC):
#     def __init__(self, name, base_salary):
#         self.__name = name                
#         self.__base_salary = base_salary   

#     def get_name(self):
#         return self.__name

#     def get_salary(self):
#         return self.__base_salary

#     @log_salary_change
#     def set_salary(self, new_salary):
#         self.__base_salary = new_salary

#     @abstractmethod
#     def calculate_salary(self):
#         pass

#     @abstractmethod
#     def get_info(self):
#         pass


# class Manager(Employee):
#     def __init__(self, name, base_salary, bonus_percent=0.1):
#         super().__init__(name, base_salary)
#         self.bonus_percent = bonus_percent

#     def calculate_salary(self):
#         return self.get_salary() + self.get_salary() * self.bonus_percent

#     def get_info(self):
#         return f"Менеджер: {self.get_name()}, Зарплата: {int(self.calculate_salary())}"


# class Developer(Employee):
#     def __init__(self, name, base_salary, projects, bonus_per_project=5000):
#         super().__init__(name, base_salary)
#         self.projects = projects
#         self.bonus_per_project = bonus_per_project

#     def calculate_salary(self):
#         return self.get_salary() + self.projects * self.bonus_per_project

#     def get_info(self):
#         return f"Программист: {self.get_name()}, Зарплата: {int(self.calculate_salary())}"


# class EmployeeManager:
#     def __init__(self):
#         self.employees = []

#     def add_employee(self, employee):
#         self.employees.append(employee)

#     def get_all_employees_info(self):
#         for emp in self.employees:
#             print(emp.get_info())


# manager = Manager("Иванов", 60000)
# developer = Developer("Петров", 50000, projects=2)

# company = EmployeeManager()
# company.add_employee(manager)
# company.add_employee(developer)

# company.get_all_employees_info()

# developer.set_salary(65000)

# company.get_all_employees_info()