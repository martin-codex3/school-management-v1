import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, String, Time, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.academic_years.academic_years import AcademicYear
    from app.models.tenant.tenant import Tenant


class CalendarEvent(Base):
    __tablename__ = "calendar_events"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    event_type: Mapped[str] = mapped_column(String(255), nullable=False)
    start_date: Mapped[Date] = mapped_column(Date, nullable=False)
    end_date: Mapped[Date] = mapped_column(Date, nullable=False)
    selected_date: Mapped[Date] = mapped_column(Date, nullable=False)
    starting_time: Mapped[Time] = mapped_column(Time, nullable=False)
    ending_time: Mapped[Time] = mapped_column(Time, nullable=False)
    audience: Mapped[str] = mapped_column(String(255), nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(String(255), nullable=False, default="draft")
    created_date: Mapped[Date] = mapped_column(Date, server_default=func.now())
    updated_date: Mapped[Date] = mapped_column(
        Date, server_default=func.now(), onupdate=func.now()
    )
    academic_year_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("academic_years.id"))
    academic_year: Mapped[AcademicYear] = relationship(back_populates="calendar_events")
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"))
    tenant: Mapped[Tenant] = relationship(
        back_populates="calendar_events", lazy="selectin"
    )
