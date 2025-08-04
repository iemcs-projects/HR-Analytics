def jd_input(state):
    print("\n--- Enter Job Description Details ---")
    jd = {
        "primary_skills": input("Primary skills (comma-separated): "),
        "secondary_skills": input("Secondary skills (comma-separated): "),
        "tools": input("Tools and technologies: "),
        "experience": int(input("Total experience required (in years): ")),
        "relevant_experience": int(input("Relevant experience required (in years): ")),
        "degree": input("Degree required: "),
        "certifications": input("Certifications required: "),
        "achievement_impact": input("Achievement/impact expected: "),
        "values": input("Company values: "),
        "location": input("Location: "),
        "interests": input("Additional interests: ")
    }
    return {"job_description": jd}
