import logging
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy.orm import Session

from app.models.item import Item
from app.models.reminder import Reminder
from app.models.user import User
from app.models.notification import Notification
from app.services.email_service import send_reminder_email


IST = ZoneInfo("Asia/Kolkata")

logger = logging.getLogger(__name__)


def generate_document_reminders(
    db: Session,
    item: Item
) -> None:
    if item.expiry_date is None:
        return

    today = datetime.now(IST).date()
    reminder_days = [30, 7, 1]

    reminders = []

    for days_before in reminder_days:
        reminder_date = item.expiry_date - timedelta(
            days=days_before
        )

        if reminder_date < today:
            continue

        scheduled_datetime = datetime.combine(
            reminder_date,
            time(hour=9, minute=0),
            tzinfo=IST
        )

        if scheduled_datetime <= datetime.now(IST):
            continue

        reminder = Reminder(
            item_id=item.id,
            reminder_date=scheduled_datetime,
            status="pending"
        )

        reminders.append(reminder)

    if reminders:
        db.add_all(reminders)


def reschedule_document_reminders(
    db: Session,
    item: Item
) -> None:
    pending_reminders = db.query(Reminder).filter(
        Reminder.item_id == item.id,
        Reminder.status == "pending"
    ).all()

    for reminder in pending_reminders:
        reminder.status = "cancelled"

    generate_document_reminders(db, item)


def process_due_reminders(
    db: Session
) -> None:
    current_time = datetime.now(IST)

    due_reminders = (
        db.query(Reminder, Item, User)
        .join(Item, Reminder.item_id == Item.id)
        .join(User, Item.user_id == User.id)
        .filter(
            Reminder.status == "pending",
            Reminder.reminder_date <= current_time
        )
        .all()
    )

    for reminder, item, user in due_reminders:
        subject = f"Expiry Reminder: {item.name}"

        body = (
            f"Hello {user.full_name},\n\n"
            f"This is a reminder that your document "
            f"'{item.name}' is approaching its expiry date.\n\n"
            f"Expiry Date: {item.expiry_date}\n\n"
            f"Please take the necessary action.\n\n"
            f"Regards,\nLifeLedger"
        )

        try:
            send_reminder_email(
                to_email=user.email,
                subject=subject,
                body=body
            )

        except Exception:
            logger.exception(
                "Failed to send reminder email for reminder ID %s",
                reminder.id
            )
            continue

        notification = Notification(
            user_id=user.id,
            item_id=item.id,
            message=(
                f"Your document '{item.name}' "
                f"is approaching its expiry date."
            ),
            is_read=False
        )

        db.add(notification)
        reminder.status = "sent"

    db.commit()
