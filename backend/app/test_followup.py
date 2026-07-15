# Import models first so SQLAlchemy registers them
from app.models import HCP, Interaction

from app.tools.followup_tool import followup_tool

print(followup_tool())