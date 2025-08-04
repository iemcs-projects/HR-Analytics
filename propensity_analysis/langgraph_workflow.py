from langgraph.graph import StateGraph, END
from agents import score_agent, interpret_agent, summary_agent, risk_alert_agent, report_agent

def build_workflow():
    graph = StateGraph(dict)

    # Add agents as nodes
    graph.add_node("score_agent", score_agent)
    graph.add_node("interpret_agent", interpret_agent)
    graph.add_node("summary_agent", summary_agent)
    graph.add_node("risk_alert_agent", risk_alert_agent)
    graph.add_node("report_agent", report_agent)

    # Define workflow: score → interpret → summary → risk → report → end
    graph.set_entry_point("score_agent")
    graph.add_edge("score_agent", "interpret_agent")
    graph.add_edge("interpret_agent", "summary_agent")
    graph.add_edge("summary_agent", "risk_alert_agent")
    graph.add_edge("risk_alert_agent", "report_agent")
    graph.add_edge("report_agent", END)

    return graph.compile()
