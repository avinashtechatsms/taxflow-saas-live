from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.superadmin.form_models import FormDefinition
from app.superadmin.models import SuperAdmin
from app.auth.security import decode_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/superadmin/forms", tags=["Super Admin - Forms"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/superadmin/auth/login")

def get_superadmin(token: str = Depends(oauth2), db: Session = Depends(get_db)):
    payload = decode_token(token)
    if not payload or payload.get("role") != "superadmin":
        raise HTTPException(status_code=401, detail="Unauthorized")
    sa = db.query(SuperAdmin).filter(SuperAdmin.id == payload.get("superadmin_id")).first()
    if not sa:
        raise HTTPException(status_code=401, detail="Invalid super admin")
    return sa

@router.post("/save")
def save_form(
    form_name: str,
    fields: list,
    tenant_id: int | None = None,
    db: Session = Depends(get_db),
    sa: SuperAdmin = Depends(get_superadmin)
):
    form = db.query(FormDefinition).filter(
        FormDefinition.form_name == form_name,
        FormDefinition.tenant_id == tenant_id
    ).first()

    if form:
        form.fields = fields
    else:
        form = FormDefinition(
            form_name=form_name,
            tenant_id=tenant_id,
            fields=fields
        )
        db.add(form)

    db.commit()
    return {"message": "Form saved"}

@router.get("/get")
def get_form(
    form_name: str,
    tenant_id: int | None = None,
    db: Session = Depends(get_db)
):
    form = db.query(FormDefinition).filter(
        FormDefinition.form_name == form_name,
        FormDefinition.tenant_id == tenant_id,
        FormDefinition.is_active == True
    ).first()

    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    return form.fields
