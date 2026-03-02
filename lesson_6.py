#                -----Базы данных и СУБД. Работа с БД в Python. Основы SQL, создание таблиц и типы данных, CRUD операции.-----

# СУБД (Система Управления Базами Данных) — это программа, которая управляет базой данных.
# | СУБД       | Где используется        |           
# | ---------- | ----------------------- |
# | SQLite     | маленькие проекты, боты |
# | PostgreSQL | backend, production     |
# | MySQL      | сайты, CMS              |
# | MariaDB    | альтернатива MySQL      |
# | Oracle     | банки                   |
# | MS SQL     | корпоративные системы   |

# SQL (Structured Query Language) — язык структурированных запросов, предназначенный для управления данными в реляционных базах данных.
# Основные команды SQL:
# - CREATE TABLE — создание таблицы
# - INSERT INTO — вставка данных в таблицу
# - SELECT — выборка данных из таблицы
# - UPDATE — обновление данных в таблице
# - DELETE — удаление данных из таблицы
# - DROP TABLE — удаление таблицы

# import sqlite3

# conn = sqlite3.connect('example.db')  # Создание подключения к базе данных (файл example.db)
# cursor = conn.cursor()  # Создание курсора для выполнения SQL-запросов

# # Создание таблицы users с полями id, name и age
# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username TEXT NOT NULL,
#         email TEXT UNIQUE NOT NULL,
#         age INTEGER,
#         is_active BOOLEAN DEFAULT 1
#     )
# ''')
# # Создание таблицы orders с полями id, user_id, product и price
# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS orders (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER NOT NULL,
#         product TEXT NOT NULL,
#         price INTEGER NOT NULL,
        
#         FOREIGN KEY (user_id) REFERENCES users(id)
#     )
# ''')

# conn.commit()  # Сохранение изменений в базе данных

# cursor.execute(
#     'INSERT INTO users (username, email, age) VALUES (?, ?, ?)',
#     ('admin', 'admin1@example.com', 20)
# )

# conn.commit()  # Сохранение изменений в базе данных

# cursor.execute('SELECT id, username, email FROM users')
# users = cursor.fetchall()  # Получение всех записей из таблицы users

# for user in users:
#     print(user)  # Вывод каждой записи

# cursor.execute(
#     'UPDATE users SET email = ? WHERE id = ?',
#     ('new@example.com', 2)
# )

# conn.commit()  # Сохранение изменений в базе данных

# conn.commit()  # Сохранение изменений в базе данных
# users = cursor.fetchall()  # Получение всех записей из таблицы users

# for user in users:
#     print(user)  # Вывод каждой записи

# cursor.execute(
#     'DELETE FROM users WHERE id = ?',
#     (2,)
# )
# conn.commit()  # Сохранение изменений в базе данных


# Типы отношений:
# Один к одному (1:1)
# Каждой записи из таблицы A соответствует ровно одна запись в таблице B.
# Пример: пользователь и его профиль.
# Один ко многим (1:N)
# Одной записи в таблице A могут соответствовать несколько записей в таблице B.
# Пример: автор и книги.
# Многие ко многим (M:N)
# Каждая запись в таблице A может иметь несколько записей в таблице B и наоборот.
# Реализуется через промежуточную таблицу (association table).
# Пример: студенты и курсы.