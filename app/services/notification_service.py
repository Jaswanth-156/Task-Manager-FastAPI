from sqlalchemy.orm import Session
from app.models import Notification

def create_notification(
        db: Session,
        user_id: int,
        title: str,
        message:str
):
    print("Notification function called")
    notification = Notification(
        user_id = user_id,
        title = title,
        message=message
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)

    print("Notification saved:", notification.id)

    return notification