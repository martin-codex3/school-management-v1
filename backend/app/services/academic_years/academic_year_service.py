import uuid
from datetime import UTC, date, datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.academic_years.academic_years import AcademicYear
from app.schemas.academic_years.academic_year_schemas import (
    CreateAcademicYearSchema,
    UpdateAcademicYearSchema,
)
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
            select(AcademicYear).where(
                func.lower(AcademicYear.name) == academic_year_name.lower(),
                AcademicYear.tenant_id == tenant.id,
            )
        )

        academic_year = statement.scalars().first()

        return academic_year

    async def check_if_equal_start_end_dates(
        self, start_date: datetime, end_date: datetime
    ):
        """This will check if the start date and end date are equal"""
        return bool(start_date == end_date)

    # we will check if the start date is greater than the end date
    async def check_start_and_end_dates(
        self,
        start_date: datetime,
        end_date: datetime,
    ):
        """This will check the start and the end date"""
        return bool(start_date > end_date)

    # checking if the start and end date are within range
    async def check_date_range(self, academic_year_date: datetime):
        """This will check if the passed date in now below the current date"""
        return bool(academic_year_date.date() >= datetime.now().date())

    async def check_enrollment_start_end_date(
        self,
        enrollment_starts_date: datetime,
        enrollment_ends_date: datetime,
    ):
        """This will check the start and the end date"""
        return bool(enrollment_starts_date > enrollment_ends_date)

    async def check_enrollment_dates(
        self, enrollment_start_date: datetime, enrollment_end_date: datetime
    ):
        """This will check if the start date and end date are equal"""
        return bool(enrollment_start_date == enrollment_end_date)

    async def create_new_academic_year(
        self,
        current_user: CurrentUser,
        academic_year_data: CreateAcademicYearSchema,
        session: AsyncSession,
    ):
        """This will create a new academic year"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        academic_year_data_dict = academic_year_data.model_dump()
        new_academic_year = AcademicYear(**academic_year_data_dict)

        # we will assign the tenant id here
        new_academic_year.tenant = tenant

        session.add(new_academic_year)
        await session.commit()
        await session.refresh(new_academic_year)
        return new_academic_year

    # we will check for an already existing active academic year
    async def check_active_academic_year(
        self,
        current_user: CurrentUser,
        academic_year_id: uuid.UUID,
        academic_year_data: UpdateAcademicYearSchema,
        session: AsyncSession,
    ):
        """This will check if the incomming stutus is active"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        academic_year_data_dict = academic_year_data.model_dump(exclude_unset=True)

        if academic_year_data_dict.get("status") == "active":
            statement = await session.execute(
                select(AcademicYear).where(
                    func.lower(AcademicYear.status) == "active",
                    AcademicYear.tenant_id == tenant.id,
                    AcademicYear.id != academic_year_id,
                )
            )

            active_academic_year = statement.scalars().first()

            return bool(active_academic_year)

    async def get_all_academic_years(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will fetch all the available academic years"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(AcademicYear).where(AcademicYear.tenant_id == tenant.id)
        )

        all_acadmeic_years = statement.scalars().all()

        return all_acadmeic_years

    async def get_academic_year(
        self,
        academic_year_id: uuid.UUID,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will get the academic year based on the id"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(AcademicYear)
            .options(selectinload(AcademicYear.academic_terms))
            .where(
                AcademicYear.id == academic_year_id, AcademicYear.tenant_id == tenant.id
            )
        )

        academic_year = statement.scalars().first()

        return academic_year if not None else None

    async def update_academic_year(
        self,
        current_user: CurrentUser,
        academic_year_id: uuid.UUID,
        academic_year_data: UpdateAcademicYearSchema,
        session: AsyncSession,
    ):
        """This will update the academic year"""
        academic_year = await self.get_academic_year(
            academic_year_id=academic_year_id,
            current_user=current_user,
            session=session,
        )

        academic_year_data_dict = academic_year_data.model_dump(exclude_unset=True)

        # we will check if there is already an active academic year
        for keys, values in academic_year_data_dict.items():
            setattr(academic_year, keys, values)

        session.add(academic_year)
        await session.commit()
        await session.refresh(academic_year)
        return academic_year

    async def delete_academic_year(
        self,
        current_user: CurrentUser,
        academic_year_id: uuid.UUID,
        session: AsyncSession,
    ):
        """This will delete the academic year"""
        academic_year = await self.get_academic_year(
            academic_year_id=academic_year_id,
            current_user=current_user,
            session=session,
        )

        await session.delete(academic_year)
        await session.commit()
