from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.academic_years.academic_years import AcademicYear
from app.schemas.academic_years.academic_year_schemas import CreateAcademicYearSchema
from app.services.tenants.tenant_service import TenantService

# for the tenant service
tenant_service = TenantService()


class AcademicYearService:
    async def check_if_academic_year_exists(
        academic_year_name: str, session: AsyncSession
    ):
        """This will check if the acadmic year already exists"""
