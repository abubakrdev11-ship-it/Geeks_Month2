#                                                   -------Анонимная функция-------

# Анонимные функция - это функции, которые не имеют имени и обычно создаются с помощью
# ключевого слова lambda в Python. Они часто используются для создания небольших,
# одноразовых функций, которые можно передать в качестве аргументов другим функциям.


# def result(x):
#     return x * 2
# print(result(5))


# name = lambda x: x *x
# print(name(89))


# name = 5
# print(name)


# numbers = [1,2,3,4,5,6,7,8,9,10,12,13,14,15]
# def result():
#     return numbers *2
# print(result())


# numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# def result(numb):
#     for n in numb:
#         if n % 2 ==0:
#             print(n)
# result(numbers)


# numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# result = list(filter(lambda x: x % 2 ==0, numbers))
# print(result)


# num = 23
# print(lambda x: x * num)(5) 


# numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# print(list(filter(lambda x: x % 2 ==0, numbers)))


# name = ['Nurbolot', 'Ali', 'Aibek', 'Dilyor', 'Abubakr']
# result = sorted(name, key=lambda x: len(x))
# print(result)


# while True:
#     try:
#         num1 = int(input("Введите первое число: "))
#         num2 = int(input("Введите второе число: "))
#         try:

    
#         print("Ошибка ввода. Пожалуйста, введите целые числа.")
#         continue    
#     try:


# while True:
#       try:
#           age = int(input("Введите ваш возраст: "))
#       except:
#             print("Ошибка ввода. Пожалуйста, введите корректный возраст.")
#             continue