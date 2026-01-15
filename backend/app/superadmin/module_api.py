from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.superadmin.module_models import TenantModule
from app.superadmin.models import SuperAdmin
from app.auth.security import decode_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/superadmin/modules", tags=["Super Admin - Modules"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/superadmin/auth/login")

def get_superadmin(token: str = Depends(oauth2), db: Session = Depends(get_db)):
    payload = decode_token(token)
    if not payload or payload.get("role") != "superadmin":
        raise HTTPException(status_code=401, detail="Unauthorized")
    sa = db.query(SuperAdmin).filter(SuperAdmin.id == payload.get("superadmin_id")).first()
    if not sa:
        raise HTTPException(status_code=401, detail="Invalid super admin")
    return sa

@router.post("/set")
def set_module(
    tenant_id: int,
    module_name: str,
    is_enabled: bool,
    db: Session = Depends(get_db),
    sa: SuperAdmin = Depends(get_superadmin)
):
    record = db.query(TenantModule).filter(
        TenantModule.tenant_id == tenant_id,
        TenantModule.module_name == module_name
    ).first()

    if record:
        record.is_enabled = is_enabled
    else:
        record = TenantModule(
            tenant_id=tenant_id,
            module_name=module_name,
            is_enabled=is_enabled
        )
        db.add(record)

    db.commit()
    return {"message": "Module updated"}

@router.get("/list")
def list_modules(
    tenant_id: int,
    db: Session = Depends(get_db),
    sa: SuperAdmin = Depends(get_superadmin)
):
    return db.query(TenantModule).filter(
        TenantModule.tenant_id == tenant_id
    ).all()
