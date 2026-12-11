import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.departments.department_schemas import CreateDepartmentSchema
from app.services.departments.department_services import DepartmentService
from app.services.user_service import CurrentUser

department_router = APIRouter()
department_service = DepartmentService()


@department_router.post("/{user_ud}/create-department")
async def get_all_departments(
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
        department_data=department_data, session=session
    )

    return new_department
