from langgraph.graph import StateGraph
from interview_analysis import scoring_agent
from pydantic import BaseModel
from typing import Optional, Dict, Any

class StateSchema(BaseModel):
    file_path: str
    result: Optional[Dict[str, Any]] = None

def create_workflow():
    graph = StateGraph(StateSchema)
    graph.add_node("ScoringAgent", scoring_agent)
    graph.set_entry_point("ScoringAgent")
    graph.set_finish_point("ScoringAgent")
    return graph.compile()
