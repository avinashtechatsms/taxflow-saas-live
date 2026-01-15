from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

from app.core.database import engine
from app.core.models import Base

from app.auth.auth_api import router as auth_router
from app.users.admin_api import router as admin_router
from app.users.manager_api import router as manager_router
from app.users.staff_api import router as staff_router
from app.users.manager_create_api import router as manager_create_router
from app.clients.client_api import router as client_router
from app.services.service_api import router as service_router
from app.services.assignment_api import router as assignment_router
from app.services.status_api import router as status_router
from app.documents.models import ServiceDocument
from app.services.staff_assign_api import router as staff_assign_router
from app.documents.upload_api import router as document_router
from app.services.approval_api import router as submit_router
from app.services.manager_approval_api import router as manager_approval_router
from app.services.admin_approval_api import router as admin_approval_router
from app.audit.external_ca_log import ExternalCALog
from app.services.external_ca_api import router as external_ca_router
from app.documents.ca_filed_upload_api import router as ca_upload_router
from app.notifications.notification_api import router as notification_router
from app.users.dashboard_api import router as dashboard_router
from app.services.reports_api import router as reports_router
from app.superadmin.models import SuperAdmin
from app.superadmin.auth_api import router as superadmin_auth_router
from app.superadmin.tenant_api import router as superadmin_tenant_router
from app.superadmin.form_models import FormDefinition
from app.superadmin.form_api import router as superadmin_form_router
from app.superadmin.module_models import TenantModule
from app.superadmin.platform_logs import PlatformLog
from app.superadmin.dashboard_api import router as superadmin_dashboard_router



# ------------------------
# DATABASE TABLE CREATE
# ------------------------
Base.metadata.create_all(bind=engine)

# ------------------------
# FASTAPI APP
# ------------------------
app = FastAPI(
    title="TaxFlow SaaS API",
    version="1.0.0",
    description="Multi-tenant CA Management System"
)

# ------------------------
# CORS
# ------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ------------------------
# SWAGGER BEARER FIX
# ------------------------
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="TaxFlow SaaS API",
        version="1.0.0",
        description="Multi-tenant CA Management System",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }

    for path in openapi_schema["paths"].values():
        for method in path.values():
            method["security"] = [{"BearerAuth": []}]

    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# ------------------------
# ROUTERS
# ------------------------
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(manager_router)
app.include_router(staff_router)
app.include_router(manager_create_router)
app.include_router(client_router)
app.include_router(service_router)
app.include_router(assignment_router)
app.include_router(status_router)

# ------------------------
# BASIC TEST ROUTES
# ------------------------
@app.get("/")
def root():
    return {
        "status": "OK",
        "message": "TaxFlow SaaS Backend is running"
    }

@app.get("/health")
def health_check():
    return {
        "backend": "running",
        "database": "connected",
        "auth": "working"
    }
app.include_router(staff_assign_router)
app.include_router(document_router)
app.include_router(submit_router)
app.include_router(manager_approval_router)
app.include_router(admin_approval_router)
app.include_router(external_ca_router)
app.include_router(ca_upload_router)
app.include_router(notification_router)
app.include_router(dashboard_router)
app.include_router(reports_router)
app.include_router(superadmin_auth_router)
app.include_router(superadmin_tenant_router)
app.include_router(superadmin_form_router)
app.include_router(superadmin_dashboard_router)








