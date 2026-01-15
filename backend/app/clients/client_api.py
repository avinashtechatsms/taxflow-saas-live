from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.dependencies import require_roles
from app.core.database import get_db
from app.core.models import User
from app.auth.security import hash_password
from app.core.utils import generate_password

router = APIRouter(prefix="/clients", tags=["Clients"])

@router.post("/create")
def create_client(
    full_name: str,
    email: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "manager"))
):
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    raw_password = generate_password()

    client = User(
        tenant_id=current_user.tenant_id,
        full_name=full_name,
        email=email,
        password_hash=hash_password(raw_password),
        role="client"
    )

    db.add(client)
    db.commit()
    db.refresh(client)

    return {
        "message": "Client created successfully",
        "client_id": client.id,
        "temporary_password": raw_password
    }
