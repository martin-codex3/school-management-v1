from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.authentication.create_account_schema import CreateAccountSchema
from app.schemas.tenants.tenant_schemas import TenantSchemaBase
from app.services.user_service import CurrentUser


class TenantService:
    async def get_current_tenant(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will get the tenant for the current logged in user"""
        statement = await session.execute(
            select(Tenant)
            .join(TenantUser, TenantUser.tenant_id == Tenant.id)
            .where(TenantUser.application_user_id == current_user.id)
        )

        tenant = statement.scalars().first()

        return tenant if not None else None

    async def check_tenant_email(
        self, tenant_data: CreateAccountSchema, session: AsyncSession
    ):
        """This will check the tenant email is it is already taken"""
        statement = await session.execute(
            select(Tenant).where(
                Tenant.school_email == tenant_data.school_email,
            )
        )

        tenant_exists = statement.scalars().first()

        return bool(tenant_exists)

    async def check_tenant_name(
        self, tenant_data: CreateAccountSchema, session: AsyncSession
    ):
        """This will check tenants names"""
        statement = await session.execute(
            select(Tenant).where(
                Tenant.school_name == tenant_data.school_name,
            )
        )

        tenant_exists = statement.scalars().first()

        return bool(tenant_exists)

    async def create_new_tenant(
        self, tenant_data: TenantSchemaBase, session: AsyncSession
    ):
        """This will create the new tenant"""
        tenant_data_dict = tenant_data.model_dump()

        new_tenant = Tenant(**tenant_data_dict)

        session.add(new_tenant)
        await session.commit()
        await session.refresh(new_tenant)
        return new_tenant
