# Attendance App

A simple web app built with Python, [Streamlit](https://streamlit.io/), and [Pandas](https://pandas.pydata.org/) to record student attendance entries with automatic date stamping and save them to a local CSV file (`attendance.csv`).

## Features

- Clean Streamlit form with inputs for:
  - **Attendance id** (integer, minimum `100`, checked for duplicates)
  - **Roll no** (integer, minimum `1`)
  - **Student name** (required)
- Automatically stamps today's date (`date.today().isoformat()`) on each new record.
- Safely loads `attendance.csv` via `load_attendance()` — returns an empty DataFrame if the file is missing or empty, and creates `attendance.csv` on the first submission.
- Prevents duplicate `Attendance id` values and saves without extra index columns (`index=False`).
- Displays success/error feedback and renders the updated attendance table with `st.dataframe`.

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
