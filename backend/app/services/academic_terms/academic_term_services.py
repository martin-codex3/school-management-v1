from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.academic_terms.academic_term import AcademicTerm
from app.schemas.academic_terms.academic_term_schemas import CreateAcademicTermSchema
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser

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

    async def check_start_date(self, start_date: datetime, end_date: datetime):
        """This will check if the start date and end date are valid"""
        return bool(start_date > end_date)

    async def check_start_date_end_date_range(
        self, start_date: datetime, end_date: datetime
    ):
        return bool(start_date == end_date)

    async def check_date_validity(self, academic_term_date: datetime):
        """This will check if the dates are not back in times"""
        return bool(academic_term_date < datetime.now())

    async def create_new_academic_term(
        self, academic_term_data: CreateAcademicTermSchema, session: AsyncSession
    ):
        """This will create a new academic year"""
        academic_term_data_dict = academic_term_data.model_dump()
        new_acadmic_term = AcademicTerm(**academic_term_data_dict)
        session.add(new_acadmic_term)
        await session.commit()
        await session.refresh(new_acadmic_term)
        return new_acadmic_term
