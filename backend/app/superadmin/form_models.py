from sqlalchemy import Column, Integer, String, Boolean, JSON, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class FormDefinition(Base):
    __tablename__ = "form_definitions"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, nullable=True)  # null = global
    form_name = Column(String, nullable=False)  # client / staff / service
    fields = Column(JSON, nullable=False)       # list of fields json
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
