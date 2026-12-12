import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.models.educational_levels.educational_level import EducationalLevel
from app.schemas.educational_levels.educational_level import EducationalLevelResponse
from app.services.educational_levels.educational_levels_service import (
    EducationalLevelService,
)
from app.services.user_service import CurrentUser

education_level_router = APIRouter()
education_level_service = EducationalLevelService()


@education_level_router.get(
    "/{user_id}",
    response_model=list[EducationalLevelResponse],
    status_code=status.HTTP_200_OK,
)
async def get_all_educational_levels(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends()],
):
    """This will get all the educational levels"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
