from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.core.models import User
from app.auth.security import hash_password
from app.core.utils import generate_password

router = APIRouter(prefix="/staff", tags=["Staff"])

@router.post("/create")
def create_staff(
    full_name: str,
    email: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin"))
):
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    raw_password = generate_password()

    staff = User(
        tenant_id=current_user.tenant_id,
        full_name=full_name,
        email=email,
        password_hash=hash_password(raw_password),
        role="staff"
    )

    db.add(staff)
    db.commit()
    db.refresh(staff)

    return {
        "message": "Staff created successfully",
        "staff_id": staff.id,
        "temporary_password": raw_password
    }
