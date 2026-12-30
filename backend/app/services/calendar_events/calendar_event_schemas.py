from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.services.tenants.tenant_service import TenantService

tenant_service = TenantService()


class CalendarEventService:
    async def check_if_event_exists(self, event_title: str, session: AsyncSession):
        """This will check if the event already exists"""
