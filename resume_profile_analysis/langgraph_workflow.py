from langgraph.graph import StateGraph
from langgraph.graph.message import MessageGraph
from langgraph.graph.schema import create_schema
from agents.jd_input_agent import jd_input
from agents.resume_parser_agent import parse_resumes
from agents.resume_scoring_agent import score_resumes
from agents.grammar_check_agent import grammar_score
from agents.readability_agent import readability_score
from agents.location_match_agent import location_score
from agents.ranking_agent import rank_resumes

state_schema = create_schema({
    "job_description": dict,
    "resumes": list,
    "parsed_resumes": list,
    "scored_resumes": list,
    "ranked_resumes": list
})

graph = StateGraph(state_schema)
graph.add_node("get_job_description", jd_input)
graph.add_node("parse_resumes", parse_resumes)
graph.add_node("score_resumes", score_resumes)
graph.add_node("grammar_score", grammar_score)
graph.add_node("readability_score", readability_score)
graph.add_node("location_score", location_score)
graph.add_node("rank_resumes", rank_resumes)

graph.set_entry_point("get_job_description")
graph.add_edge("get_job_description", "parse_resumes")
graph.add_edge("parse_resumes", "score_resumes")
graph.add_edge("score_resumes", "grammar_score")
graph.add_edge("grammar_score", "readability_score")
graph.add_edge("readability_score", "location_score")
graph.add_edge("location_score", "rank_resumes")
graph.set_finish_point("rank_resumes")

workflow = graph.compile()


