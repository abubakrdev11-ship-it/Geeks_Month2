#                                  -------OOП 2: Другие принципы ООП - Инкапсуляция, Полиморфизм.-------
# Инкапсуляция - это объедениение данных и методов в одном классе и ограничение прямого доступа к данным.
# Полиморфизм - это способность методов обрабатывать объекты разных классов.


# class Car:
#      def __init__(self, make , model , year):
#       self.__make = make
#       self.__model = model
#       self.__year = year
#      def get_make(self):
#          return self.__make
     
#      def set_make(self,make):
#         if isinstance(make , str):
#            self.__make = make
#         else:
#            print('Неверный тип')

# car = Car('Toyota','Corolla','2025')
# print(car.get_make())
# car.set_make('Honda')
# print(car.get_make())

#-------------------------------------------------------------
#              дз
# class Car:
#      def __init__(self, make , model , year):
#       self.__make = make
#       self.__model = model
#       self.__year = year
#      def get_make(self):
#          return self.__make
     
#      def set_make(self,make):
#         if isinstance(make , str):
#            self.__make = make
#         else:
#            print('Неверный тип')
     
#      def set_model(self,model):
#         if isinstance(model , str):
#            self.__model = model
#         else:
#            print('Неверный тип')

#      def set_year(self,year):
#         if isinstance(year , str):
#            self.__year = year
#         else:
#            print('Неверный тип')
           

# car = Car('Toyota','Corolla','2025')
# print(car.get_make())
# car.set_make('Honda')
# print(car.get_make())
# car.set_model('Civic')
# print()

# дз 
#--------------------------------------------------------------

# class Animal:
#     def speak(self):
#         raise NotImplementedError("Подкласс должен реализовать этот метод!")

# class Dog(Animal):
#     def speak(self):
#         return 'Gav'

# class Cat(Animal):
#     def speak(self):
#         return "May"

# def animal_sound(animal):
#     print(animal.speak())

# dog = Dog()
# cat = Cat()
# animal_sound(dog)
# animal_sound(cat)


# from abc import ABC, abstractclassmethod

# def log_method_call(fucn):
#     def wrapper(*args, **kwargs):
#         print(f"Вызов метода: {fucn.__name__}")
#         result = fucn(*args, **kwargs)
#         return result
#     return wrapper

# class Shape(ABC):
#     @abstractclassmethod
#     def area(self):
#         pass

#     @abstractclassmethod
#     def perimeter(self):
#         pass

# class Circle(Shape):
#     def __init__(self, radius):
#         self.__radius = radius

#     @log_method_call
#     def area(self):
#         return 3.14 * self.__radius ** 2

#     @log_method_call
#     def perimeter(self):
#         return 2 * 3.14 * self.__radius

#     def get_radius(self):
#         return self.__radius

#     def set_radius(self, radius):
#         if radius >0 :
#             self.__radius = radius
#         else:
#             print("Error Radius")

#     def _calculate_diameter(self):
#         return self.__radius * 2

# class Rectandle(Shape):
#     def __init__(self, width, heigth):
#         self.__width = width
#         self.__heigth = heigth

#     @log_method_call
#     def area(self):
#         return self.__width * self.__heigth

#     @log_method_call
#     def perimeter(self):
#         return 2 * (self.__width + self.__heigth)

#     def get_dimensions(self):
#         return (self.__width , self.__heigth)

#     def set_dimensions(self, width, heigth):
#         if width > 0 and heigth > 0:
#             self.__width = width
#             self.__heigth = heigth
#         else:
#             print("Error Width and Heigth")

# class ShapeManager:
#     def __init__(self):
#         self.shapes = []

#     def add_shape(self, shape : Shape):
#         if isinstance(shape, Shape):
#             self.shapes.append(shape)
#         else:
#             print("Shape Error")

#     def calculator_total_area(self):
#         total_area = 0
#         for shape in self.shapes:
#             total_area += shape.area()

#         return total_area

#     def calculate_total_perimeter(self):
#         totle_perimeter = 0
#         for shape in self.shapes:
#             totle_perimeter += shape.perimeter()
#         return totle_perimeter

# circle = Circle(5)
# circle.set_radius(10)

# rectangle = Rectandle(4, 6)
# rectangle.set_dimensions(10, 20)

# manager = ShapeManager()
# manager.add_shape(circle)
# manager.add_shape(rectangle)

# print(f"Общая площадь : {manager.calculator_total_area()}")
# print(f"Общая периметр : {manager.calculate_total_perimeter()}")

# circle.area()
# rectangle.perimeter()