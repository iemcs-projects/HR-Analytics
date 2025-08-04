def rank_resumes(state):
    return {
        "ranked_resumes": sorted(state["scored_resumes"], key=lambda x: x["score"], reverse=True)
    }
