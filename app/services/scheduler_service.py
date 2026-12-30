from apscheduler.schedulers.background import BackgroundScheduler
from zoneinfo import ZoneInfo

from app.database.connection import SessionLocal
from app.services.reminder_service import process_due_reminders


IST = ZoneInfo("Asia/Kolkata")

scheduler = BackgroundScheduler(
    timezone=IST
)


def run_reminder_job():
    db = SessionLocal()

    try:
        process_due_reminders(db)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def start_scheduler():
    if scheduler.running:
        return

    scheduler.add_job(
        run_reminder_job,
        trigger="interval",
        minutes=5,
        id="document_reminder_job",
        replace_existing=True,
        max_instances=1
    )

    scheduler.start()


def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown(wait=False)
