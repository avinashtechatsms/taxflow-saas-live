import os
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.documents.models import ServiceDocument
from app.services.models import ClientServiceStatus
from app.audit.external_ca_log import ExternalCALog
from app.notifications.service import send_notification

UPLOAD_DIR = "uploads"

router = APIRouter(prefix="/external-ca", tags=["External CA Upload"])


@router.post("/upload-filed")
def upload_ca_filed_document(
    status_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("staff", "manager", "admin"))
):
    # 1️⃣ Validate service status
    record = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.tenant_id == current_user.tenant_id,
        ClientServiceStatus.status == "sent_to_ca"
    ).first()

    if not record:
        raise HTTPException(status_code=400, detail="Invalid state")

    # 2️⃣ Save file
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    filename = f"CA_{status_id}_{file.filename}"
    filepath = os.path.join(UPLOAD_DIR, filename)

    with open(filepath, "wb") as f:
        f.write(file.file.read())

    # 3️⃣ Save document record
    doc = ServiceDocument(
        status_id=status_id,
        file_path=filepath,
        uploaded_by=current_user.id
    )

    # 4️⃣ External CA log
    log = ExternalCALog(
        tenant_id=current_user.tenant_id,
        client_id=record.client_id,
        status_id=status_id,
        action="filed_received"
    )

    # 5️⃣ Update workflow status
    record.status = "approved_by_manager"

    db.add(doc)
    db.add(log)
    db.commit()

    # 6️⃣ Notification trigger (AFTER commit)
    send_notification(
        db=db,
        tenant_id=current_user.tenant_id,
        user_id=record.client_id,
        channel="whatsapp",
        message="Filed document received from CA. Processing completed."
    )

    # 7️⃣ Response
    return {
        "message": "CA filed document uploaded successfully",
        "next_status": record.status
    }
