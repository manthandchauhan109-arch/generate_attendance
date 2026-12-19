import os
from datetime import date

import streamlit as st
import pandas as pd

CSV_FILE = "attendance.csv"
COLUMNS = ["id", "rollno", "name", "date"]


def load_attendance():
    """Read existing attendance; return an empty table if the file is missing/empty."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE)
    return pd.DataFrame(columns=COLUMNS)


attendance_df = load_attendance()

st.title("Attendance")
st.caption("Fill the details below!!")

att_id = st.number_input("Attendance id", min_value=100, step=1)
rollno = st.number_input("Roll no", min_value=1, step=1, format="%d")
name = st.text_input("Student name")

if st.button("Add attendance"):
    if name.strip():
        if int(att_id) in attendance_df["id"].astype(int).values:
            st.error("This attendance id already exists. Use a different id.")
        else:
            new_row = pd.DataFrame({
                "id": [int(att_id)],
                "rollno": [int(rollno)],
                "name": [name.strip()],
                "date": [date.today().isoformat()],
            })

            attendance_df = pd.concat([attendance_df, new_row], ignore_index=True)
            attendance_df.to_csv(CSV_FILE, index=False)

            st.success("Attendance added successfully")
            st.dataframe(attendance_df)
    else:
        st.error("Please fill all the details")
