import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.departments.department_model import Department
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.departments.department_schemas import (
    CreateDepartmentSchema,
    UpdateDepartmentSchema,
)
from app.services.user_service import CurrentUser


class DepartmentService:
    async def get_current_tenant(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will get tenant for the logged in user"""
        statement = await session.execute(
            select(Tenant)
            .join(TenantUser, TenantUser.tenant_id == Tenant.id)
            .where(TenantUser.application_user_id == current_user.id)
        )

        tenant = statement.scalars().first()

        return tenant if not None else None

    async def check_if_department_exists(
        self,
        current_user: CurrentUser,
        departmenmt_data: CreateDepartmentSchema,
        session: AsyncSession,
    ):
        """This will check if the departmenmt already exists"""
        tenant = await self.get_current_tenant(current_user, session)

        statement = await session.execute(
            select(Department).where(
                func.lower(Department.department_name)
                == departmenmt_data.department_name.lower(),
                Department.tenant_id == tenant.id,
            )
        )

        departmenmt_exists = statement.scalars().first()

        return bool(departmenmt_exists)

    async def create_new_department(
        self,
        department_data: CreateDepartmentSchema,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will create a new department"""
        department_data_dict = department_data.model_dump()

        new_department = Department(**department_data_dict)

        new_department.tenant = await self.get_current_tenant(
            current_user=current_user, session=session
        )

        session.add(new_department)
        await session.commit()
        await session.refresh(new_department)
        return new_department

    # for all the departments
    async def get_all_departments(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will get all the departments"""
        tenant = await self.get_current_tenant(
            current_user=current_user, session=session
        )
        statement = await session.execute(
            select(Department).where(Department.tenant_id == tenant.id)
        )

        all_departments = statement.scalars().all()

        return all_departments

    async def get_department(
        self, current_user: CurrentUser, department_id: uuid.UUID, session: AsyncSession
    ):
        """This will get the department"""
        tenant = await self.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(Department).where(
                Department.id == department_id, Department.tenant_id == tenant.id
            )
        )

        department = statement.scalars().first()

        return department

    async def update_department(
        self,
        current_user: CurrentUser,
        department_id: uuid.UUID,
        department_data: UpdateDepartmentSchema,
        session: AsyncSession,
    ):
        """This will update the department"""

        department_data_dict = department_data.model_dump(exclude_unset=True)

        # we will get the department based on the id
        department = await self.get_department(
            current_user=current_user, department_id=department_id, session=session
        )

        for keys, values in department_data_dict.items():
            setattr(department, keys, values)

        session.add(department)
        await session.commit()
        await session.refresh(department)
        return department

    async def delete_department(
        self,
        current_user: CurrentUser,
        department_id: uuid.UUID,
        session: AsyncSession,
    ):
        """For deleting the department"""
        department = await self.get_department(
            current_user=current_user, department_id=department_id, session=session
        )

        await session.delete(department)
        await session.commit()
