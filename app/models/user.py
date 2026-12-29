from sqlalchemy import BigInteger, String, Text, DateTime, Identity, func
from sqlalchemy.orm import mapped_column

from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    full_name = mapped_column(
        String(100),
        nullable=False
    )

    email = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    password_hash = mapped_column(
        Text,
        nullable=False
    )

    created_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )

    updated_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.current_timestamp()
    )
