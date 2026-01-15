from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import Service

router = APIRouter(prefix="/services", tags=["Services"])

@router.post("/create")
def create_service(
    name: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin"))
):
    existing = db.query(Service).filter(Service.name == name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Service already exists")

    service = Service(name=name)
    db.add(service)
    db.commit()
    db.refresh(service)

    return {"message": "Service created", "service_id": service.id}


@router.get("/list")
def list_services(db: Session = Depends(get_db)):
    return db.query(Service).filter(Service.is_active == True).all()
