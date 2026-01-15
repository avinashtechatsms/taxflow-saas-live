from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class ExternalCALog(Base):
    __tablename__ = "external_ca_logs"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, nullable=False)
    client_id = Column(Integer, nullable=False)
    status_id = Column(Integer, nullable=False)
    action = Column(String, nullable=False)  # sent_to_ca, filed_received
    remark = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
