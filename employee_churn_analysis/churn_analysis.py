from dotenv import load_dotenv
import os

load_dotenv()

def scoring_agent(state):
    file_path = state.file_path
    from churn_sheet_extractor import process_excel  # Fixed spelling

    extracted_scores, weighted_scores, final_score, satisfaction_level, analysis = process_excel(file_path)

    return {
        "file_path": file_path,
        "result": {
            "File Name": os.path.basename(file_path),
            "Extracted Scores": extracted_scores,
            "Weighted Scores": weighted_scores,
            "Final Score": round(final_score, 2),
            "Satisfaction Level": satisfaction_level,
            "Analysis": analysis
        }
    }
