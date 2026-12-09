from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.departments.department_model import Department
from app.schemas.departments.department_schemas import CreateDepartmentSchema


class DepartmentService:
    async def get_current_tenant(session: AsyncSession):
        """This will get tenant for the logged in user"""

    async def check_if_department_exists(
        departmenmt_data: CreateDepartmentSchema, session: AsyncSession
    ):
        """This will check if the departmenmt already exists"""
        statement = await session.execute(
            select(Department).where(
                func.lower(Department.department_name)
                == departmenmt_data.department_name.lower()
            )
        )

        departmenmt_exists = statement.scalars().first()

        return bool(departmenmt_exists)
