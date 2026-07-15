from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.hcp import HCP
from app.schemas.hcp_schema import HCPCreate


router = APIRouter(
    prefix="/hcp",
    tags=["HCP"]
)


@router.post("/")
def create_hcp(hcp: HCPCreate, db: Session = Depends(get_db)):
    
    new_hcp = HCP(
        name=hcp.name,
        specialization=hcp.specialization,
        hospital=hcp.hospital,
        email=hcp.email,
        phone=hcp.phone
    )

    db.add(new_hcp)
    db.commit()
    db.refresh(new_hcp)

    return {
        "message": "HCP Created Successfully",
        "data": {
            "id": new_hcp.id,
            "name": new_hcp.name,
            "specialization": new_hcp.specialization,
            "hospital": new_hcp.hospital,
            "email": new_hcp.email,
            "phone": new_hcp.phone
        }
    }


# ADD HERE 👇
@router.get("/{hcp_id}")
def get_hcp(hcp_id: int, db: Session = Depends(get_db)):

    hcp = db.query(HCP).filter(
        HCP.id == hcp_id
    ).first()

    if not hcp:
        return {
            "message": "HCP not found"
        }

    return {
        "id": hcp.id,
        "name": hcp.name,
        "specialization": hcp.specialization,
        "hospital": hcp.hospital,
        "email": hcp.email,
        "phone": hcp.phone
    }