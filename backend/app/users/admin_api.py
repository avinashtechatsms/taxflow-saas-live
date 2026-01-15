from fastapi import APIRouter, Depends
from app.auth.dependencies import require_roles
from app.core.models import User

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(require_roles("admin"))
):
    return {
        "message": "Welcome Admin",
        "user": current_user.full_name,
        "role": current_user.role
    }
