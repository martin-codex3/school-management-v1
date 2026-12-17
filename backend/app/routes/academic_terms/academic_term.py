import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import selectinload

from app.config.database.app_database import app_session
from app.models.academic_terms.academic_term import AcademicTerm
from app.models.academic_years.academic_years import AcademicYear
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.academic_terms.academic_term_schemas import (
    AcademicTermResponseSchema,
    CreateAcademicTermSchema,
    UpdateAcademicTermSchema,
)
from app.services.academic_terms.academic_term_services import AcademicTermService
from app.services.user_service import CurrentUser

academic_terms_router = APIRouter()
academic_terms_service = AcademicTermService()


@academic_terms_router.post(
    "/{user_id}/create-academic-term/{academic_year_id}",
    response_model=AcademicTermResponseSchema,
)
async def create_academic_term(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    academic_term_data: CreateAcademicTermSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will create the new academic term"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Un Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will check if the academic term exists
    academic_term_exists = await academic_terms_service.check_academic_term_exists(
        current_user=current_user,
        acadmeic_term_name=academic_term_data.name,
        session=session,
    )

    if academic_term_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Academic term already exists",
        )

    # we will check if the dates are not backwards
    check_start_date_validity = await academic_terms_service.check_date_validity(
        academic_term_date=academic_term_data.start_date
    )

    if check_start_date_validity:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Enter valid date ranges",
        )

    check_end_date_validity = await academic_terms_service.check_date_validity(
        academic_term_date=academic_term_data.end_date
    )

    if check_end_date_validity:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Enter valid date ranges",
        )

    # we will check the start date and end date
    check_start_date_and_end_date = (
        await academic_terms_service.check_start_and_end_date(
            start_date=academic_term_data.start_date,
            end_date=academic_term_data.end_date,
        )
    )

    if check_start_date_and_end_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Academic term start date cannot be greater than end date",
        )

    # we will check if the start date and end date are equal
    check_if_start_date_and_end_date_are_equal = (
        await academic_terms_service.check_start_date_end_date_range(
            start_date=academic_term_data.start_date,
            end_date=academic_term_data.end_date,
        )
    )

    if check_if_start_date_and_end_date_are_equal:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Academic term start date cannot be greater than end date",
        )

    if check_if_start_date_and_end_date_are_equal:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Start date and End date cannot be the same",
        )

    # we will create the academic_term here
    new_academic_term = await academic_terms_service.create_new_academic_term(
        current_user=current_user,
        academic_year_id=academic_year_id,
        academic_term_data=academic_term_data,
        session=session,
    )

    return new_academic_term
