import uuid
from datetime import UTC, datetime
from secrets import token_hex

from sqlalchemy import DateTime, String, func, select
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base


class EducationalLevel(Base):
    __tablename__ = "educational_levels"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )
    name: Mapped[str] = mapped_column(String(100), unique=True)
    code: Mapped[str] = mapped_column(default=lambda: f"EDU-LV-{token_hex(5)}")
    sequence: Mapped[int] = mapped_column(autoincrement=True, unique=True)
    category: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(100), default="active")
