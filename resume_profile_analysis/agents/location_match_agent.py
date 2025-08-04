def location_score(state):
    resumes = []
    job_loc = state["job_description"]["location"].lower()
    for r in state["scored_resumes"]:
        text = r["text"].lower()
        if job_loc in text:
            r["score"] += 2
        if "remote" in text and any(city in text for city in ["delhi", "mumbai", "bangalore", "kolkata"]):
            r["score"] += 2
        resumes.append(r)
    return {"scored_resumes": resumes}


