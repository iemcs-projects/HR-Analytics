import pandas as pd
import re

def calculate_metrics(state):
    print("🧮 Calculator Agent: Performing calculations...")
    df = state["df"]

    def clean_currency(val):
        # Remove currency symbols, commas, spaces, and cast to string (in case of int/float)
        val = str(val)
        val = re.sub(r"[^\d.\-]", "", val)  # keep digits, dot, minus; remove everything else
        return val

    # Clean and convert budget/expense columns
    try:
        df["training budget"] = pd.to_numeric(df["training budget"].apply(clean_currency), errors="raise")
        df["training expense"] = pd.to_numeric(df["training expense"].apply(clean_currency), errors="raise")
    except Exception as e:
        raise ValueError(f"❌ Failed to convert 'training budget' or 'training expense' to numeric: {e}")

    percent_completed, profits_or_losses, rois = [], [], []

    for idx, row in df.iterrows():
        budget = row["training budget"]
        expense = row["training expense"]
        total_employees = row["total number of employees"]
        completed = row["no. of employees completing training"]

        percent = (completed / total_employees) * 100 if total_employees else 0
        percent_completed.append(percent)

        if expense < budget:
            if percent > 90:
                profit = (budget - expense)/ expense
                profit = round(profit, 2)  # Round to 2 decimal places
                roi = profit * 100
                profits_or_losses.append("Profit")
                rois.append(roi)
            else:
                profits_or_losses.append("Loss")
                rois.append("NA")
        else:
            profits_or_losses.append("Loss")
            rois.append("NA")

    df["% employees completed"] = percent_completed
    df["profit/loss"] = profits_or_losses
    df["return on investment"] = rois

    print("✅ Calculations complete and columns updated.")
    state["df"] = df
    return state
