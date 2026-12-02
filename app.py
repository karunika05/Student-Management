
import streamlit as st
from database import view_students

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

# Fetch student records from SQLite database
records = view_students()

total_students = len(records)

total_courses = len(set(
    row[4] for row in records if row[4]
))


# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #F7F6FC;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #292447;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.hero {
    background: linear-gradient(120deg, #51458D, #8978C9);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
}

.hero p {
    color: #F0EDFF;
    font-size: 16px;
}

.stat-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #EAE6F5;
    box-shadow: 0 3px 12px rgba(50,40,90,0.05);
}

.stat-card h3 {
    color: #77718D;
    font-size: 15px;
}

.stat-card h2 {
    color: #51458D;
    font-size: 29px;
}

.action-card {
    background: white;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #EAE6F5;
    min-height: 155px;
    margin-bottom: 12px;
}

.action-card h3 {
    color: #40376F;
    font-size: 20px;
}

.action-card p {
    color: #77718D;
    font-size: 14px;
}

.footer {
    text-align: center;
    color: #9993AA;
    padding: 25px;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.markdown("# 🎓 EduManage")
st.sidebar.caption("STUDENT PORTAL")
st.sidebar.divider()

st.sidebar.markdown("### MENU")

st.sidebar.page_link(
    "app.py",
    label="Dashboard",
    icon="🏠"
)

st.sidebar.page_link(
    "pages/Add_student.py",
    label="Add Student",
    icon="➕"
)

st.sidebar.page_link(
    "pages/View.py",
    label="View Students",
    icon="📋"
)

st.sidebar.page_link(
    "pages/Update.py",
    label="Update Student",
    icon="✏️"
)

st.sidebar.page_link(
    "pages/Delete.py",
    label="Delete Student",
    icon="🗑️"
)

st.sidebar.divider()

st.sidebar.caption("Student Management System")
st.sidebar.caption("Version 1.0")


# Welcome banner
st.markdown("""
<div class="hero">
    <h1>Welcome to EduManage! 👋</h1>
    <p>Manage your students, organize records and keep everything
    in one place.</p>
    <p>YOUR SMART STUDENT MANAGEMENT DASHBOARD</p>
</div>
""", unsafe_allow_html=True)


# Statistics
st.subheader("📊 Dashboard Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="stat-card">
        <h3>👨‍🎓 Total Students</h3>
        <h2>{total_students}</h2>
        <p>Registered students</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="stat-card">
        <h3>📚 Courses</h3>
        <h2>{total_courses}</h2>
        <p>Available courses</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-card">
        <h3>🏫 System Status</h3>
        <h2>Active</h2>
        <p>Management portal</p>
    </div>
    """, unsafe_allow_html=True)


# Quick Actions
st.markdown("")
st.subheader("⚡ Quick Actions")
st.write("Choose what you want to do today.")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="action-card">
        <h3>➕ Add New Student</h3>
        <p>Register a new student and enter their
        personal and academic details.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/Add_student.py",
        label="Add Student →",
        icon="➕"
    )

    st.markdown("""
    <div class="action-card">
        <h3>📋 View Students</h3>
        <p>Explore and view all registered student
        information in one place.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/View.py",
        label="View Records →",
        icon="📋"
    )

with col2:

    st.markdown("""
    <div class="action-card">
        <h3>✏️ Update Student</h3>
        <p>Edit student details and keep academic
        information up to date.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/Update.py",
        label="Update Details →",
        icon="✏️"
    )

    st.markdown("""
    <div class="action-card">
        <h3>🗑️ Delete Student</h3>
        <p>Remove student records that are no longer
        required.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/Delete.py",
        label="Delete Records →",
        icon="🗑️"
    )


# Footer
st.markdown("""
<div class="footer">
    EduManage | Student Management System <br>
    Made with ❤️ using Python & Streamlit
</div>
""", unsafe_allow_html=True)
