import os
from dotenv import load_dotenv
import pandas as pd
from langgraph_workflow import build_workflow

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is not set in environment variables or .env file.")

# Find Excel file
input_dir = "input"
if not os.path.exists(input_dir):
    raise FileNotFoundError(f"Input folder '{input_dir}' does not exist.")

excel_file = None
for file in os.listdir(input_dir):
    if file.lower().endswith((".xlsx", ".xls")):
        excel_file = os.path.join(input_dir, file)
        break

if not excel_file:
    raise FileNotFoundError(f"No Excel file (.xlsx or .xls) found in '{input_dir}' folder.")

print(f"[INFO] Using file: {excel_file}")

# Load Excel to get sheet names
xlsx = pd.ExcelFile(excel_file)
sheet_names = xlsx.sheet_names  # Each sheet = one candidate

# Build workflow once
workflow = build_workflow()

# Store all results
results = {}

# Run workflow for each candidate
for sheet_name in sheet_names:
    print(f"\n[INFO] Processing candidate: {sheet_name}")
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
    
    temp_path = f"temp_{sheet_name}.xlsx"
    df.to_excel(temp_path, index=False)
    
    initial_state = {"excel_path": temp_path}
    result_state = workflow.invoke(initial_state)
    
    results[sheet_name] = result_state
    os.remove(temp_path)  # Cleanup

# Print individual reports
print("\n==================== INDIVIDUAL REPORTS ====================")
for candidate, state in results.items():
    print(f"\nCandidate: {candidate}")
    print(state["final_report"])

# Comparative Analysis
print("\n==================== COMPARATIVE ANALYSIS ====================")
sorted_candidates = sorted(results.items(), key=lambda x: x[1]["final_score"], reverse=True)

for rank, (name, state) in enumerate(sorted_candidates, 1):
    print(f"{rank}. {name} - Final Score: {state['final_score']:.2f} - Interpretation: {state['interpretation']}")
