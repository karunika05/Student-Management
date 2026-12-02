
import sqlite3

def connect_db():
    return sqlite3.connect("students.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_number TEXT UNIQUE NOT NULL,
            email TEXT,
            course TEXT,
            semester INTEGER,
            marks REAL
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, roll_number, email, course, semester, marks):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, roll_number, email, course, semester, marks)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, roll_number, email, course, semester, marks))

    conn.commit()
    conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    conn.close()
    return data


def update_student(student_id, name, roll_number, email,
                   course, semester, marks):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name=?, roll_number=?, email=?,
            course=?, semester=?, marks=?
        WHERE id=?
    """, (name, roll_number, email, course,
          semester, marks, student_id))

    conn.commit()
    conn.close()


def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()


create_table()
