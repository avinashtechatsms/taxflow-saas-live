from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.models import Tenant, User
from app.superadmin.models import SuperAdmin
from app.superadmin.platform_logs import PlatformLog
from app.auth.security import decode_token
from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException

router = APIRouter(prefix="/superadmin/dashboard", tags=["Super Admin Dashboard"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/superadmin/auth/login")

def get_superadmin(token: str = Depends(oauth2), db: Session = Depends(get_db)):
    payload = decode_token(token)
    if not payload or payload.get("role") != "superadmin":
        raise HTTPException(status_code=401, detail="Unauthorized")
    sa = db.query(SuperAdmin).filter(
        SuperAdmin.id == payload.get("superadmin_id")
    ).first()
    if not sa:
        raise HTTPException(status_code=401, detail="Invalid super admin")
    return sa

@router.get("/summary")
def platform_summary(
    db: Session = Depends(get_db),
    sa: SuperAdmin = Depends(get_superadmin)
):
    total_tenants = db.query(Tenant).count()
    active_tenants = db.query(Tenant).filter(Tenant.status == "active").count()
    total_admins = db.query(User).filter(User.role == "admin").count()
    total_users = db.query(User).count()
    total_logs = db.query(PlatformLog).count()

    return {
        "total_tenants": total_tenants,
        "active_tenants": active_tenants,
        "total_admins": total_admins,
        "total_users": total_users,
        "platform_logs": total_logs
    }

@router.get("/logs")
def get_platform_logs(
    db: Session = Depends(get_db),
    sa: SuperAdmin = Depends(get_superadmin)
):
    return db.query(PlatformLog).order_by(
        PlatformLog.created_at.desc()
    ).limit(100).all()
