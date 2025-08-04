import os
import pandas as pd

PARAMETER_WEIGHTS = {
    "Offer Accepted": 25,
    "Notice Period Served / Resignation Given": 20,
    "Competing Offers (None or Low)": 15,
    "Salary Expectation Match": 10,
    "Timely Document Submission": 10,
    "Candidate Engagement & Communication": 10,
    "Relocation / Personal Constraints": 5,
    "Motivation / Commitment Level": 5,
}

INTERPRETATION_TABLE = [
    (90, 100, "Best Fit / Very Likely", "Proceed confidently; candidate is almost certain to join."),
    (75, 89, "Likely to Join", "Good probability. Maintain regular communication."),
    (60, 74, "Moderate Fit / Risk Zone", "Monitor actively; explore backup candidates."),
    (40, 59, "Slight Fit / High Risk", "Candidate may not join; prepare pipeline or alternate offers."),
    (0, 39, "Not Fit / Very Unlikely", "Do not depend on this candidate; reallocate resources elsewhere."),
]

def score_agent(state):
    excel_path = state["excel_path"]
    df = pd.read_excel(excel_path, header=0)  # Use the first row as column headers: Parameter, Estimated Likelihood

    weighted_scores = {}
    final_score = 0

    for idx, row in df.iterrows():
        param = str(row[df.columns[0]]).strip()  # First column → Parameter name
        likelihood = row[df.columns[1]]          # Second column → Estimated Likelihood

        weight = PARAMETER_WEIGHTS.get(param, 0)
        try:
            likelihood_num = float(likelihood)
        except (ValueError, TypeError):
            raise ValueError(f"Estimated Likelihood for '{param}' is not a valid number: {likelihood}")

        weighted = (weight * likelihood_num) / 100
        weighted_scores[param] = weighted
        final_score += weighted

    state["weighted_scores"] = weighted_scores
    state["final_score"] = final_score
    return state

def interpret_agent(state):
    final_score = state["final_score"]
    interpretation, recommendation = "Unknown", "No recommendation."
    for lower, upper, interp, action in INTERPRETATION_TABLE:
        if lower <= final_score <= upper:
            interpretation, recommendation = interp, action
            break
    state["interpretation"] = interpretation
    state["recommendation"] = recommendation
    return state

def summary_agent(state):
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    weighted_scores = state["weighted_scores"]
    final_score = state["final_score"]
    interpretation = state["interpretation"]
    recommendation = state["recommendation"]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are an HR assistant summarizing candidate assessment results."},
            {"role": "user", "content": f"""Weighted Scores: {weighted_scores}
Final Score: {final_score}
Interpretation: {interpretation}
Recommendation: {recommendation}"""},
        ],
    )
    summary = response.choices[0].message.content
    state["summary"] = summary
    return state

def risk_alert_agent(state):
    final_score = state["final_score"]
    if final_score < 60:
        state["risk_alert"] = "⚠️ HIGH RISK: Candidate score indicates potential dropout risk. Prepare alternatives."
    else:
        state["risk_alert"] = "✅ No major risk detected."
    return state

def report_agent(state):
    report_lines = []
    report_lines.append("======= FINAL CANDIDATE REPORT =======")
    report_lines.append(f"Final Score: {state['final_score']:.2f}")
    report_lines.append(f"Interpretation: {state['interpretation']}")
    report_lines.append(f"Recommendation: {state['recommendation']}")
    report_lines.append("\n=== Weighted Scores ===")
    for param, score in state["weighted_scores"].items():
        report_lines.append(f"{param}: {score:.2f}")
    report_lines.append("\n=== Agentic Summary ===")
    report_lines.append(state["summary"])
    report_lines.append("\n=== Risk Alert ===")
    report_lines.append(state["risk_alert"])

    state["final_report"] = "\n".join(report_lines)
    return state
