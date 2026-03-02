# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def get_info(self):
#         return f'Name - {self.name}\nAge - {self.age}'

# class Student(Person):
#     def __init__(self, student_id):
#         self.student_id = student_id
#     def get_info(self):
#         return f'Student ID - {self.student_id}'
    
# a = Student('304050')
# b = Person('Abubakr', 15)
# print(b.get_info())
# print(a.get_info())


# class Teacher(Person):
#     def __init__(self, subject):
#         self.subject = subject
#     def get_info(self):
#         return f'Subject - {self.subject}'
# c = Teacher('Math')
# print(c.get_info())