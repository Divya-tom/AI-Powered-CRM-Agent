from pydantic import BaseModel


class InteractionRequest(BaseModel):
    user_input: str


class InteractionResponse(BaseModel):
    doctor_name: str
    meeting_type: str
    summary: str
    products: str
    sentiment: str
    outcome: str
    followup: str