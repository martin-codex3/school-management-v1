import uuid
from datetime import UTC, datetime
from secrets import token_hex
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.branches.branch import Branch
    from app.models.tenant.tenant import Tenant


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=lambda: uuid.uuid4)
    department_name: Mapped[str] = mapped_column(String(255), unique=True)
    department_code: Mapped[str] = mapped_column(
        String(255), default=lambda: token_hex(10)
    )
    department_type: Mapped[str] = mapped_column(String(255))
    department_description: Mapped[str] = mapped_column(String(255))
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

    branch_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("branches.id"))
    branch: Mapped[Branch] = relationship(back_populates="departments", lazy="selectin")

    # for the tenant
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"))
    tenant: Mapped[Tenant] = relationship(back_populates="tenants", lazy="selectin")
