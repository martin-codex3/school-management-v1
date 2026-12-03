import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.academic_terms.academic_term_schemas import (
    AcademicTermResponseSchema,
    CreateAcademicTermSchema,
)
from app.services.user_service import CurrentUser

academic_terms_router = APIRouter()


@academic_terms_router.get("/{user_id}")
async def get_all_academic_terms(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the academic terms"""
