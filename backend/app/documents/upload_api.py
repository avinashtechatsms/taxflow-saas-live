import os
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.documents.models import ServiceDocument
from app.services.models import ClientServiceStatus

UPLOAD_DIR = "uploads"

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload")
def upload_document(
    status_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("staff"))
):
    status = db.query(ClientServiceStatus).filter(
        ClientServiceStatus.id == status_id,
        ClientServiceStatus.assigned_staff_id == current_user.id
    ).first()

    if not status:
        raise HTTPException(status_code=403, detail="Not allowed")

    filename = f"{status_id}_{file.filename}"
    filepath = os.path.join(UPLOAD_DIR, filename)

    with open(filepath, "wb") as f:
        f.write(file.file.read())

    doc = ServiceDocument(
        status_id=status_id,
        file_path=filepath,
        uploaded_by=current_user.id
    )

    db.add(doc)
    db.commit()

    return {
        "message": "Document uploaded",
        "file": filename
    }
