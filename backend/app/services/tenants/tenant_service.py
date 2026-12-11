from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.tenants.tenant_schemas import TenantSchemaBase
from app.services.user_service import CurrentUser


class TenantService:
    async def get_current_tenant(current_user: CurrentUser, session: AsyncSession):
        """This will get the tenant for the current logged in user"""
        statement = await session.execute(
            select(Tenant)
            .join(TenantUser, TenantUser.tenant_id == Tenant.id)
            .where(TenantUser.application_user_id == current_user.id)
        )

        tenant = statement.scalars().first()

        return tenant if not None else None

    async def check_if_tenant_exists(
        current_user: CurrentUser, tenant_data: TenantSchemaBase, session: AsyncSession
    ):
        """This will check the tenant email is it is already taken"""
