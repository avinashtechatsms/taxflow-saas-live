from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.superadmin.models import SuperAdmin
from app.auth.security import hash_password

db: Session = SessionLocal()

sa = SuperAdmin(
    email="superadmin@platform.com",
    password_hash=hash_password("Super@123")
)

db.add(sa)
db.commit()

print("✅ Super Admin Created")
print("Email: superadmin@platform.com")
print("Password: Super@123")
