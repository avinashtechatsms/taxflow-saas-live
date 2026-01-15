from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus
from app.notifications.service import send_notification

router = APIRouter(prefix="/approval", tags=["Admin Approval"])

@router.post("/admin-complete")
def admin_complete(
    status_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin"))
):
    # Fetch service record
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.tenant_id == current_user.tenant_id
    ).first()

    if not record or record.status != "approved_by_manager":
        raise HTTPException(status_code=400, detail="Invalid state")

    # Update status
    record.status = "completed"
    db.commit()

    # 🔔 SEND NOTIFICATION TO CLIENT
    send_notification(
        db=db,
        tenant_id=current_user.tenant_id,
        user_id=record.client_id,
        channel="whatsapp",
        message="Your service for this month has been completed successfully. Thank you."
    )

    return {
        "message": "Service marked completed and client notified",
        "status": record.status
    }
