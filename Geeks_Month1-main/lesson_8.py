#                                       ------ Контекстный менеджер “with”, работа с файлами ------

#  Контекстный менеджер "with" в Python используется для управления ресурсами, такими как файлы.
#  Он обеспечивает автоматическое освобождение ресурсов после завершения работы с ними,  
#  даже если возникает ошибка во время выполнения кода внутри блока "with".


# with open("example.txt", "r") as file:
#      file.write("Hello, World!")
     

# read_file = open("example.txt", "r")
# read_file.read()
# print(read_file)
# read_file.close()


# r - открыть файл для чтения (по умолчанию)
# w - открыть файл для записи (создает новый файл или перезаписывает существующий
# a - открыть файл для добавления (добавляет данные в конец файла)
# b - открыть файл в бинарном режиме


# with open('test.txt', 'r') as read_file:
#     result = read_file.read()
#     print(result)


# with open ('homework.txt', 'w') as do_hw:
#     do_hw.write('name = Abubakr')


# with open('homework.py', 'a') as add_text:
#     add_text.write('print(name)')


# with open("student.txt", "a") as file:
#     file.write('Dilyor\nAbubakr\nAbdulloh\nMuhammad\nAli')
    
