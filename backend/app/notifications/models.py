from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class NotificationLog(Base):
    __tablename__ = "notification_logs"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, nullable=False)
    user_id = Column(Integer, nullable=True)  # client / staff / ca
    channel = Column(String, nullable=False)  # whatsapp / sms / email
    message = Column(String, nullable=False)
    status = Column(String, default="sent")  # sent / failed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
