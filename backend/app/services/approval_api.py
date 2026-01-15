from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/approval", tags=["Approval Flow"])

@router.post("/submit")
def submit_for_approval(
    status_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("staff"))
):
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.assigned_staff_id == current_user.id
    ).first()

    if not record:
        raise HTTPException(status_code=403, detail="Not allowed")

    record.status = "review"
    db.commit()

    return {"message": "Submitted for manager approval"}
