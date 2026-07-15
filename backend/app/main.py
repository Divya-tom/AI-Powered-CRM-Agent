from fastapi import FastAPI

from app.database import Base, engine
from app.models.hcp import HCP
from app.models.interaction import Interaction
from app.routes.hcp_routes import router as hcp_router
from app.routes.interaction_routes import router as interaction_router
from app.routes.edit_routes import router as edit_router
from app.routes.agent_routes import router as agent_router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI First CRM Backend",
    version="1.0.0"
)

# Register Routes
app.include_router(hcp_router)
app.include_router(interaction_router)
app.include_router(edit_router)
app.include_router(agent_router)

@app.get("/")
def home():
    return {
        "message": "AI First CRM Backend Running Successfully 🚀"
    }