import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.academic_years.academic_year_schemas import (
    AcademicYearResponseSchema,
    AcademicYearTermsResponse,
    CreateAcademicYearSchema,
    UpdateAcademicYearSchema,
)
from app.services.academic_years.academic_year_service import AcademicYearService
from app.services.user_service import CurrentUser

academic_years_router = APIRouter()
academic_year_service = AcademicYearService()


@academic_years_router.post(
    "/{user_id}/create-academic-year",
    response_model=AcademicYearResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
async def create_new_academic_year(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    academic_year_data: CreateAcademicYearSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This route will create a new academic year"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will check if the dates are in range
    check_date_range = await academic_year_service.check_date_range(
        academic_year_date=academic_year_data.start_date
    )

    if not check_date_range:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Enter valid start date. You cannot go back in time",
        )

    check_end_date_range = await academic_year_service.check_date_range(
        academic_year_date=academic_year_data.end_date
    )

    if not check_end_date_range:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Enter valid end date. You cannot go back in time",
        )

    check_enrollment_start_date_range = await academic_year_service.check_date_range(
        academic_year_date=academic_year_data.enrollment_starts_at
    )

    if not check_enrollment_start_date_range:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Enter valid enrollment start date. You cannot go back in time",
        )

    check_enrollment_end_date_range = await academic_year_service.check_date_range(
        academic_year_date=academic_year_data.enrollment_ends_at
    )

    if not check_enrollment_end_date_range:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Enter valid enrollment end date. You cannot go back in time",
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
        start_date=academic_year_data.start_date, end_date=academic_year_data.end_date
    )
    if check_start_and_end_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Start date cannot be greater than the end date",
        )

    # we will check if the start date is equal to the end date
    equal_start_date_and_end_date = (
        await academic_year_service.check_if_equal_start_end_dates(
            start_date=academic_year_data.start_date,
            end_date=academic_year_data.end_date,
        )
    )

    if equal_start_date_and_end_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Start date cannot be equal to the end date",
        )

    # we will also check for the enrollment dates
    check_enrollment_date = await academic_year_service.check_enrollment_start_end_date(
        enrollment_starts_date=academic_year_data.enrollment_starts_at,
        enrollment_ends_date=academic_year_data.enrollment_ends_at,
    )
    if check_enrollment_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Enrollment start date cannot be greater than end date",
        )

    # checking if the enrollment start date and end dates are equal
    equal_enrollment_date_end_date = await academic_year_service.check_enrollment_dates(
        enrollment_start_date=academic_year_data.start_date,
        enrollment_end_date=academic_year_data.enrollment_ends_at,
    )
    if equal_enrollment_date_end_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Enrollment start date cannot be equal to the end date",
        )

    # creating the academic year
    new_academic_year = await academic_year_service.create_new_academic_year(
        current_user=current_user,
        academic_year_data=academic_year_data,
        session=session,
    )

    return new_academic_year


@academic_years_router.get(
    "/{user_id}/all-academic-years", response_model=list[AcademicYearResponseSchema]
)
async def get_all_academic_years(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will fetch all the academic years"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_years = await academic_year_service.get_all_academic_years(
        current_user=current_user, session=session
    )

    return academic_years


@academic_years_router.get(
    "/{user_id}/academic-year/{academic_year_id}",
    response_model=AcademicYearTermsResponse,
    status_code=status.HTTP_200_OK,
)
async def get_academic_year(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get a single academic year based on the ID"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_year = await academic_year_service.get_academic_year(
        academic_year_id=academic_year_id, current_user=current_user, session=session
    )

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Failed to find the academic year",
        )

    return academic_year


@academic_years_router.patch(
    "/{user_id}/update-academic-year/{academic_year_id}",
    response_model=AcademicYearResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def update_academic_year(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    academic_year_data: UpdateAcademicYearSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will update the academic year"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will check if the academic year already exists
    academic_year = await academic_year_service.get_academic_year(
        academic_year_id=academic_year_id, current_user=current_user, session=session
    )

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Failed to find the academic year",
        )

    # we will check for the academic year
    active_academic_year = await academic_year_service.check_active_academic_year(
        current_user=current_user,
        academic_year_id=academic_year_id,
        academic_year_data=academic_year_data,
        session=session,
    )

    if active_academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="An active academic year already exists (change that to another status)",
        )

    updated_academic_year = await academic_year_service.update_academic_year(
        current_user=current_user,
        academic_year_id=academic_year_id,
        academic_year_data=academic_year_data,
        session=session,
    )

    return updated_academic_year


@academic_years_router.delete(
    "/{user_id}/delete-academic-year/{academic_year_id}",
    status_code=status.HTTP_200_OK,
)
async def delete_academic_year(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will delete the acadmeic year"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will check if the academic year already exists
    academic_year = await academic_year_service.get_academic_year(
        academic_year_id=academic_year_id, current_user=current_user, session=session
    )

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Failed to find the academic year",
        )

    await academic_year_service.delete_academic_year(
        current_user=current_user,
        academic_year_id=academic_year_id,
        session=session,
    )
