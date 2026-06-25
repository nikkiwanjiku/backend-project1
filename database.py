import sqlite3
from contextlib import contextmanager

sqlite_file_name = "school.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def create_tables():
    with get_connection() as connection:

        # Students table
        connection.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            email TEXT UNIQUE,
            country TEXT,
            id_number INTEGER UNIQUE
        )
        """)

        # Teachers table
        connection.execute("""
        CREATE TABLE IF NOT EXISTS teachers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            email TEXT UNIQUE,
            department TEXT NOT NULL,
            salary REAL
        )
        """)

        # Courses table
        connection.execute("""
        CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            course_code TEXT UNIQUE NOT NULL,
            credit_hours INTEGER,
            semester TEXT,
            lecturer TEXT
        )
        """)


# ==========================
# STUDENT CRUD OPERATIONS
# ==========================

def add_student(name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO students(name, age, email, country, id_number)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, age, email, country, id_number)
        )


def get_students():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM students"
        ).fetchall()


def get_student(id_number):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM students WHERE id_number=?",
            (id_number,)
        ).fetchone()


def update_student(id_number, name, age, email, country):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE students
            SET name=?,
                age=?,
                email=?,
                country=?
            WHERE id_number=?
            """,
            (name, age, email, country, id_number)
        )


def delete_student(id_number):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM students WHERE id_number=?",
            (id_number,)
        )


# ==========================
# TEACHER CRUD OPERATIONS
# ==========================

def add_teacher(name, age, email, department, salary):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO teachers(name, age, email, department, salary)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, age, email, department, salary)
        )


def get_teachers():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM teachers"
        ).fetchall()


def get_teacher(teacher_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM teachers WHERE id=?",
            (teacher_id,)
        ).fetchone()


def update_teacher(teacher_id, name, age, email, department, salary):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE teachers
            SET name=?,
                age=?,
                email=?,
                department=?,
                salary=?
            WHERE id=?
            """,
            (name, age, email, department, salary, teacher_id)
        )


def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM teachers WHERE id=?",
            (teacher_id,)
        )


# ==========================
# COURSE CRUD OPERATIONS
# ==========================

def add_course(course_name, course_code, credit_hours, semester, lecturer):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO courses(
                course_name,
                course_code,
                credit_hours,
                semester,
                lecturer
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                course_name,
                course_code,
                credit_hours,
                semester,
                lecturer
            )
        )


def get_courses():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM courses"
        ).fetchall()


def get_course(course_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM courses WHERE id=?",
            (course_id,)
        ).fetchone()


def update_course(
        course_id,
        course_name,
        course_code,
        credit_hours,
        semester,
        lecturer):

    with get_connection() as connection:
        connection.execute(
            """
            UPDATE courses
            SET course_name=?,
                course_code=?,
                credit_hours=?,
                semester=?,
                lecturer=?
            WHERE id=?
            """,
            (
                course_name,
                course_code,
                credit_hours,
                semester,
                lecturer,
                course_id
            )
        )


def delete_course(course_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM courses WHERE id=?",
            (course_id,)
        )