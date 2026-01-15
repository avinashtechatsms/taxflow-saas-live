from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.services.models import ClientServiceStatus
from app.audit.external_ca_log import ExternalCALog

router = APIRouter(prefix="/external-ca", tags=["External CA"])

@router.post("/send")
def send_to_external_ca(
    status_id: int,
    remark: str = "",
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("manager", "admin"))
):
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.tenant_id == current_user.tenant_id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Service record not found")

    record.status = "sent_to_ca"

    log = ExternalCALog(
        tenant_id=current_user.tenant_id,
        client_id=record.client_id,
        status_id=status_id,
        action="sent_to_ca",
        remark=remark
    )

    db.add(log)
    db.commit()

    return {
        "message": "Documents sent to External CA",
        "current_status": record.status
    }
