import re

def experience_in_years(text):
    match = re.findall(r'(\d+)\+?\s+years', text, re.IGNORECASE)
    return max([int(m) for m in match], default=0)

def score_resumes(state):
    jd = state["job_description"]
    scored = []
    for resume in state["parsed_resumes"]:
        text = resume["text"].lower()
        score = 0

        def match(field, weight):
            return any(skill.strip().lower() in text for skill in jd[field].split(",")) * weight

        score += match("primary_skills", 30)
        score += match("secondary_skills", 20)
        score += match("tools", 5)
        score += match("degree", 6)
        score += match("certifications", 4)
        score += match("achievement_impact", 5)
        score += match("interests", 2)

        exp = experience_in_years(text)
        if exp >= jd["experience"]:
            score += 5
        elif exp >= 0.5 * jd["experience"]:
            score += 4

        if exp >= jd["relevant_experience"]:
            score += 10
        elif exp >= 0.5 * jd["relevant_experience"]:
            score += 8

        resume["score"] = score
        scored.append(resume)

    return {"scored_resumes": scored}

