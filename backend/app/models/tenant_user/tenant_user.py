import uuid
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.academic_years.academic_years import AcademicYear
    from app.models.application_user.application_user import ApplicationUser
    from app.models.tenant.tenant import Tenant
    from app.models.user_roles.user_role import UserRole


class TenantUser(Base):
    __tablename__ = "tenant_users"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4())
    application_user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("tenants.id"), nullable=False
    )

    created_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    updated_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    application_user: Mapped[ApplicationUser] = relationship(back_populates="tenants")
    tenant: Mapped[Tenant] = relationship(
        back_populates="application_users", lazy="selectin"
    )
    # for the roles here
    roles: Mapped[list[UserRole]] = relationship(
        back_populates="tenant_user", lazy="select"
    )
    # for the academic years
    academic_years: Mapped[list[AcademicYear]] = relationship(
        back_populates="tenant_user", lazy="selectin"
    )
