import os
import streamlit as st
import pandas as pd

CSV_FILE = "attendance.csv"
COLUMNS = ["id", "rollno", "name"]


def load_attendance():
    """Load existing attendance records from CSV, or return an empty DataFrame."""
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE)
    return pd.DataFrame(columns=COLUMNS)


# Read existing attendance data
attendance_df = load_attendance()

# Display title and caption
st.title("Attendance")
st.caption("Fill the details below!")

# Create input fields for attendance data
attendance_id = st.number_input("Attendance ID", min_value=100, step=1)
rollno = st.number_input("Roll Number", min_value=1, step=1)
name = st.text_input("Student Name")

# Handle form submission
if st.button("Add Attendance"):
    if attendance_id and rollno and name.strip():
        new_entry = pd.DataFrame({
            "id": [int(attendance_id)],
            "rollno": [int(rollno)],
            "name": [name.strip()],
        })

        attendance_df = pd.concat([new_entry, attendance_df], ignore_index=True)
        attendance_df.to_csv(CSV_FILE, index=False)

        st.success("Attendance added successfully!")
        st.write(attendance_df)
    else:
        st.error("Please fill all the details.")
