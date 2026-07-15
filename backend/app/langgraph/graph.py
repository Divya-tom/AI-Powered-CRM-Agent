from langgraph.graph import StateGraph, END

from app.langgraph.state import AgentState
from app.langgraph.nodes import (
    router_node,
    log_node,
    edit_node,
    followup_node,
    insights_node,
    recommendation_node
)

builder = StateGraph(AgentState)

builder.add_node("router", router_node)
builder.add_node("log", log_node)
builder.add_node("edit", edit_node)
builder.add_node("followup", followup_node)
builder.add_node("insights", insights_node)
builder.add_node("recommendation", recommendation_node)
builder.set_entry_point("router")


def choose_tool(state):

    action = state["action"].lower()

    if action == "edit":
        return "edit"

    elif action == "followup":
        return "followup"

    elif action == "insights":
        return "insights"

    elif action == "recommendation":
        return "recommendation"

    return "log"


builder.add_conditional_edges(
    "router",
    choose_tool
)

builder.add_edge("log", END)
builder.add_edge("edit", END)
builder.add_edge("followup", END)
builder.add_edge("insights", END)
builder.add_edge("recommendation", END)

graph = builder.compile()