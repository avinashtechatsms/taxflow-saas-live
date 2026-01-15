from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.superadmin.models import SuperAdmin
from app.auth.security import verify_password, create_access_token

router = APIRouter(prefix="/superadmin/auth", tags=["Super Admin Auth"])


class SuperAdminLoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def superadmin_login(
    data: SuperAdminLoginRequest,
    db: Session = Depends(get_db)
):
    sa = db.query(SuperAdmin).filter(
        SuperAdmin.email == data.email,
        SuperAdmin.is_active == True
    ).first()

    if not sa or not verify_password(data.password, sa.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "superadmin_id": sa.id,
        "role": "superadmin"
    })

    return {
        "access_token": token,
        "role": "superadmin"
    }
