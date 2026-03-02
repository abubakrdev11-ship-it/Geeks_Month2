#                   --------Магические, статичные, классовые методы в классах, множественное наследование.--------
# магические методы - это методы которые начинаются и заканчиваются двойным подчеркиванием __method__
#статиччные методы - это методы которые не требуют создания экземпляра класса для их вызова
#классовые методы - это методы которые работают с самим классом а не с его экземплярами
#множественное наследование - это когда класс может наследовать свойства и методы от нескольких классов

# |`__init__`  | при создании объекта
# | `__str__`  | print(obj)         
# | `__repr__` | отладка              
# | `__len__`  | len(obj)           
# | `__eq__`   | ==                 
# | `__add__`  | + 
                 
#                    Магические =>

# class User:
#     def __init__(self, name , age ):
#         self.name = name 
#         self.age = age 
        
#     def __str__(self):
#         return f'{self.name} {self.age} age'
    
#     def info(self):
#         return f'{self.name} {self.age} age'
    
#     def __len__(self):
#         return self.age
# user = User('Bob',19)
# print(user)
# print(len(user))

#                    Статичные =>
# 
# class MathUtils:
#    @staticmethod
#    def add(a,b):
#       return a + b
# print(MathUtils.add(5, 5)) 

# -------------------------------------

# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
    
#     def __str__(self):
#         return f'Tovar: {self.name}\nCena: {self.price}'
    
#     def __eq__(self):
#         return f'{self.name} {self.price}'
# product = Product('Computer',30000)
# print(product)


# class User:
#     @staticmethod
#     def is_adult(age):
#         if age >18:
#             return True
#         else:
#             False
# print(User.is_adult(16))

#         классовые методы в классах =>

# class User:
#     user_count = 0
#     def __init__(self, name):
#         self.name = name
#         User.users_count += 1

#     @classmethod
#     def get_users_count(cls):
#         return cls.users_count

# u1 = User('A')
# u2 = User('B')
# print(User.get_users_count())


#    множественное наследование =>

class A:
    def say(self):
        return'A'
class B(A):
    def say(self):
        return'B'
class C(A):
    def say(self):
        return'C'
class D(B, C):
    pass

d = D()
print(d.say())
print(D.mro())