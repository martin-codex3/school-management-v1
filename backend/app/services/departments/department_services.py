from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.departments.department_model import Department
from app.schemas.departments.department_schemas import CreateDepartmentSchema


class DepartmentService:
    async def check_if_department_exists(departmenmt_data, session: AsyncSession):
        """This will check if the departmenmt already exists"""
