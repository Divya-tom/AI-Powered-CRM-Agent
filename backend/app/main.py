from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.models.hcp import HCP
from app.models.interaction import Interaction
from app.routes.hcp_routes import router as hcp_router
from app.routes.interaction_routes import router as interaction_router
from app.routes.edit_routes import router as edit_router
from app.routes.agent_routes import router as agent_router
from app.routes.insights_routes import router as insights_router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI First CRM Backend",
    version="1.0.0"
)

# ✅ Add this block
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routes
app.include_router(hcp_router)
app.include_router(interaction_router)
app.include_router(edit_router)
app.include_router(agent_router)
app.include_router(insights_router)

@app.get("/")
def home():
    return {
        "message": "AI First CRM Backend Running Successfully 🚀"
    }