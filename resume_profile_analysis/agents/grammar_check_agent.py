from openai import OpenAI
import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
def grammar_score(state):
    resumes = []
    for r in state["scored_resumes"]:
        prompt = f"Analyze grammar and spelling of the following text. Rate on scale: no errors (4), few (2-3) errors (2), many errors (0). Text: {r['text'][:3000]}"
        res = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        try:
            if "no error" in res.choices[0].message.content.lower():
                r["score"] += 4
            elif "few" in res.choices[0].message.content.lower():
                r["score"] += 2
        except:
            pass
        resumes.append(r)
    return {"scored_resumes": resumes}


