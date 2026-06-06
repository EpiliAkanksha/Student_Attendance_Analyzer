import streamlit as st
from supabase_config import supabase

st.title("🎓 Student Portal")

name = st.text_input("Enter Name")

roll = st.text_input("Enter Roll Number")

if st.button("Check Attendance"):

    result = supabase.table(
        "student_attendance"
    ).select(
        "*"
    ).eq(
        "roll_number",
        roll
    ).execute()

    if len(result.data) == 0:

        st.error("Student Not Found")

    else:

        student = result.data[0]

        if student["name"].lower() != name.lower():

            st.error("Name and Roll Number mismatch")

        else:

            attendance = student["attendance"]

            st.success(
                f"Attendance : {attendance}%"
            )

            if attendance >= 75:

                st.success(
                    "✅ You are eligible to write the exam"
                )

            elif attendance >= 60:

                st.warning(
                    """
                    ❌ Not Eligible

                    Fine Amount : ₹3000
                    """
                )

            elif attendance >= 50:

                st.warning(
                    """
                    ❌ Not Eligible

                    Fine Amount : ₹4000
                    """
                )

            else:

                st.error(
                    """
                    ❌ Not Eligible

                    Fine Amount : ₹5000
                    """
                )