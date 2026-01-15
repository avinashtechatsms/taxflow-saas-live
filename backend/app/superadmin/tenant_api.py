from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.models import Tenant, User
from app.auth.security import hash_password
from app.superadmin.models import SuperAdmin
from app.auth.dependencies import decode_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/superadmin/tenants", tags=["Super Admin - Tenants"])

oauth2 = OAuth2PasswordBearer(tokenUrl="/superadmin/auth/login")

def get_superadmin(token: str = Depends(oauth2), db: Session = Depends(get_db)):
    payload = decode_token(token)
    if not payload or payload.get("role") != "superadmin":
        raise HTTPException(status_code=401, detail="Unauthorized")
    sa = db.query(SuperAdmin).filter(SuperAdmin.id == payload.get("superadmin_id")).first()
    if not sa:
        raise HTTPException(status_code=401, detail="Invalid super admin")
    return sa

@router.post("/create")
def create_tenant(
    office_name: str,
    domain: str,
    admin_name: str,
    admin_email: str,
    admin_password: str,
    db: Session = Depends(get_db),
    superadmin: SuperAdmin = Depends(get_superadmin)
):
    # Check domain uniqueness
    if db.query(Tenant).filter(Tenant.domain == domain).first():
        raise HTTPException(status_code=400, detail="Domain already exists")

    tenant = Tenant(
        name=office_name,
        domain=domain,
        created_by_superadmin=superadmin.id,
        status="active"
    )

    db.add(tenant)
    db.commit()
    db.refresh(tenant)

    admin = User(
        tenant_id=tenant.id,
        full_name=admin_name,
        email=admin_email,
        password_hash=hash_password(admin_password),
        role="admin"
    )

    db.add(admin)
    db.commit()

    return {
        "message": "Tenant & Admin created",
        "tenant_id": tenant.id,
        "admin_email": admin_email
    }
@router.post("/status")
def update_tenant_status(
    tenant_id: int,
    status: str,  # active / suspended
    db: Session = Depends(get_db),
    superadmin: SuperAdmin = Depends(get_superadmin)
):
    tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")

    tenant.status = status
    db.commit()

    return {"message": "Tenant status updated", "status": status}
