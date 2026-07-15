from app.tools.router_tool import classify_intent
from app.tools.log_interaction_tool import log_interaction
from app.tools.edit_interaction_tool import edit_interaction
from app.tools.followup_agent import followup_agent
from app.tools.insights_tool import insights_tool
from app.tools.recommendation_tool import recommendation_tool


def router_node(state):
    """
    AI decides which tool to use.
    """

    action = classify_intent(state["user_input"])

    state["action"] = action

    print(f"Selected Tool: {action}")

    return state


def log_node(state):
    """
    Log Interaction Tool
    """

    result = log_interaction(state["user_input"])

    state["result"] = result

    return state


def edit_node(state):
    """
    Edit Interaction Tool
    """

    result = edit_interaction(state["user_input"])

    state["result"] = str(result)

    return state


def followup_node(state):
    """
    AI Follow-up Recommendation Tool
    """

    result = followup_agent()

    state["result"] = result

    return state


def insights_node(state):
    """
    CRM Insights Tool
    """

    result = insights_tool()

    state["result"] = result

    return state

def recommendation_node(state):
    """
    Recommendation Tool
    """

    result = recommendation_tool()

    state["result"] = result

    return state