from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/assign", tags=["Service Assignment"])

@router.post("/client")
def assign_service_to_client(
    client_id: int,
    service_id: int,
    month: str,  # YYYY-MM
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin", "manager"))
):
    status = ClientServiceStatus(
        tenant_id=current_user.tenant_id,
        client_id=client_id,
        service_id=service_id,
        month=month,
        status="pending"
    )

    db.add(status)
    db.commit()
    db.refresh(status)

    return {
        "message": "Service assigned to client",
        "status_id": status.id,
        "current_status": status.status
    }
