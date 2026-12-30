import uuid
from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Date, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.academic_terms.academic_term import AcademicTerm
    from app.models.calendar_events.calendar_event import CalendarEvent
    from app.models.tenant.tenant import Tenant


class AcademicYear(Base):
    __tablename__ = "academic_years"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )
    name: Mapped[str] = mapped_column(String(255), index=True)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)
    enrollment_starts_at: Mapped[date] = mapped_column(Date, nullable=False)
    enrollment_ends_at: Mapped[date] = mapped_column(Date, nullable=False)
    description: Mapped[str] = mapped_column(String(255), index=True)
    status: Mapped[str | None] = mapped_column(
        String(100), default="draft", nullable=True
    )
    created_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"))
    tenant: Mapped[Tenant] = relationship(back_populates="academic_years")
    # for the academic terms
    academic_terms: Mapped[list[AcademicTerm]] = relationship(
        back_populates="academic_year", lazy="selectin"
    )
    calendar_events: Mapped[list[CalendarEvent]] = relationship(
        back_populates="academic_year", lazy="selectin"
    )
