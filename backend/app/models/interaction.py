from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from datetime import date

from app.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    hcp_id = Column(Integer, ForeignKey("hcps.id"))

    meeting_type = Column(String(100))

    interaction_date = Column(Date, default=date.today)

    summary = Column(String)

    products = Column(String)

    sentiment = Column(String)

    outcome = Column(String)

    followup = Column(String)

    hcp = relationship(
        "HCP",
        back_populates="interactions"
    )