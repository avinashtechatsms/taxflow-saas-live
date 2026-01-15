from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/status", tags=["Service Status"])

@router.post("/update")
def update_status(
    status_id: int,
    new_status: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("manager", "admin"))
):
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.tenant_id == current_user.tenant_id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    record.status = new_status
    db.commit()

    return {
        "message": "Status updated",
        "status_id": record.id,
        "new_status": record.status
    }
