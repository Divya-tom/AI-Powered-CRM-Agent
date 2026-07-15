from app.langgraph.agent import run_agent

response = run_agent(
"""
Met Dr Sharma today.

Discussed CardioPlus.

Doctor requested research paper.

Follow up next Friday.
"""
)

print(response)