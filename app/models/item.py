from sqlalchemy import (
    BigInteger,
    String,
    Text,
    Date,
    DateTime,
    Identity,
    ForeignKey,
    ForeignKeyConstraint,
    UniqueConstraint,
    CheckConstraint,
    func
)
from sqlalchemy.orm import mapped_column

from app.database.connection import Base


class Item(Base):
    __tablename__ = "items"

    __table_args__ = (
        ForeignKeyConstraint(
            ["user_id", "category_id"],
            ["categories.user_id", "categories.id"],
            ondelete="SET NULL (category_id)"
        ),
        UniqueConstraint("user_id", "id"),
        CheckConstraint(
            "expiry_date IS NULL OR issue_date IS NULL "
            "OR expiry_date > issue_date",
            name="items_expiry_date_check"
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

    category_id = mapped_column(
        BigInteger,
        nullable=True
    )

    name = mapped_column(
        String(150),
        nullable=False
    )

    issuer = mapped_column(String(150), nullable=True)

    issue_date = mapped_column(Date, nullable=True)

    expiry_date = mapped_column(Date, nullable=True)

    notes = mapped_column(Text, nullable=True)

    created_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )

    updated_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )
