from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/approval", tags=["Manager Approval"])

@router.post("/manager-approve")
def manager_approve(
    status_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("manager"))
):
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.tenant_id == current_user.tenant_id
    ).first()

    if not record or record.status != "review":
        raise HTTPException(status_code=400, detail="Invalid state")

    record.status = "approved_by_manager"
    db.commit()

    return {"message": "Approved by manager"}
