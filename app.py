import streamlit as st

st.set_page_config(
    page_title="Student Attendance Analyzer",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Student Attendance Analyzer")

st.write("""
### Features

✅ Faculty uploads attendance

✅ Attendance stored in Supabase

✅ Student can check eligibility

✅ Fine Calculation

Use the sidebar to navigate.
""")