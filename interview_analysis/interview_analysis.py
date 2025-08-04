from dotenv import load_dotenv
import os

load_dotenv()

def scoring_agent(state):
    file_path = state.file_path
    from interview_sheet_extractor import process_excel

    all_results = process_excel(file_path)

    return {
        "file_path": file_path,
        "result": {
            "File Name": os.path.basename(file_path),
            "Candidates": all_results
        }
    }
