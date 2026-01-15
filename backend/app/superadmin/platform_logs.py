from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class PlatformLog(Base):
    __tablename__ = "platform_logs"

    id = Column(Integer, primary_key=True, index=True)
    actor_role = Column(String)          # superadmin / admin
    actor_id = Column(Integer)
    action = Column(String)              # create_tenant, toggle_module, login
    message = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
