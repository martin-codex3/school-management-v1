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
    CreateAcademicYearSchema,
)
from app.services.academic_years.academic_year_service import AcademicYearService
from app.services.user_service import CurrentUser

academic_years_router = APIRouter()
academic_year_service = AcademicYearService()


@academic_years_router.post(
    "/{user_id}/create-academic-year", response_model=AcademicYearResponseSchema
)
async def create_new_academic_year(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    academic_year_data: CreateAcademicYearSchema,
    session: Annotated[AsyncSession, app_session],
):
    """This route will create a new academic year"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_year_exists = await academic_year_service.check_if_academic_year_exists(
        current_user=current_user,
        academic_year_name=academic_year_data.name,
        session=session,
    )

    if academic_year_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Academic year with name already exists",
        )

    # we will check if the start date is not greater than the end date
    check_start_and_end_date = await academic_year_service.check_start_and_end_dates(
        start_date=academic_year_data.start_date
    )
    if check_start_and_end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be greater than the end date",
        )

    # we will check if the start date is equal to the end date
    equal_start_date_and_end_date = (
        await academic_year_service.check_if_equal_start_end_dates(
            start_date=academic_year_data.start_date,
            end_date=academic_year_data.end_date,
        )
    )
