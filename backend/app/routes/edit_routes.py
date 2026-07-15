from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.interaction import Interaction
from pydantic import BaseModel

router = APIRouter(
    prefix="/edit",
    tags=["Edit Interaction"]
)


class EditRequest(BaseModel):
    interaction_id: int
    followup: str


@router.put("/followup")
def update_followup(request: EditRequest):

    db: Session = SessionLocal()

    interaction = db.query(Interaction).filter(
        Interaction.id == request.interaction_id
    ).first()

    if not interaction:
        db.close()
        return {
            "message": "Interaction not found"
        }

    interaction.followup = request.followup

    db.commit()
    db.refresh(interaction)
    db.close()

    return {
        "message": "Follow-up updated successfully",
        "followup": interaction.followup
    }