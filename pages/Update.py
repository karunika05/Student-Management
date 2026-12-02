
import streamlit as st
import sqlite3
from database import view_students, update_student

st.title("✏️ Update Student Details")

st.write("Select a student to update their information.")

st.divider()

records = view_students()

if records:

    student = st.selectbox(
        "Select Student",
        records,
        format_func=lambda x: f"{x[1]} - {x[2]}"
    )

    st.subheader("Edit Student Information")

    with st.form("update_student_form"):

        name = st.text_input(
            "Student Name",
            value=student[1]
        )

        roll_number = st.text_input(
            "Roll Number",
            value=student[2]
        )

        email = st.text_input(
            "Email Address",
            value=student[3] or ""
        )

        course_options = [
            "B.E. CSE", "B.E. CSE AI/ML",
            "B.Tech", "BCA", "Other"
        ]

        course = st.selectbox(
            "Course",
            course_options,
            index=course_options.index(student[4])
            if student[4] in course_options else 0
        )

        semester = st.selectbox(
            "Semester",
            [1, 2, 3, 4, 5, 6, 7, 8],
            index=(student[5] - 1) if student[5] else 0
        )

        marks = st.number_input(
            "Marks (Out of 100)",
            min_value=0.0,
            max_value=100.0,
            value=float(student[6] or 0)
        )

        submit = st.form_submit_button(
            "Update Student",
            use_container_width=True
        )

        if submit:

            if not name.strip() or not roll_number.strip():
                st.error("Name and Roll Number cannot be empty.")

            elif not email.strip():
                st.error("Please enter an email address.")

            else:
                try:
                    update_student(
                        student[0],
                        name.strip(),
                        roll_number.strip(),
                        email.strip(),
                        course,
                        semester,
                        marks
                    )

                    st.success("Student details updated successfully! ✅")

                except sqlite3.IntegrityError:
                    st.error("This roll number is already used.")

                except Exception as e:
                    st.error(f"Error: {e}")

else:
    st.info("No student records available to update.")
