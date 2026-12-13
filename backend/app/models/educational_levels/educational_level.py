import uuid
from datetime import UTC, datetime
from secrets import token_hex
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, Sequence, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.grade_levels.grade_level import GradeLevel
    from app.models.tenant.tenant import Tenant


class EducationalLevel(Base):
    __tablename__ = "educational_levels"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )
    name: Mapped[str] = mapped_column(String(100), unique=True)
    code: Mapped[str] = mapped_column(
        String(100), default=lambda: f"EDU-LV-{token_hex(5)}"
    )
    sequence: Mapped[int] = mapped_column(
        Integer, unique=True, nullable=False, default=1
    )
    category: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(100), default="active")
    created_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        server_default=func.now(),
    )
    updated_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # for the tenant
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"))
    tenant: Mapped[Tenant] = relationship(back_populates="educational_levels")

    # for the grade levels
    grade_levels: Mapped[list[GradeLevel]] = relationship(
        back_populates="education_level", lazy="selectin"
    )
