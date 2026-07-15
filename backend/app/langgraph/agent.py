from app.langgraph.graph import graph


def run_agent(user_input):

    result = graph.invoke(
        {
            "user_input": user_input,
            "action": "",
            "result": ""
        }
    )

    return {
        "tool": result["action"],
        "result": result["result"]
    }