from typing import Dict, List

from models.notifications import Notification


class NotificationService:

    def __init__(self):
        self.notifications: Dict[int, Notification] = {}

    # Add a notification
    def add_notification(self, notification: Notification) -> None:
        if notification.id in self.notifications:
            raise ValueError("Notification already exists.")

        self.notifications[notification.id] = notification

    # Get a notification
    def get_notification(self, notification_id: int) -> Notification:
        if notification_id not in self.notifications:
            raise ValueError("Notification not found.")

        return self.notifications[notification_id]

    # Get all notifications
    def get_all_notifications(self) -> List[Notification]:
        return list(self.notifications.values())

    # Get notifications for a user
    def get_user_notifications(self, user_id: int) -> List[Notification]:
        result = []

        for notification in self.notifications.values():
            if notification.user_id == user_id:
                result.append(notification)

        return result

    # Mark a notification as read
    def mark_as_read(self, notification_id: int) -> None:
        notification = self.get_notification(notification_id)
        notification.mark_as_read()

    # Get unread notifications
    def get_unread_notifications(self, user_id: int) -> List[Notification]:
        result = []

        for notification in self.notifications.values():
            if notification.user_id == user_id and not notification.is_read:
                result.append(notification)

        return result