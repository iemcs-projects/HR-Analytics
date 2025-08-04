from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def readability_score(state):
    resumes = []
    for r in state["scored_resumes"]:
        prompt = f"Rate readability of this resume: Professional (4), Moderate (3), Poor (0). Resume: {r['text'][:3000]}"
        res = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        content = res.choices[0].message.content.lower()
        if "professional" in content:
            r["score"] += 4
        elif "moderate" in content:
            r["score"] += 3
        resumes.append(r)
    return {"scored_resumes": resumes}
