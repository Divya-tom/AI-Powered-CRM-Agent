from sqlalchemy import func

from app.database import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction


def insights_tool():

    db = SessionLocal()

    try:

        total_hcps = db.query(HCP).count()

        total_interactions = db.query(Interaction).count()


        specialization_data = (
            db.query(
                HCP.specialization,
                func.count(HCP.id)
            )
            .group_by(HCP.specialization)
            .all()
        )


        specializations = {}

        for spec, count in specialization_data:
            specializations[spec] = count


        # Interactions with scheduled follow-up
        followup_count = (
            db.query(Interaction)
            .filter(
                Interaction.followup.isnot(None)
            )
            .count()
        )


        return {
            "total_hcps": total_hcps,
            "total_interactions": total_interactions,
            "specializations": specializations,
            "followups_available": followup_count
        }


    finally:
        db.close()