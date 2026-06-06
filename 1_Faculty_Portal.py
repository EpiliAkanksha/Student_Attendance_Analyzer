import streamlit as st
import pandas as pd
from supabase_config import supabase


st.title("👨‍🏫 Faculty Portal")

uploaded_file = st.file_uploader(
    "Upload Attendance Excel File",
    type=["xlsx"]
)

if uploaded_file:

    df = pd.read_excel(uploaded_file)

    st.dataframe(df)

    if st.button("Upload To Database"):

        for _, row in df.iterrows():

            data = {
                "name": row["name"],
                "roll_number": str(row["roll_number"]),
                "attendance": float(row["attendance"])
            }

            existing = supabase.table(
                "student_attendance"
            ).select("*").eq(
                "roll_number",
                str(row["roll_number"])
            ).execute()

            if len(existing.data) > 0:

                supabase.table(
                    "student_attendance"
                ).update(
                    data
                ).eq(
                    "roll_number",
                    str(row["roll_number"])
                ).execute()

            else:

                supabase.table(
                    "student_attendance"
                ).insert(
                    data
                ).execute()

        st.success("Attendance Uploaded Successfully")