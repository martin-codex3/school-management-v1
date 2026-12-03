import uuid
from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.models.academic_terms.academic_term import AcademicTerm
from app.models.academic_years.academic_years import AcademicYear
from app.schemas.academic_terms.academic_term_schemas import (
    AcademicTermResponseSchema,
    CreateAcademicTermSchema,
)
from app.services.user_service import CurrentUser

academic_terms_router = APIRouter()


@academic_terms_router.post(
    "/{user_id}/academic-term/{academic_year_id}", status_code=status.HTTP_201_CREATED
)
async def crate_academic_term(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    academic_term_data: CreateAcademicTermSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the academic terms"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticate",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will get current tenant based on the logged in user
    statement = await session.execute(
        select(AcademicYear).where(AcademicYear.id == academic_year_id)
    )

    academic_year = statement.scalars().first()

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="That academic year is unavailable",
        )

    # we will transform the payload here
    academic_term_dict = academic_term_data.model_dump()
    new_academic_term = AcademicTerm(**academic_term_dict)
    # we will assign the tenant_id and the dates here
    session.add(new_academic_term)
    await session.commit()
    await session.refresh(new_academic_term)
    return new_academic_term
