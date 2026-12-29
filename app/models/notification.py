from sqlalchemy import (
    BigInteger,
    Text,
    Boolean,
    DateTime,
    Identity,
    ForeignKey,
    ForeignKeyConstraint,
    func
)
from sqlalchemy.orm import mapped_column

from app.database.connection import Base


class Notification(Base):
    __tablename__ = "notifications"

    __table_args__ = (
        ForeignKeyConstraint(
            ["user_id", "item_id"],
            ["items.user_id", "items.id"],
            ondelete="SET NULL (item_id)"
        ),
    )

    id = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    user_id = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    item_id = mapped_column(
        BigInteger,
        nullable=True
    )

    message = mapped_column(
        Text,
        nullable=False
    )

    is_read = mapped_column(
        Boolean,
        nullable=False,
        server_default="false"
    )

    created_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )
