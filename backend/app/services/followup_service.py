from app.database import SessionLocal
from app.models.interaction import Interaction


def get_followups():

    db = SessionLocal()

    interactions = db.query(Interaction).all()

    result = []

    for interaction in interactions:

        result.append(
            {
                "id": interaction.id,
                "hcp_id": interaction.hcp_id,
                "followup": interaction.followup,
                "summary": interaction.summary
            }
        )

    db.close()

    return result