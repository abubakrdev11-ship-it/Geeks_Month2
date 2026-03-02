#                      -------Основы ООП, Создание первых классов, Атрибуты и Методы классов, Принцип ООП - Наследование.-------

# Инкапсуляция - это принцып ООП, данных и методов в одном классе и ограничение примого доступа к данным.
# Полиморфизм - это способность объектов разных классов реагировать на одинаковые сообщения (методы) по-разному.
# Абстракция - это выделение существенных характеристик объекта и отвлечение от несущественных.
# Композиция - это создание сложных объектов из простых объектов.

# 1. Основы ООП: Классы и Объекты
#     Класс — это шаблон или blueprint (чертеж) для создания объектов. Он описывает общие характеристики (атрибуты) и поведение (методы) для группы объектов.
#     Объект — это конкретный экземпляр класса, существующий в памяти. Например, Автомобиль — это класс, а МояМашина (красная, BMW, 2023) — это объект. 


# 2. Атрибуты и Методы классов:
#     Атрибуты (поля, свойства) — это переменные, хранящие данные, характерные для объектов данного класса (например, цвет, скорость, марка для класса Автомобиль).
#     Методы — это функции, определяющие поведение объектов (например, завести_двигатель(), ускориться()). Они работают с атрибутами объекта.


# 3. Принцип ООП - Наследование
#Наследование позволяет создавать новый класс на основе существующего. Новый класс (подкласс) наследует атрибуты и методы родительского класса (суперкласса), что способствует повторному использованию кода и упрощает его поддержку.



# class Car: 
#     def __init__(self, brand , color):
#         self.brand = brand
#         self.color = color
         
#         def info(self):
#              return f"Car - {self.brand}, color - {self.color}"
        
# car1 = car("BMW", "red")
# print(car1.brand)
# print(car1.color)
# print(car1.info())


# class My_animal:
#     def __init__(self, name, food , age):
#         self.name = name
#         self.food = food
#         self.age = age

#     def info(self):
#         return f"Animal - {self.name}\nfood - {self.food}\nage - {self.age}"
    
# animal1 = My_animal('Zaza','Meet','3')
# print(animal1.info())


# Наследование - создание нового класса на основе существующего класса. 



# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def info(self):
#         return f"Car - {self.brand} color - {self.color}"

# car1 = Car("BMW", "Red")
# print(car1.brand)
# print(car1.color)
# print(car1.info())


# class User:
#     def __init__(self, username):
#         self.username = username

#     def get_role(self):
#         return "User"

# class Admin(User):
#     def get_role(self):
#         return "Admin"

# u = User("Alice")
# a = Admin("Bob")

# print(u.get_role())
# print(a.get_role())



# class User:
#     def __init__(self, username , email , is_active = True):
#         self.username = username
#         self.email = email 
#         self.is_active = is_active
#     def get_info(self):
#         return f'Username - {self.username},Email - {self.email} User info - {self.is_active}'
# User1 = User('Abubakr','abubakr@gmail.com','is_active')
# print(User1.get_info())
      