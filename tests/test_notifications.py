from models.notifications import Notification, NotificationType
from services.notification_service import NotificationService


def test_notification():

    notification = Notification(
        id=1,
        user_id=1,
        message="Low stock alert",
        notification_type=NotificationType.LOW_STOCK
    )

    assert notification.send() == "Low stock alert"
    assert notification.is_read is False

    notification.mark_as_read()

    assert notification.is_read is True


def test_notification_service():

    service = NotificationService()

    notification1 = Notification(
        1, 1, "Low stock", NotificationType.LOW_STOCK
    )

    notification2 = Notification(
        2, 1, "Purchase received", NotificationType.PURCHASE_RECEIVED
    )

    notification3 = Notification(
        3, 2, "Reservation alert", NotificationType.RESERVATION
    )

    service.add_notification(notification1)
    service.add_notification(notification2)
    service.add_notification(notification3)

    assert service.get_notification(1) == notification1
    assert len(service.get_all_notifications()) == 3
    assert len(service.get_user_notifications(1)) == 2
    assert len(service.get_unread_notifications(1)) == 2

    service.mark_as_read(1)

    assert len(service.get_unread_notifications(1)) == 1


def test_notification_errors():

    service = NotificationService()

    notification = Notification(
        1, 1, "Low stock", NotificationType.LOW_STOCK
    )

    service.add_notification(notification)

    try:
        service.add_notification(notification)
        assert False
    except ValueError:
        assert True

    try:
        service.get_notification(99)
        assert False
    except ValueError:
        assert True