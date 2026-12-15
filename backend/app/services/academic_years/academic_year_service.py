from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.academic_years.academic_years import AcademicYear
from app.schemas.academic_years.academic_year_schemas import CreateAcademicYearSchema
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser

# for the tenant service
tenant_service = TenantService()


class AcademicYearService:
    async def check_if_academic_year_exists(
        self, current_user: CurrentUser, academic_year_name: str, session: AsyncSession
    ):
        """This will check if the acadmic year already exists"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(
                func.lower(AcademicYear.name) == academic_year_name.lower(),
                AcademicYear.tenant_id == tenant.id,
            )
        )

        academic_year = statement.scalars().first()

        return academic_year

    # we will check if the start date is greater than the end date
    def check_start_and_end_dates(
        start_date: datetime,
        end_date: datetime,
    ):
        """This will check the start and the end date"""
        return bool(start_date > end_date)

    def check_enrollment_start_end_dates(
        enrollment_starts_date: datetime,
        enrollment_ends_date: datetime,
    ):
        """This will check the start and the end date"""
        return bool(enrollment_starts_date > enrollment_ends_date)
