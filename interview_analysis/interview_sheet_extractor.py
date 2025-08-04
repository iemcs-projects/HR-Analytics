import pandas as pd

def process_excel(file_path):
    xl = pd.ExcelFile(file_path)
    all_results = {}

    categories = [
        "Verbal Communication", "Listening Skills", "Attitude & Personality", "Teamwork",
        "Conflict Resolution", "Adaptability", "Technical Knowledge", "Problem-Solving Skills",
        "Time Management", "Leadership Potential", "Organizational Fit", "Motivation & Career Goals",
        "Relevance to Job Role", "Availability & Joining", "Salary Expectations"
    ]

    weightages = {
        "Verbal Communication": 0.1,
        "Listening Skills": 0.05,
        "Attitude & Personality": 0.1,
        "Teamwork": 0.05,
        "Conflict Resolution": 0.05,
        "Adaptability": 0.05,
        "Technical Knowledge": 0.15,
        "Problem-Solving Skills": 0.1,
        "Time Management": 0.05,
        "Leadership Potential": 0.05,
        "Organizational Fit": 0.05,
        "Motivation & Career Goals": 0.05,
        "Relevance to Job Role": 0.05,
        "Availability & Joining": 0.05,
        "Salary Expectations": 0.05
    }

    for sheet_name in xl.sheet_names:
        df = xl.parse(sheet_name, header=None)
        extracted_scores = {}

        for category in categories:
            score_row = df[df[0] == category]
            extracted_scores[category] = score_row.iloc[0, 1] if not score_row.empty else 0

        weighted_scores = {
            category: extracted_scores[category] * weightages[category]
            for category in categories
        }

        final_score = sum(weighted_scores.values())

        if final_score >= 4.0:
            interpretation = "Excellent fit"
            decision = "Strong Hire"
        elif final_score >= 3.5:
            interpretation = "Good fit"
            decision = "Hire"
        elif final_score >= 3.0:
            interpretation = "Average fit; trainable"
            decision = "Consider / Conditional"
        else:
            interpretation = "Below average fit"
            decision = "Reject"

        all_results[sheet_name] = {
            "Extracted Scores": extracted_scores,
            "Weighted Scores": weighted_scores,
            "Final Score": round(final_score, 2),
            "Interpretation": interpretation,
            "Decision": decision
        }

    return all_results
