from fastapi import APIRouter

from app.schemas.interaction_schema import InteractionRequest

from app.services.interaction_service import process_interaction

router = APIRouter(
    prefix="/interaction",
    tags=["AI Interaction"]
)


@router.post("/chat")
def chat(request: InteractionRequest):

    return process_interaction(request.user_input)