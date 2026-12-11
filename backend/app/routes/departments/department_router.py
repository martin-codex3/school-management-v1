import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.departments.department_schemas import (
    CreateDepartmentSchema,
    DepartmentResponseSchema,
    UpdateDepartmentSchema,
)
from app.services.departments.department_services import DepartmentService
from app.services.user_service import CurrentUser

department_router = APIRouter()
department_service = DepartmentService()


@department_router.post(
    "/{user_ud}/create-department",
    response_model=DepartmentResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def create_new_department(
    current_user: CurrentUser,
    user_id: uuid.UUID,
    department_data: CreateDepartmentSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will create a new department"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will check if the department exists
    department_exists = await department_service.check_if_department_exists(
        current_user=current_user, departmenmt_data=department_data, session=session
    )

    if department_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Department with that name already exists",
        )

    # we will create the department here
    new_department = await department_service.create_new_department(
        department_data=department_data, session=session, current_user=current_user
    )

    return new_department


@department_router.get(
    "/{user_id}",
    response_model=list[DepartmentResponseSchema],
    status_code=status.HTTP_200_OK,
)
async def get_all_departments(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """Thhis will fetch all the departments"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    departments = await department_service.get_all_departments(
        current_user=current_user, session=session
    )

    return departments


@department_router.get(
    "/{user_id}/department/{department_id}",
    response_model=DepartmentResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def get_department(
    user_id: uuid.UUID,
    department_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get the department details"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    department = await department_service.get_department(
        current_user=current_user, department_id=department_id, session=session
    )

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department with that id not found",
        )

    return department


@department_router.patch(
    "/{user_id}/update-department/{department_id}",
    response_model=DepartmentResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def update_department(
    user_id: uuid.UUID,
    department_id: uuid.UUID,
    current_user: CurrentUser,
    department_data: UpdateDepartmentSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will update the department"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    department = await department_service.get_department(
        current_user=current_user, department_id=department_id, session=session
    )

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department with that id not found",
        )

    updated_department = await department_service.update_department(
        current_user=current_user,
        department_id=department_id,
        department_data=department_data,
        session=session,
    )

    return updated_department


@department_router.delete("/{user_id}/delete-department/{department_id}")
async def delete_department(
    user_id: uuid.UUID,
    department_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will delete the department"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    department = await department_service.get_department(
        current_user=current_user, department_id=department_id, session=session
    )

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department with that id not found",
        )

    await department_service.delete_department(
        current_user=current_user, department_id=department_id, session=session
    )
