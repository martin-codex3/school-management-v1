from datetime import date

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.calendar_events.calendar_event import CalendarEvent
from app.services.tenants.tenant_service import TenantService

tenant_service = TenantService()


class CalendarEventService:
    async def check_if_event_exists(
        self, event_title: str, session: AsyncSession
    ) -> bool:
        """This will check if the event already exists"""
        statement = await session.execute(
            select(CalendarEvent).where(func.lower(CalendarEvent.title) == event_title)
        )
        calendar_event = statement.scalars().first()

        return calendar_event

    # we will check if the start date is in range
    async def check_start_date(self, calendar_event_date: date):
        """This will check if the start date is in range"""
        return bool(calendar_event_date > date.today())

    async def check_start_date_end_date_ranges(self, start_date: date, end_date: date):
        """this will check if the start date and end date"""
        return bool(start_date > end_date)
