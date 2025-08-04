import os
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from typing import TypedDict

# Define schema for LangGraph state
class WorkflowState(TypedDict):
    df: object  # pandas DataFrame

# Load OpenAI API key for future LLM agents
load_dotenv()
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_KEY:
    print("⚠️  Warning: OPENAI_API_KEY not set in .env. LLM agents will not function.")

# Import agents
from agents.load_and_validate import load_and_validate_data
from agents.calculator import calculate_metrics
from agents.output_saver import save_output

# Build the workflow graph (with required state_schema!)
graph = StateGraph(WorkflowState, name="Multi-Agent Training ROI Analysis")

graph.add_node("Load and Validate Data", load_and_validate_data)
graph.add_node("Calculate Metrics", calculate_metrics)
graph.add_node("Save Output", save_output)

graph.set_entry_point("Load and Validate Data")
graph.add_edge("Load and Validate Data", "Calculate Metrics")
graph.add_edge("Calculate Metrics", "Save Output")
graph.add_edge("Save Output", END)

app = graph.compile()
