import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.models.educational_levels.educational_level import EducationalLevel
from app.schemas.educational_levels.educational_level import EducationalLevelResponse
from app.services.educational_levels.educational_levels_service import (
    CreateEducationalLevel,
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
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the educational levels"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    educational_levels = await education_level_service.get_all_educational_levels(
        current_user=current_user, session=session
    )

    return educational_levels


@education_level_router.post(
    "/{user_id}/create-educational-level",
    response_model=EducationalLevelResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_educational_level(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    educational_level_data: CreateEducationalLevel,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will create a new educational level"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    educational_level = await education_level_service.check_educational_level_exists(
        current_user=current_user, name=educational_level_data.name, session=session
    )

    if educational_level:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Educational level with that name already exists",
        )

    new_educational_level = await education_level_service.create_new_educational_level(
        current_user=current_user,
        educational_level_data=educational_level_data,
        session=session,
    )

    return new_educational_level
