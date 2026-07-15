from app.tools.followup_tool import followup_tool
from app.tools.ai_followup import generate_followup
from app.database import SessionLocal
from app.models.hcp import HCP


def followup_agent():

    interactions = followup_tool()

    db = SessionLocal()

    results = []

    for interaction in interactions:

        hcp = db.query(HCP).filter(
            HCP.id == interaction["hcp_id"]
        ).first()

        ai_result = generate_followup(
            interaction["summary"]
        )

        results.append({
            "hcp_id": interaction["hcp_id"],
            "hcp_name": hcp.name,
            "specialization": hcp.specialization,
            "hospital": hcp.hospital,
            "previous_summary": interaction["summary"],
            "next_action": ai_result["recommended_followup"],
            "priority": ai_result["priority"],
            "reason": ai_result["reason"]
        })

    db.close()

    return results