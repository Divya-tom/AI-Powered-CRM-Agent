def generate_followup(summary):
    """
    Generate AI-based follow-up suggestion
    """

    if "CardioPlus" in summary:
        return {
            "recommended_followup": "Schedule a product discussion next Monday",
            "priority": "High",
            "reason": "HCP showed interest in CardioPlus"
        }

    return {
        "recommended_followup": "Send a follow-up email",
        "priority": "Medium",
        "reason": "General interaction follow-up"
    }