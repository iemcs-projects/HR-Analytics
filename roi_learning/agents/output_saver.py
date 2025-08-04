import pandas as pd

def save_output(state):
    print("📤 Output Agent: Saving final Excel file...")
    df = state["df"]

    # Rename back to original column names before saving
    df = df.rename(columns={
        "training category": "Training Category",
        "training budget": "Training Budget",
        "training expense": "Training Expense",
        "total number of employees": "No. of total employee",
        "no. of employees completing training": "No. Of Employee Completed",
        "% employees completed": "% Employees Completed",
        "profit/loss": "Profit/Loss",
        "return on investment": "Return on Investment"
    })

    total_budget = df["Training Budget"].sum()
    total_expense = df["Training Expense"].sum()

    summary = pd.DataFrame([{
        "Training Category": "TOTAL",
        "Training Budget": total_budget,
        "Training Expense": total_expense,
        "No. of total employee": "",
        "No. Of Employee Completed": "",
        "% Employees Completed": "",
        "Profit/Loss": "",
        "Return on Investment": ""
    }])

    df_final = pd.concat([df, summary], ignore_index=True)

    output_path = "output_with_roi.xlsx"
    df_final.to_excel(output_path, index=False)
    print(f"\n✅ Analysis complete! Download the file at: {output_path}")
    return state
