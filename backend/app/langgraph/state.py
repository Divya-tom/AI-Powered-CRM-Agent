from typing import TypedDict


class AgentState(TypedDict):
    user_input: str
    action: str
    result: str