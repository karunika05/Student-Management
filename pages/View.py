
import streamlit as st
import pandas as pd
from database import view_students

st.title("📋 View Student Records")

st.write("View student information and academic performance.")

st.divider()

records = view_students()

if records:

    # Create DataFrame
    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Name",
            "Roll Number",
            "Email",
            "Course",
            "Semester",
            "Marks"
        ]
    )

    # Search student
    search = st.text_input("🔍 Search by Name or Roll Number")

    if search:
        df = df[
            df["Name"].str.contains(search, case=False, na=False) |
            df["Roll Number"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

    # Table 1: Student Information
    st.subheader("👨‍🎓 Student Information")

    info_df = df[
        ["ID", "Name", "Roll Number", "Email", "Course", "Semester"]
    ]

    st.dataframe(
        info_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Table 2: Student Marks
    st.subheader("📊 Student Marks")

    marks_df = df[
        ["ID", "Name", "Roll Number", "Marks"]
    ]

    st.dataframe(
        marks_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Statistics
    st.subheader("📈 Student Statistics")

    total_students = len(records)

    if len(df) > 0:
        average_marks = df["Marks"].fillna(0).mean()

        passed = (df["Marks"].fillna(0) >= 40).sum()

        failed = (df["Marks"].fillna(0) < 40).sum()
    else:
        average_marks = 0
        passed = 0
        failed = 0

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Students", total_students)
    c2.metric("Average Marks", f"{average_marks:.2f}")
    c3.metric("Passed Students", int(passed))

    st.metric("Failed Students", int(failed))

else:
    st.info("No student records found. Add a student first!")
