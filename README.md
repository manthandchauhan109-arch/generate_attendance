# Attendance App

A simple web app built with Python, [Streamlit](https://streamlit.io/), and [Pandas](https://pandas.pydata.org/) to record student attendance entries and save them to a local CSV file (`attendance.csv`).

## Features

- Clean Streamlit form with inputs for:
  - **Attendance ID** (minimum `100`)
  - **Roll Number** (integer, minimum `1`)
  - **Student Name** (required)
- Automatically creates `attendance.csv` on the first submission if it does not already exist.
- Prepends each newly added record to the top of the table and saves without extra index columns (`index=False`).
- Validates inputs before saving and displays clear success or error feedback along with the updated attendance table.

## Project Structure

```text
generate_attendance/
├── generate_attendance.py   # Streamlit attendance form and CSV storage logic
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/generate_attendance.git
   cd generate_attendance
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run generate_attendance.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Fixes Applied

Compared to the initial draft snippet, the following issues were fixed so the app runs cleanly:
- Replaced invalid `st.bigint_input("rollno")` with `st.number_input("Roll Number", min_value=1, step=1)`.
- Fixed `st.text.input("student name")` typo to `st.text_input("Student Name")`.
- Unified reading and writing to `attendance.csv` via `load_attendance()` so the app no longer crashes when `rollno.csv` is missing.
- Added `index=False` to `to_csv("attendance.csv", index=False)`.
- Renamed `id` variable to `attendance_id` to avoid shadowing Python's built-in `id()`.
- Added success feedback and an updated table view after saving.
