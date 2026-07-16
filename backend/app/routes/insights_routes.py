from fastapi import APIRouter
from app.tools.insights_tool import insights_tool

router = APIRouter(tags=["Insights"])

@router.get("/insights")
def get_insights():
    return insights_tool()