from app.database import SessionLocal
from app.models.interaction import Interaction


def save_interaction(data):

    db = SessionLocal()

    interaction = Interaction(
        hcp_id=1,
        meeting_type=data["meeting_type"],
        summary=data["summary"],
        products=data["products"],
        sentiment=data["sentiment"],
        outcome=data["outcome"],
        followup=data["followup"]
    )

    db.add(interaction)

    db.commit()

    db.refresh(interaction)

    db.close()

from app.database import SessionLocal
from app.models.interaction import Interaction


def save_interaction(data):
    print("✅ save_interaction() called")
    print(data)

    db = SessionLocal()

    interaction = Interaction(
        hcp_id=1,
        meeting_type=data["meeting_type"],
        summary=data["summary"],
        products=data["products"],
        sentiment=data["sentiment"],
        outcome=data["outcome"],
        followup=data["followup"]
    )

    db.add(interaction)

    print("✅ Before Commit")

    db.commit()

    print("✅ After Commit")

    db.refresh(interaction)

    db.close()

    return interaction