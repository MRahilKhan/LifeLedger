from datetime import datetime

from pydantic import BaseModel, ConfigDict


class NotificationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    item_id: int | None
    message: str
    is_read: bool
    created_at: datetime | None


class UnreadNotificationCountResponse(BaseModel):
    unread_count: int
