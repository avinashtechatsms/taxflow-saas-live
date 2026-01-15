from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/by-month")
def report_by_month(
    month: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin", "manager"))
):
    return db.query(ClientServiceStatus).filter(
        ClientServiceStatus.tenant_id == current_user.tenant_id,
        ClientServiceStatus.month == month
    ).all()


@router.get("/by-status")
def report_by_status(
    status: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin", "manager"))
):
    return db.query(ClientServiceStatus).filter(
        ClientServiceStatus.tenant_id == current_user.tenant_id,
        ClientServiceStatus.status == status
    ).all()
