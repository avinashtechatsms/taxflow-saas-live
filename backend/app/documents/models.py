from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class ServiceDocument(Base):
    __tablename__ = "service_documents"

    id = Column(Integer, primary_key=True, index=True)
    status_id = Column(Integer, ForeignKey("client_service_status.id"))
    file_path = Column(String, nullable=False)
    uploaded_by = Column(Integer, nullable=False)  # user_id
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
