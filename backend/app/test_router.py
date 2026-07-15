from app.langgraph.agent import run_agent

print("----------LOG TEST----------")

print(
    run_agent(
        "Met Dr Sharma today. Discussed CardioPlus."
    )
)

print()

print("----------EDIT TEST----------")

print(
    run_agent(
        "Move interaction 1 follow-up to Monday."
    )
)