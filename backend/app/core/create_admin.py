from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.core.models import Tenant, User
from app.auth.security import hash_password

db: Session = SessionLocal()

# Create Tenant
tenant = Tenant(name="Demo CA Office", domain="demo.taxflow.in")
db.add(tenant)
db.commit()
db.refresh(tenant)

# Create Admin User
admin = User(
    tenant_id=tenant.id,
    full_name="Demo Admin",
    email="admin@demo.com",
    password_hash=hash_password("admin123"),
    role="admin"
)

db.add(admin)
db.commit()

print("✅ Admin created")
print("Email: admin@demo.com")
print("Password: admin123")
