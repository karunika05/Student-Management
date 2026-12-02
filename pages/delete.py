
import streamlit as st
from database import view_students, delete_student

st.title("🗑️ Delete Student")

st.write("Remove a student record from the database.")

st.divider()

records = view_students()

if records:

    student = st.selectbox(
        "Select Student to Delete",
        records,
        format_func=lambda x: f"{x[1]} - {x[2]}"
    )

    st.subheader("Student Information")

    st.write(f"**Name:** {student[1]}")
    st.write(f"**Roll Number:** {student[2]}")
    st.write(f"**Email:** {student[3]}")
    st.write(f"**Course:** {student[4]}")
    st.write(f"**Semester:** {student[5]}")
    st.write(f"**Marks:** {student[6]}")

    st.warning("Deleting this student will permanently remove their record.")

    confirm = st.checkbox("I confirm that I want to delete this student.")

    if st.button("Delete Student", type="primary"):

        if confirm:

            delete_student(student[0])

            st.success("Student record deleted successfully! 🗑️")

            st.rerun()

        else:
            st.error("Please confirm before deleting.")

else:
    st.info("No student records available to delete.")
