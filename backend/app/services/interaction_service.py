import json

from app.langgraph.agent import run_agent
from app.services.db_service import save_interaction
from app.tools.followup_agent import followup_agent
from app.tools.recommendation_tool import recommendation_tool


def process_interaction(user_input):

    response = run_agent(user_input)

    tool = response["tool"]

    result = response["result"]

    if tool == "LOG":

        data = json.loads(result)

        save_interaction(data)

        return {
            "tool": tool,
            "result": data
        }


    elif tool == "EDIT":

        if isinstance(result, str):
            result = json.loads(result.replace("'", '"'))

        return {
            "tool": tool,
            "result": result
        }


    elif tool == "FOLLOWUP":

        result = followup_agent()

        return {
            "tool": tool,
            "result": result
        }
    
    elif tool == "RECOMMENDATION":

        result = recommendation_tool()

    return {
        "tool": tool,
        "result": result
    }


    return response