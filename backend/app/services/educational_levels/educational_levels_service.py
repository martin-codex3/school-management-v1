from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.educational_levels.educational_level import EducationalLevel
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser

tenant_service = TenantService()


class EducationalLevelService:
    async def check_educational_level_exists(
        current_user: CurrentUser, name: str, session: AsyncSession
    ):
        """This will check if the educational level name already exists"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )
        statement = await session.execute(
            select(EducationalLevel).where(
                func.lower(EducationalLevel.name) == name.lower(),
                EducationalLevel.tenant_id == tenant.id,
            )
        )

        educational_level = statement.scalars().first()

        return educational_level if not None else None

    async def create_new_educational_level(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will create a new educational level"""
        statement = await session
