import uuid
from datetime import date

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.academic_terms.academic_term import AcademicTerm
from app.schemas.academic_terms.academic_term_schemas import CreateAcademicTermSchema
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser

tenant_service = TenantService()


class AcademicTermService:
    async def check_academic_term_exists(
        self,
        current_user: CurrentUser,
        academic_year_id: uuid.UUID,
        academic_term_data: CreateAcademicTermSchema,
        session: AsyncSession,
    ):
        """This will check if the academic term already exists"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(AcademicTerm)
            .where(
                func.lower(AcademicTerm.name)
                == academic_term_data.name.strip().lower(),
                AcademicTerm.tenant_id == tenant.id,
                AcademicTerm.academic_year_id == academic_year_id,
            )
            .limit(1)
        )

        academic_term = statement.scalars().first()

        return bool(academic_term)

    async def check_start_and_end_date(self, start_date: date, end_date: date):
        """This will check if the start date and end date are valid"""
        return bool(start_date > end_date)

    async def check_start_date_end_date_range(self, start_date: date, end_date: date):
        return bool(start_date == end_date)

    async def check_date_validity(self, academic_term_date: date):
        """This will check if the dates are not back in times"""
        return bool(academic_term_date >= date.today())

    async def create_new_academic_term(
        self,
        current_user: CurrentUser,
        academic_year_id: uuid.UUID,
        academic_term_data: CreateAcademicTermSchema,
        session: AsyncSession,
    ):
        """This will create a new academic year"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        academic_term_data_dict = academic_term_data.model_dump()
        new_academic_term = AcademicTerm(**academic_term_data_dict)
        new_academic_term.tenant = tenant
        new_academic_term.academic_year_id = academic_year_id

        session.add(new_academic_term)
        await session.commit()
        await session.refresh(new_academic_term)
        return new_academic_term

    async def get_academic_term_details(
        self,
        academic_term_id: uuid.UUID,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will get the academic term details"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )
        statement = await session.execute(
            select(AcademicTerm).where(
                AcademicTerm.id == academic_term_id, AcademicTerm.tenant_id == tenant.id
            )
        )

        academic_term = statement.scalars().first()

        return academic_term

    async def active_academic_term(
        self,
        academic_term_data: CreateAcademicTermSchema,
        academic_term_id: uuid.UUID,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will get active academic terms"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        academic_term_data_dict = academic_term_data.model_dump(exclude_unset=True)

        if academic_term_data_dict.get("status") == "active":
            statement = await session.execute(
                select(AcademicTerm).where(
                    func.lower(AcademicTerm.status) == "active".lower(),
                    AcademicTerm.tenant == tenant,
                    AcademicTerm.id != academic_term_id,
                )
            )

            active_academic_term = statement.scalars().first()

            return bool(active_academic_term)

    async def update_academic_term(
        self,
        academic_term_id: uuid.UUID,
        academic_term_data: CreateAcademicTermSchema,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will create a new academic term"""
        academic_term_data_dict = academic_term_data.model_dump(exclude_unset=True)

        academic_term = await self.get_academic_term_details(
            academic_term_id=academic_term_id,
            current_user=current_user,
            session=session,
        )

        for keys, values in academic_term_data_dict.items():
            setattr(academic_term, keys, values)

        session.add(academic_term)
        await session.commit()
        await session.refresh(academic_term)
        return academic_term

    async def delete_academic_term(
        self,
        current_user: CurrentUser,
        academic_term_id: uuid.UUID,
        session: AsyncSession,
    ):
        """This will delete the academic term"""
        academic_term = await self.get_academic_term_details(
            academic_term_id=academic_term_id,
            current_user=current_user,
            session=session,
        )

        await session.delete(academic_term)
        await session.commit()

    async def all_academic_terms(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will get all the academic terms"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(AcademicTerm).where(AcademicTerm.tenant == tenant)
        )

        academic_terms = statement.scalars().all()

        return academic_terms
