from sqlalchemy.orm import Session
from app.notifications.models import NotificationLog

def send_notification(
    db: Session,
    tenant_id: int,
    user_id: int | None,
    channel: str,
    message: str
):
    # 🔹 Dummy sender (future: WhatsApp/SMS/Email API)
    print(f"[{channel.upper()}] {message}")

    log = NotificationLog(
        tenant_id=tenant_id,
        user_id=user_id,
        channel=channel,
        message=message,
        status="sent"
    )

    db.add(log)
    db.commit()
