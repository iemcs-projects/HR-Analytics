import os
from langgraph_workflow3 import create_workflow

def main():
    folder_path = "churn_analysis_sheets"

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Folder '{folder_path}' created. Please place Excel files there and rerun the program.")
        return

    excel_files = [os.path.join(folder_path, file) for file in os.listdir(folder_path) if file.endswith('.xlsx')]

    if not excel_files:
        print(f"No Excel files found in '{folder_path}'. Please upload files and rerun the program.")
        return

    workflow = create_workflow()

    for file_path in excel_files:
        result = workflow.invoke({"file_path": file_path})
        print("DEBUG result:", result)

        if "result" not in result:
            print("Error: 'result' key not found in result. Full result:", result)
            continue

        scoring_result = result["result"]

        print(f"\n--- Results for {scoring_result['File Name']} ---")
        print("Extracted Scores:")
        for category, score in scoring_result['Extracted Scores'].items():
            print(f"{category}: {score}")

        print("\nWeighted Scores:")
        for category, weighted in scoring_result['Weighted Scores'].items():
            print(f"{category}: {round(weighted, 2)}")

        print(f"\nFinal Score : {scoring_result['Final Score']}")
        print(f"Satisfaction Level: {scoring_result['Satisfaction Level']}")
        print(f"Analysis: {scoring_result['Analysis']}")
        print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
