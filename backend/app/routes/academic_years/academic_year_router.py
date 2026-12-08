import uuid
from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import selectinload

from app.config.database.app_database import app_session
from app.models.academic_years.academic_years import AcademicYear
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.academic_years.academic_year_schemas import (
    AcademicYearResponseSchema,
    AcademicYearTermsResponse,
    CreateAcademicYearSchema,
    UpdateAcademicYearSchema,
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


# for creating a new academic year
@academic_years_router.post(
    "/{user_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=AcademicYearResponseSchema,
)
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

    # we will check if the passed dates are in range
    if academic_year_data.start_date > academic_year_data.end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be greater than the end date",
        )

    # we will check if the start date is less than the current date
    if academic_year_data.start_date == academic_year_data.end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Enter dates with a valid duration",
        )

    statement = await session.execute(
        select(AcademicYear).where(AcademicYear.name == academic_year_data.name)
    )

    academic_year = statement.scalars().first()

    if academic_year is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Academic year with that name already created",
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

    academic_year_data_dict = academic_year_data.model_dump()

    new_academic_year = AcademicYear(**academic_year_data_dict)
    new_academic_year.tenant = tenant
    new_academic_year.created_date = datetime.now(UTC)

    session.add(new_academic_year)
    await session.commit()
    await session.refresh(new_academic_year)
    return new_academic_year


# we will attempt to get a single academic year
@academic_years_router.get(
    "/{user_id}/academic-year/{academic_year_id}",
    status_code=status.HTTP_200_OK,
    response_model=AcademicYearTermsResponse,
)
async def get_single_academic_year(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get a single academic year"""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Academic year not found",
        )

    # we will attempt to get all the academic terms associated with the academic year
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tenant not found"
        )

    statement = await session.execute(
        select(AcademicYear)
        .options(selectinload(AcademicYear.academic_terms))
        .where(AcademicYear.tenant_id == tenant.id, AcademicYear.id == academic_year_id)
    )

    academic_year = statement.scalars().first()

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Academic year not found"
        )

    return academic_year


# for updating the academic year
@academic_years_router.patch("/{user_id}/update-academic_year/{academic_year_id}")
async def update_acadmic_year(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    academic_year_data: UpdateAcademicYearSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will be used to update the academic years."""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Get the tenant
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

    # Get the academic year being updated
    statement = await session.execute(
        select(AcademicYear)
        .options(selectinload(AcademicYear.academic_terms))
        .where(
            AcademicYear.tenant_id == tenant.id,
            AcademicYear.id == academic_year_id,
        )
    )

    academic_year = statement.scalars().first()

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic year not found",
        )

    # Get the requested update fields
    academic_year_data_dict = academic_year_data.model_dump(exclude_unset=True)

    # Only check when assigning the active status
    if academic_year_data_dict.get("status") == "active":
        statement = await session.execute(
            select(AcademicYear.id)
            .where(
                AcademicYear.status == "active",
                AcademicYear.tenant_id == tenant.id,
                AcademicYear.id != academic_year_id,
            )
            .limit(1)
        )

        active_academic_year = statement.scalar_one_or_none()

        if active_academic_year is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="An active academic year already exists for this school.",
            )

    # Apply updates
    for key, value in academic_year_data_dict.items():
        setattr(academic_year, key, value)

    await session.commit()
    await session.refresh(academic_year)

    return academic_year
