from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def admin_summary(
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin"))
):
    tenant_id = current_user.tenant_id

    total = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.tenant_id == tenant_id
    ).count()

    pending = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.tenant_id == tenant_id,
        ClientServiceStatus.status.in_(["pending", "enabled", "in_progress", "review"])
    ).count()

    completed = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.tenant_id == tenant_id,
        ClientServiceStatus.status == "completed"
    ).count()

    sent_to_ca = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.tenant_id == tenant_id,
        ClientServiceStatus.status == "sent_to_ca"
    ).count()

    return {
        "total_services": total,
        "pending_services": pending,
        "completed_services": completed,
        "sent_to_external_ca": sent_to_ca
    }
