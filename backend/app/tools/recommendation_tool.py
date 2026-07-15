from app.database import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction


def recommendation_tool(hcp_id=1):

    db = SessionLocal()

    try:
        # Fetch HCP details
        hcp = db.query(HCP).filter(
            HCP.id == hcp_id
        ).first()

        if not hcp:
            return {
                "message": "HCP not found"
            }

        # Fetch previous interactions
        interactions = db.query(Interaction).filter(
            Interaction.hcp_id == hcp_id
        ).all()


        recommendations = []

        # Recommendation based on specialization
        if hcp.specialization.lower() == "cardiologist":
            recommendations.extend([
                "Cardiology Product Brochure",
                "Clinical Trial Summary",
                "Patient Outcome Presentation"
            ])

        else:
            recommendations.extend([
                "Product Overview Brochure",
                "Clinical Information Sheet"
            ])


        return {
            "hcp_id": hcp.id,
            "hcp_name": hcp.name,
            "specialization": hcp.specialization,
            "recommended_material": recommendations,
            "reason": f"Recommendations generated based on {hcp.specialization} profile and interaction history",
            "previous_interactions": len(interactions)
        }


    finally:
        db.close()