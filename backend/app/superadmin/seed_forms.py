from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.superadmin.form_models import FormDefinition

db: Session = SessionLocal()

client_fields = [
    {"name": "full_name", "label": "Full Name", "type": "text", "required": True},
    {"name": "email", "label": "Email", "type": "email", "required": True},
    {"name": "mobile", "label": "Mobile", "type": "text", "required": True},
    {"name": "pan", "label": "PAN Number", "type": "text", "required": True},
]

staff_fields = [
    {"name": "full_name", "label": "Full Name", "type": "text", "required": True},
    {"name": "email", "label": "Email", "type": "email", "required": True},
]

db.add(FormDefinition(form_name="client", tenant_id=None, fields=client_fields))
db.add(FormDefinition(form_name="staff", tenant_id=None, fields=staff_fields))
db.commit()

print("✅ Default forms seeded")
