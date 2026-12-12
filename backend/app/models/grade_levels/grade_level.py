import uuid
from datetime import UTC, datetime
from secrets import token_hex
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.educational_levels.educational_level import EducationalLevel
    from app.models.tenant.tenant import Tenant


class GradeLevel(Base):
    __tablename__ = "grade_levels"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )
    name: Mapped[str] = mapped_column(String(200), index=True, unique=True)
    code: Mapped[str] = mapped_column(
        String(100), default=lambda: f"GRADE-LV-{token_hex(5)}"
    )
    sequence: Mapped[int] = mapped_column(autoincrement=True, unique=True, default=1)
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
    tenant: Mapped[Tenant] = relationship(back_populates="grade_levels")

    # for the education levels
    educational_levels_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("educational_levels.id")
    )
    education_level: Mapped[EducationalLevel] = relationship(
        back_populates="grade_levels", lazy="selectin"
    )
