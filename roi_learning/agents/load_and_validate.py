import os
import pandas as pd

def load_and_validate_data(state):
    print("📥 Load & Validate Agent: Looking for an Excel file in input/...")

    input_folder = "input"
    excel_files = [f for f in os.listdir(input_folder) if f.endswith(".xlsx")]
    if not excel_files:
        raise FileNotFoundError("❌ No Excel (.xlsx) file found in the 'input/' folder.")

    excel_path = os.path.join(input_folder, excel_files[0])
    print(f"📂 Found file: {excel_files[0]}, loading now...")

    df = pd.read_excel(excel_path)

    # Columns your Excel has
    expected_cols_in_file = [
        "Training Category",
        "Training Budget",
        "Training Expense",
        "No. of total employee",
        "No. Of Employee Completed"
    ]

    missing_cols = [col for col in expected_cols_in_file if col not in df.columns]
    if missing_cols:
        raise ValueError(f"❌ Missing required columns: {missing_cols}")

    # Rename columns to internal standard names for consistency in the rest of the workflow
    df = df.rename(columns={
        "Training Category": "training category",
        "Training Budget": "training budget",
        "Training Expense": "training expense",
        "No. of total employee": "total number of employees",
        "No. Of Employee Completed": "no. of employees completing training"
    })

    print("✅ Excel file loaded, columns validated, and standardized successfully!")
    state["df"] = df
    return state
