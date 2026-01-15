from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.notifications.models import NotificationLog

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.get("/list")
def list_notifications(
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin", "manager"))
):
    return db.query(NotificationLog).filter(
        NotificationLog.tenant_id == current_user.tenant_id
    ).order_by(NotificationLog.created_at.desc()).all()
