from fastapi import APIRouter

from app.schemas.interaction_schema import InteractionRequest
from app.services.interaction_service import process_interaction
from app.tools.followup_agent import followup_agent


router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"]
)


@router.post("/chat")
def chat(request: InteractionRequest):
    return process_interaction(request.user_input)


@router.get("/followups")
def get_followups():
    return {
        "followups": followup_agent()
    }