from sqlalchemy import (
    BigInteger,
    String,
    Text,
    DateTime,
    Identity,
    ForeignKey,
    UniqueConstraint,
    func
)
from sqlalchemy.orm import mapped_column

from app.database.connection import Base


class Category(Base):
    __tablename__ = "categories"

    __table_args__ = (
        UniqueConstraint("user_id", "name"),
        UniqueConstraint("user_id", "id"),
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

    name = mapped_column(
        String(80),
        nullable=False
    )

    description = mapped_column(
        Text,
        nullable=True
    )

    created_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )
