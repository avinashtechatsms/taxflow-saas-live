from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.superadmin.module_models import TenantModule
from app.auth.dependencies import get_current_user

def require_module(module_name: str):
    def checker(
        user = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        record = db.query(TenantModule).filter(
            TenantModule.tenant_id == user.tenant_id,
            TenantModule.module_name == module_name,
            TenantModule.is_enabled == True
        ).first()

        if not record:
            raise HTTPException(status_code=403, detail="Module not enabled")
        return user
    return checker
