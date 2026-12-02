
import streamlit as st
import sqlite3
from database import add_student

st.title("➕ Add New Student")
st.write("Enter the student's personal and academic details.")

st.divider()

with st.form("add_student_form"):

    name = st.text_input("Student Name")

    roll_number = st.text_input("Roll Number")

    email = st.text_input("Email Address")

    course = st.selectbox(
        "Select Course",
        ["B.E. CSE", "B.E. CSE AI/ML", "B.Tech", "BCA", "Other"]
    )

    semester = st.selectbox(
        "Select Semester",
        [1, 2, 3, 4, 5, 6, 7, 8]
    )

    marks = st.number_input(
        "Student Marks (Out of 100)",
        min_value=0.0,
        max_value=100.0,
        value=0.0
    )

    submit = st.form_submit_button(
        "Add Student",
        use_container_width=True
    )

    if submit:

        if not name.strip() or not roll_number.strip():
            st.error("Please enter student name and roll number.")

        elif not email.strip():
            st.error("Please enter an email address.")

        else:
            try:
                add_student(
                    name.strip(),
                    roll_number.strip(),
                    email.strip(),
                    course,
                    semester,
                    marks
                )

                st.success("Student added successfully! 🎉")

            except sqlite3.IntegrityError:
                st.error("This roll number already exists.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")
