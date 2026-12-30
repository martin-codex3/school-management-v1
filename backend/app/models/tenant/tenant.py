import secrets
import uuid
from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.academic_terms.academic_term import AcademicTerm
    from app.models.academic_years.academic_years import AcademicYear
    from app.models.calendar_events.calendar_event import CalendarEvent
    from app.models.departments.department_model import Department
    from app.models.educational_levels.educational_level import EducationalLevel
    from app.models.grade_levels.grade_level import GradeLevel
    from app.models.tenant_user.tenant_user import TenantUser

DEFAULT_PROFILE_IMAGE = "/uploads/birds.jpg"


class Tenant(Base):
    __tablename__ = "tenants"
    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )
    school_name: Mapped[str] = mapped_column(String(255), unique=True)
    school_type: Mapped[str] = mapped_column(String(255), index=True)
    school_email: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    school_phone: Mapped[str] = mapped_column(String(30))
    address: Mapped[str] = mapped_column(String(255), index=True)
    city: Mapped[str] = mapped_column(String(255))
    country: Mapped[str] = mapped_column(String(100))
    website_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    registration_number: Mapped[str | None] = mapped_column(String(30), nullable=True)
    school_code: Mapped[str | None] = mapped_column(
        String(50), nullable=True, default=f"SCH-{secrets.token_hex(5)}"
    )

    # additional fields
    display_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    secondary_email: Mapped[str | None] = mapped_column(
        String(255), nullable=True, unique=True
    )
    ownership_type: Mapped[str | None] = mapped_column(String(255), nullable=True)
    official_contact_person: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )
    contact_person_email: Mapped[str | None] = mapped_column(
        String(255), nullable=True, unique=True
    )
    contact_person_phone: Mapped[str | None] = mapped_column(String(255), nullable=True)
    district: Mapped[str | None] = mapped_column(String(255), nullable=True)
    region: Mapped[str | None] = mapped_column(String(255), nullable=True)
    postal_code: Mapped[str | None] = mapped_column(String(255), nullable=True)

    description: Mapped[str | None] = mapped_column(String(255), nullable=True)

    is_deleted: Mapped[bool | None] = mapped_column(default=False)
    status: Mapped[str | None] = mapped_column(default="active", nullable=True)
    profile_image_name: Mapped[str | None] = mapped_column(String(255), nullable=True)

    application_users: Mapped[list[TenantUser]] = relationship(
        back_populates="tenant", lazy="selectin"
    )

    # for the academic years
    academic_years: Mapped[list[AcademicYear]] = relationship(back_populates="tenant")
    # for the academic terms
    academic_terms: Mapped[list[AcademicTerm]] = relationship(back_populates="tenant")
    # for the departments
    departments: Mapped[list[Department]] = relationship(back_populates="tenant")
    educational_levels: Mapped[list[EducationalLevel]] = relationship(
        back_populates="tenant"
    )
    grade_levels: Mapped[list[GradeLevel]] = relationship(back_populates="tenant")
    calendar_events: Mapped[list[CalendarEvent]] = relationship(back_populates="tenant")

    @property
    def profile_image_path(self):
        if not self.profile_image_name:
            return DEFAULT_PROFILE_IMAGE
        else:
            return f"/uploads/logos/{self.profile_image_name}"
