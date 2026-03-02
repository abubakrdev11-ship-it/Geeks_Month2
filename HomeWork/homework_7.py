import sqlite3

conn = sqlite3.connect("hw_7.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS students ( 
        id INTEGER PRIMARY KEY, 
        name TEXT NOT NULL     
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    teacher_id INTEGER
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS student_courses (
    student_id INTEGER,
    course_id INTEGER,
    PRIMARY KEY (student_id, course_id)
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS lessons (
    id INTEGER PRIMARY KEY,
    topic TEXT NOT NULL,
    course_id INTEGER,
    FOREIGN KEY (course_id) REFERENCES courses(id)
    )
""")

conn.commit()

students = [('Abubakr',), ('Dilyor',), ('Abdulloh',), ('Ali',)]
cur.executemany("INSERT INTO students (name) VALUES (?)", students)

teachers = [('Нурболот Ильасбекович',), ('Бексултан Нурланович',)]
cur.executemany("INSERT INTO teachers (name) VALUES (?)", teachers)

courses = [('BackEnd', 1), ('FrontEnd', 2), ('FullStack', 1), ('Python', 2)]
cur.executemany("INSERT INTO courses (title, teacher_id) VALUES (?, ?)", courses)

lessons = [('Introduction to BackEnd', 1),]
cur.executemany("INSERT INTO lessons (topic, course_id) VALUES (?, ?)", lessons)

student_courses = [(1, 1), (1, 2), (2, 1), (2, 3), (3, 4), (4, 2)]
cur.executemany("INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)", student_courses)

conn.commit()