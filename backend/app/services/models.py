from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    is_active = Column(Boolean, default=True)


class ClientServiceStatus(Base):
    __tablename__ = "client_service_status"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, nullable=False)
    client_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    service_id = Column(Integer, ForeignKey("services.id"), nullable=False)

    month = Column(String, nullable=False)  # e.g. 2024-12
    status = Column(
        String,
        default="pending"
    )  # pending, enabled, in_progress, sent_to_ca, completed

    assigned_staff_id = Column(Integer, nullable=True)
    created_at = Column(Date, server_default=func.current_date())
