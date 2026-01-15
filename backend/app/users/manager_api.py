from fastapi import APIRouter, Depends
from app.auth.dependencies import require_roles
from app.core.models import User

router = APIRouter(prefix="/manager", tags=["Manager"])

@router.get("/tasks")
def manager_tasks(
    current_user: User = Depends(require_roles("manager", "admin"))
):
    return {
        "message": "Manager Task List",
        "user": current_user.full_name,
        "role": current_user.role
    }
