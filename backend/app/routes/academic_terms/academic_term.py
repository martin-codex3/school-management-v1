import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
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

    # we will check if the academic year is passed here
    if not academic_year_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No academic year selected (Select an academic year first)",
        )

    # we will check if the academic term exists
    academic_term_exists = await academic_terms_service.check_academic_term_exists(
        current_user=current_user,
        academic_term_data=academic_term_data,
        academic_year_id=academic_year_id,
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

    if not check_start_date_validity:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Enter valid date ranges (start date cannot go back in time)",
        )

    check_end_date_validity = await academic_terms_service.check_date_validity(
        academic_term_date=academic_term_data.end_date
    )

    if not check_end_date_validity:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Enter valid date ranges (end date cannot go back in time)",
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
            detail="Academic term start date and end date cannot be equal",
        )

    # we will create the academic_term here
    new_academic_term = await academic_terms_service.create_new_academic_term(
        current_user=current_user,
        academic_year_id=academic_year_id,
        academic_term_data=academic_term_data,
        session=session,
    )

    return new_academic_term


@academic_terms_router.get(
    "/{user_id}/academic-term/{academic_term_id}",
    response_model=AcademicTermResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def get_academic_term(
    user_id: uuid.UUID,
    academic_term_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get the academic term details"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Un Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_term = await academic_terms_service.get_academic_term_details(
        academic_term_id=academic_term_id, current_user=current_user, session=session
    )

    if not academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic term not found",
        )

    return academic_term


@academic_terms_router.patch(
    "/{user_id}/update-academic-term/{academic_term_id}",
    response_model=AcademicTermResponseSchema,
)
async def update_academic_term(
    user_id: uuid.UUID,
    academic_term_id: uuid.UUID,
    current_user: CurrentUser,
    academic_term_data: UpdateAcademicTermSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will update the academic term"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Un Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_term = await academic_terms_service.get_academic_term_details(
        academic_term_id=academic_term_id, current_user=current_user, session=session
    )

    if not academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic term with that id not found",
        )

    # we will check the active active academic terms
    active_academic_term = await academic_terms_service.active_academic_term(
        academic_term_data=academic_term_data,
        academic_term_id=academic_term_id,
        current_user=current_user,
        session=session,
    )

    if active_academic_term:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Active academic term already exists (Change the active term to another status)",
        )

    updated_academic_term = await academic_terms_service.update_academic_term(
        academic_term_id=academic_term_id,
        academic_term_data=academic_term_data,
        current_user=current_user,
        session=session,
    )

    return updated_academic_term


@academic_terms_router.delete("/{user_id}/delete-academic-term/{academic_term_id}")
async def delete_academic_term(
    user_id: uuid.UUID,
    academic_term_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will delete the academic term"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Un Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_term = await academic_terms_service.get_academic_term_details(
        academic_term_id=academic_term_id, current_user=current_user, session=session
    )

    if not academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic term with that id not found",
        )

    await academic_terms_service.delete_academic_term(
        current_user=current_user, academic_term_id=academic_term_id, session=session
    )


@academic_terms_router.get(
    "/{user_id}/all-academic-terms", response_model=list[AcademicTermResponseSchema]
)
async def get_all_academic_terms(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    sesssion: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the academic yers"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Un Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    academic_years = await academic_terms_service.all_academic_terms(
        current_user=current_user, session=sesssion
    )

    return academic_years
