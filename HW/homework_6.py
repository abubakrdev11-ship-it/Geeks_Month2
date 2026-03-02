import sqlite3


conn = sqlite3.connect('homework.db')
cursor = conn.cursor()


cursor.execute('DROP TABLE IF EXISTS tasks')
cursor.execute('DROP TABLE IF EXISTS users')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        is_active BOOLEAN DEFAULT 1
    )
''')


cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name TEXT NOT NULL,
        completed INTEGER NOT NULL DEFAULT 0,
        user_id INTEGER,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
''')

conn.commit()

cursor.execute(
    'INSERT OR IGNORE INTO users (id, username, email, is_active) VALUES (?, ?, ?, ?)',
    (1, 'admin', 'admin1@example.com', 1)
)

cursor.execute(
    'INSERT OR IGNORE INTO users (id, username, email, is_active) VALUES (?, ?, ?, ?)',
    (2, 'Ali', 'admin2@example.com', 1)
)

cursor.execute(
    'INSERT OR IGNORE INTO users (id, username, email, is_active) VALUES (?, ?, ?, ?)',
    (3, 'dilyor', 'admin3@example.com', 1)
)

cursor.execute(
    'INSERT OR IGNORE INTO users (id, username, email, is_active) VALUES (?, ?, ?, ?)',
    (4, 'abuabkr', 'admin4@example.com', 0)
)

conn.commit()

cursor.execute(
    'INSERT INTO tasks (task_name, user_id) VALUES (?, ?)',
    ('Сделать админ-панель', 1)
)

cursor.execute(
    'INSERT INTO tasks (task_name, user_id) VALUES (?, ?)',
    ('Создать базу данных', 1)
)

cursor.execute(
    'INSERT INTO tasks (task_name, user_id) VALUES (?, ?)',
    ('Написать документацию', 2)
)

cursor.execute(
    'INSERT INTO tasks (task_name, user_id) VALUES (?, ?)',
    ('Протестировать приложение', 2)
)

cursor.execute(
    'INSERT INTO tasks (task_name, user_id) VALUES (?, ?)',
    ('Настроить деплой', 3)
)

conn.commit()

print("Все пользователи:")
cursor.execute('SELECT id, username, email, is_active FROM users')
users = cursor.fetchall()
for user in users:
    print(user)

print("\nЗадачи с пользователями:")
cursor.execute('''
    SELECT tasks.id, tasks.task_name, users.username
    FROM tasks
    JOIN users ON tasks.user_id = users.id
''')
tasks = cursor.fetchall()
for task in tasks:
    print(task)

print("\nНевыполненные задачи:")
cursor.execute('SELECT task_name, completed FROM tasks WHERE completed = 0')
incomplete_tasks = cursor.fetchall()

for task in incomplete_tasks:
    print(task)


cursor.execute(
    'UPDATE users SET email = ? WHERE id = ?',
    ('new@example.com', 2)
)


cursor.execute(
    'UPDATE tasks SET completed = 1 WHERE id = ?',
    (2,)
)

cursor.execute(
    'UPDATE users SET is_active = 0 WHERE id = ?',
    (1,)
)

cursor.execute(
    'DELETE FROM tasks WHERE id = ?',
    (2,)
)

cursor.execute(
    'DELETE FROM users WHERE id = ?',
    (3,)
)

conn.commit()