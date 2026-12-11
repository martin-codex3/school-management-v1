from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.application_user.application_user import ApplicationUser
from app.models.roles.role import Role
from app.models.tenant.tenant import Tenant
from app.schemas.application_users.application_user_schemas import (
    ApplicationUserSchemaBase,
)
from app.schemas.authentication.create_account_schema import CreateAccountSchema
from app.schemas.tenants.tenant_schemas import TenantSchemaBase
from app.utils.password_management import create_password_hash


class AuthenticationService:
    async def check_if_role_exists(session: AsyncSession):
        """This will check if there is a role to assign to the admin"""
        statement = await session.execute(
            select(Role).where(func.lower(Role.name) == "School Administrator")
        )
        role = statement.scalars().first()

        return bool(role)

    async def check_if_user_exists(
        application_user_data: ApplicationUserSchemaBase, session: AsyncSession
    ):
        """This will check if the user already exsists"""
        statement = await session.execute(
            select(ApplicationUser).where(
                ApplicationUser.email == application_user_data.email
            )
        )

        application_user = statement.scalars().first()

        return bool(application_user)

    # we will check if the tenant exists
    async def create_new_tenant_account(
        new_account_data: CreateAccountSchema, session: AsyncSession
    ):
        """This will create the main account for the tenant user"""

        new_user = ApplicationUser(
            first_name=new_account_data.first_name,
            last_name=new_account_data.first_name,
            email=new_account_data.email,
            phone_number=new_account_data.phone_number,
            password_hash=create_password_hash(new_account_data.password_hash),
        )

        # we will flush this
        session.add(new_user)
        await session.flush()

        # we will create the new tenant
        new_tenant = Tenant(
            school_name=new_account_data.school_name,
            school_type=new_account_data.school_type,
            school_email=new_account_data.school_email,
            school_phone=new_account_data.school_phone,
            address=new_account_data.address,
            city=new_account_data.city,
            country=new_account_data.country,
        )

        session.add(new_tenant)
        await session.flush()
