
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class NotificationType(Enum):
    LOW_STOCK = "LOW_STOCK"
    PURCHASE_RECEIVED = "PURCHASE_RECEIVED"
    RESERVATION = "RESERVATION"
    STOCK_MOVEMENT = "STOCK_MOVEMENT"


@dataclass
class Notification:
    id: int
    user_id: int
    message: str
    notification_type: NotificationType
    created_at: datetime = field(default_factory=datetime.now)
    is_read: bool = False

    def mark_as_read(self) -> None:
        self.is_read = True

    def send(self) -> str:
        return self.message
