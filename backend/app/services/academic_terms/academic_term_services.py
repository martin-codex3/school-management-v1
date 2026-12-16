from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.academic_terms.academic_term import AcademicTerm
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser
from datetime import datetime

tenant_service = TenantService()


class AcademicTermService:
    async def check_academic_term_exists(
        self, current_user: CurrentUser, acadmeic_term_name: str, session: AsyncSession
    ):
        """This will check if the academic year already exists"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(AcademicTerm).where(
                func.lower(AcademicTerm.name) == acadmeic_term_name.lower(),
                AcademicTerm.tenant_id == tenant.id,
            )
        )

        academic_term = statement.scalars().first()

        return bool(academic_term)

    async def 

    
