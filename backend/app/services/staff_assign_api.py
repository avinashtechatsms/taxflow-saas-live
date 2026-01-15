from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/assign", tags=["Staff Assignment"])

@router.post("/staff")
def assign_staff(
    status_id: int,
    staff_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("manager", "admin"))
):
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.tenant_id == current_user.tenant_id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Service record not found")

    record.assigned_staff_id = staff_id
    record.status = "in_progress"
    db.commit()

    return {
        "message": "Staff assigned",
        "status": record.status,
        "assigned_staff_id": staff_id
    }
