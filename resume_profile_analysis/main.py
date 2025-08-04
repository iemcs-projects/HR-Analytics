from langgraph_workflow import workflow
from dotenv import load_dotenv
load_dotenv()

if __name__ == "__main__":
    initial_state = {"resumes": [], "parsed_resumes": [], "scored_resumes": [], "ranked_resumes": []}
    result = workflow.invoke(initial_state)
    print("\n🎯 Final Ranked Resumes:\n")
    for idx, candidate in enumerate(result["ranked_resumes"], 1):
        print(f"{idx}. {candidate['name']} - Score: {candidate['score']}")
