import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.models.academic_years.academic_years import AcademicYear
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.academic_years.academic_year_schemas import (
    AcademicYearResponseSchema,
    CreateAcademicYearSchema,
)
from app.services.user_service import CurrentUser

academic_years_router = APIRouter()


@academic_years_router.get(
    "/{user_id}",
    status_code=status.HTTP_200_OK,
    response_model=list[AcademicYearResponseSchema],
)
async def get_all_academic_years(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get the tenant academic years"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will fetch all the academic years based on the tenant
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found",
        )

    statement = await session.execute(
        select(AcademicYear).where(AcademicYear.tenant_id == tenant.id)
    )

    academic_years = statement.scalars().all()

    return academic_years


@academic_years_router.post("/{user_id}")
async def create_academic_year(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
    academic_year_data: CreateAcademicYearSchema,
):
    """This will create a new academic year"""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will create an academic branch to the specific tenant here
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found",
        )
