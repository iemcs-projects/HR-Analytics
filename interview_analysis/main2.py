import os
from langgraph_workflow2 import create_workflow

def main():
    folder_path = "interview_sheets"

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
            print("Error: 'result' key not found. Full result:", result)
            continue

        scoring_result = result["result"]
        candidates = scoring_result["Candidates"]

        print(f"\n=== Results from File: {scoring_result['File Name']} ===")

        # Collect for comparative analysis
        comparison_table = []

        for candidate_name, data in candidates.items():
            print(f"\n--- Candidate: {candidate_name} ---")
            print("Extracted Scores:")
            for category, score in data['Extracted Scores'].items():
                print(f"{category}: {score}")

            print("\nWeighted Scores:")
            for category, weighted in data['Weighted Scores'].items():
                print(f"{category}: {round(weighted, 2)}")

            print(f"\nFinal Score: {data['Final Score']}")
            print(f"Interpretation: {data['Interpretation']}")
            print(f"Decision: {data['Decision']}")
            print("-" * 40)

            comparison_table.append((candidate_name, data['Final Score']))

        # Sort candidates by potential
        sorted_candidates = sorted(comparison_table, key=lambda x: x[1], reverse=True)

        print("\n=== Comparative Analysis: Candidate Potential Ranking ===")
        for i, (name, score) in enumerate(sorted_candidates, 1):
            print(f"{i}. {name} - Final Score: {score}")

        print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
