#    -------Реляционные базы данных и типы соотношения таблиц. Агрегационные функции и группировка данных. Вложенные запросы. Views.-------

# import sqlite3

# conn = sqlite3.connect(":memory:")
# cur = conn.cursor()

# cur.execute("""
#     CREATE TABLE IF NOT EXISTS students ( 
#         id INTEGER PRIMARY KEY, 
#         name TEXT NOT NULL     
#     )
# """)

# cur.execute("""
#     CREATE TABLE IF NOT EXISTS profiles ( 
#         id INTEGER PRIMARY KEY, 
#         student_id INTEGER UNIQUE,
#         age INTEGER,
#         grade TEXT,
#         FOREIGN KEY(student_id) REFERENCES students(id)
#     )
# """)

# cur.execute("""
#     CREATE TABLE IF NOT EXISTS teachers ( 
#         id INTEGER PRIMARY KEY, 
#         name TEXT NOT NULL     
#     )
# """)

# cur.execute("""
#     CREATE TABLE IF NOT EXISTS courses ( 
#         id INTEGER PRIMARY KEY, 
#         name TEXT NOT NULL,
#         teacher_id INTEGER,
#         FOREIGN KEY(teacher_id) REFERENCES teachers(id)
#     )
# """)

# cur.execute("""
#     CREATE TABLE IF NOT EXISTS lessons ( 
#         id INTEGER PRIMARY KEY, 
#         course_id INTEGER,
#         topic TEXT,
#         FOREIGN KEY(course_id) REFERENCES courses(id)
#     )
# """)

# cur.execute("""
#     CREATE TABLE IF NOT EXISTS student_courses ( 
#         student_id INTEGER,
#         course_id INTEGER,
#         PRIMARY KEY(student_id, course_id),
#         FOREIGN KEY(student_id) REFERENCES students(id)
#         FOREIGN KEY(course_id) REFERENCES courses(id)
#     )
# """)

# conn.commit()

# students = [(1, 'Alice'), (2, 'Bob'), (3, 'Charlie')]
# cur.executemany("INSERT INTO students VALUES (?, ?)", students)

# profiles = [(1, 1, 18, 'A'), (2, 2, 19, 'B'), (3, 3, 20, 'A')]
# cur.executemany("INSERT INTO profiles VALUES (?, ?, ?, ?)", profiles)

# teachers = [(1, 'Dr. Smith'), (2, 'Prof. Johnson')]
# cur.executemany("INSERT INTO teachers VALUES (?, ?)", teachers)

# courses = [(1, 'Math', 1), (2, 'Science', 2)]
# cur.executemany("INSERT INTO courses VALUES (?, ?, ?)", courses)

# lessons = [(1, 1, 'Algebra'), (2, 1, 'Geometry'), (3, 2, 'Physics')]
# cur.executemany("INSERT INTO lessons VALUES (?, ?, ?)", lessons)

# student_courses = [(1, 1), (1, 2), (2, 1)]
# cur.executemany("INSERT INTO student_courses VALUES (?, ?)", student_courses)

# conn.commit()