from app.tools.log_interaction_tool import log_interaction

response = log_interaction(
"""
Met Dr Sharma today.

Discussed CardioPlus.

Doctor requested research paper.

Follow up next Friday.
"""
)

print(response)