import pandas as pd

def process_excel(file_path):
    df = pd.read_excel(file_path, header=None)

    categories = [
        "Competitive Salary", "Work-Life Balance", "Workspace Comfort", "Availability of Resources",
        "Job Security", "Health & Safety Policies", "Clear Job Expectations", "Mental Well-being", "Team Collaboration", "Inclusion & Belonging", "Managerial Support",
        "Social Integration", "Recognition", "Career Progression", "Empowerment", "Skill Development",
        "Alignment with Organizational Mission", "Opportunities for Innovation",
        "Complex Problem-Solving", "Leadership Opportunities"
    ]

    weightages = {
        "Competitive Salary": 15,
        "Work-Life Balance": 15,
        "Workspace Comfort": 5,
        "Availability of Resources": 5,
        "Job Security": 2.5,
        "Health & Safety Policies": 2.5,
        "Clear Job Expectations": 7.5,
        "Mental Well-being": 7.5,        
        "Team Collaboration": 7.5,
        "Inclusion & Belonging": 2.5,
        "Managerial Support": 7.5,
        "Social Integration": 2.5,
        "Recognition": 2.5,
        "Career Progression": 2.5,
        "Empowerment": 2.5,
        "Skill Development": 2.5,
        "Alignment with Organizational Mission": 2.5,
        "Opportunities for Innovation": 2.5,
        "Complex Problem-Solving": 2.5,
        "Leadership Opportunities": 2.5
    }

    extracted_scores = {}
    for category in categories:
        score_row = df[df[2].astype(str).str.strip().str.lower() == category.lower()]
        if not score_row.empty:
            extracted_scores[category] = score_row.iloc[0, 3]
        else:
            extracted_scores[category] = 0

    weighted_scores = {category: extracted_scores[category] * weightages[category] for category in categories}
    final_score = sum(weighted_scores.values()) / 5.0

    if final_score >= 85:
        satisfaction_level = "High satisfaction"
        analysis = "The employee is highly satisfied across various dimensions."
    elif final_score >= 65:
        satisfaction_level = "Moderate Satisfaction"
        analysis = "The employee is generally satisfied but may have areas of concern."
    elif final_score >= 44:
        satisfaction_level = "Neutral or Mixed Satisfaction"
        analysis = "The employee may have mixed feelings or be ambivalent."
    elif final_score >= 23:
        satisfaction_level = "Low Satisfaction"
        analysis = "The employee is unsatisfied in several key areas."
    else:
        satisfaction_level = "Very Low Satisfaction"
        analysis = "The employee is highly dissatisfied."

    return extracted_scores, weighted_scores, final_score, satisfaction_level, analysis
