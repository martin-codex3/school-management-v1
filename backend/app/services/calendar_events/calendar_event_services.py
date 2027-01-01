import uuid
from datetime import date

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.calendar_events.calendar_event import CalendarEvent
from app.schemas.calendar_events.calendar_events_schemas import CreateCalendarEvent
from app.services.academic_years.academic_year_service import AcademicYearService
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser

tenant_service = TenantService()
academic_year_service = AcademicYearService()


class CalendarEventService:
    async def check_if_event_exists(
        self, event_title: str, session: AsyncSession
    ) -> bool:
        """This will check if the event already exists"""
        statement = await session.execute(
            select(CalendarEvent).where(
                func.lower(CalendarEvent.title) == event_title.lower()
            )
        )
        calendar_event = statement.scalars().first()

        return bool(calendar_event)

    # we will check if the start date is in range
    async def check_calendar_date(self, calendar_event_date: date):
        """This will check if the start date is in range"""
        return bool(calendar_event_date > date.today())

    async def check_start_date_end_date_ranges(self, start_date: date, end_date: date):
        """this will check if the start date and end date"""
        return bool(start_date > end_date)

    async def check_start_date_end_date_equal(
        self, start_date: date, end_date: date
    ) -> bool:
        """This will check if the start date and end dates are equal"""
        return bool(start_date == end_date)

    async def create_calendar_event(
        self,
        academic_year_id: uuid.UUID,
        calendar_event_data: CreateCalendarEvent,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will create the calendar event"""
        calendar_event_data = calendar_event_data.model_dump()

        academic_year = await academic_year_service.get_academic_year(
            academic_year_id=academic_year_id,
            current_user=current_user,
            session=session,
        )

        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        new_calendar_event = CalendarEvent(**calendar_event_data)
        new_calendar_event.academic_year = academic_year
        new_calendar_event.tenant = tenant

        session.add(new_calendar_event)
        await session.commit()
        await session.refresh(new_calendar_event)
        return new_calendar_event

    async def get_all_calendar_events(
        self,
        academic_year_id: uuid.UUID,
        selected_date: date,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will get all the calendar events"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        # we will fetch the academic events based on the tenant
        statement = await session.execute(
            select(CalendarEvent).where(
                CalendarEvent.academic_year_id == academic_year_id,
                CalendarEvent.tenant == tenant,
                CalendarEvent.selected_date == selected_date,
            )
        )

        calendar_events = statement.scalars().all()

        return calendar_events

    # we will fetch all the unfilltered events here
    async def get_all_unfilltered_events(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will get all the available events"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(CalendarEvent).where(CalendarEvent.tenant == tenant)
        )

        calendar_events = statement.scalars().all()

        return calendar_events

    async def get_calendar_event(
        self,
        calendar_event_id: uuid.UUID,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will get the curren calendar event based on the academic year"""
        tenant = await tenant_service.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(CalendarEvent).where(
                CalendarEvent.id == calendar_event_id, CalendarEvent.tenant == tenant
            )
        )

        calendar_event = statement.scalars().first()

        return calendar_event if not None else None

    async def update_calendar_event(
        self,
        calendar_event_id: uuid.UUID,
        calendar_event_data: CreateCalendarEvent,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will update the calendar event"""
        calendar_event = await self.get_calendar_event(
            calendar_event_id=calendar_event_id,
            current_user=current_user,
            session=session,
        )

        calendar_event_data_dict = calendar_event_data.model_dump(exclude_unset=True)

        for keys, values in calendar_event_data_dict.items():
            setattr(calendar_event, keys, values)

        session.add(calendar_event)
        await session.commit()
        await session.refresh(calendar_event)
        return calendar_event

    async def delete_calendar_even(
        self,
        calendar_event_id: uuid.UUID,
        current_user: CurrentUser,
        session: AsyncSession,
    ):
        """This will delete the calendar event"""
        calendar_event = await self.get_calendar_event(
            calendar_event_id=calendar_event_id,
            current_user=current_user,
            session=session,
        )

        await session.delete(calendar_event)
        await session.commit()
