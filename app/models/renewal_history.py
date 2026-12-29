from sqlalchemy import (
    BigInteger,
    Text,
    Date,
    DateTime,
    Identity,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import mapped_column

from app.database.connection import Base


class RenewalHistory(Base):
    __tablename__ = "renewal_history"

    __table_args__ = (
        CheckConstraint(
            "old_expiry_date IS NULL OR new_expiry_date > old_expiry_date",
            name="renewal_expiry_check"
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

    old_expiry_date = mapped_column(
        Date,
        nullable=True
    )

    new_expiry_date = mapped_column(
        Date,
        nullable=False
    )

    renewal_date = mapped_column(
        Date,
        nullable=False,
        server_default=func.current_date()
    )

    notes = mapped_column(
        Text,
        nullable=True
    )

    created_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )
