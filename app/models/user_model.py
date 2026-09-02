from datetime import datetime
import uuid
from uuid import UUID, uuid4
from sqlalchemy import String, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.config.db import Base


class UserSchema(Base):
    __tablename__ = "users"  # Fixed typo: double underscore on both sides

    # Using Mapped[] paired with mapped_column()
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String, index=True)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True, index=True)
    password: Mapped[str] = mapped_column(String, nullable=False, index=True)
    is_activate: Mapped[bool] = mapped_column(
        Boolean, default=False
    )  # Normalized to snake_case
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
