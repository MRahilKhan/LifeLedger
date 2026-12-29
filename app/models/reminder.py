from sqlalchemy import (
    BigInteger,
    String,
    DateTime,
    Identity,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import mapped_column

from app.database.connection import Base


class Reminder(Base):
    __tablename__ = "reminders"

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'sent', 'cancelled')",
            name="reminders_status_check"
        ),
    )

    id = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    item_id = mapped_column(
        BigInteger,
        ForeignKey("items.id", ondelete="CASCADE"),
        nullable=False
    )

    reminder_date = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    status = mapped_column(
        String(20),
        nullable=False,
        server_default="pending"
    )

    created_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )
