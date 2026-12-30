import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.calendar_events.calendar_events_schemas import (
    CalendarEventResponse,
    CreateCalendarEvent,
)
from app.services.calendar_events.calendar_event_schemas import CalendarEventService
from app.services.user_service import CurrentUser

calendar_event_router = APIRouter()
calendar_event_service = CalendarEventService()


@calendar_event_router.post(
    "/{user_id}/new-calendar-event",
    status_code=status,
    response_model=CalendarEventResponse,
)
async def create_new_calendar_event(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    calendar_event_data: CreateCalendarEvent,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """Create event router"""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    check_event_exists = await calendar_event_service.check_if_event_exists(
        calendar_event_data.title, session=session
    )

    if check_event_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Event with that title already exists",
        )

    # we will check the start date and end dates if they are in range
    check_start_date = await calendar_event_service.check_calendar_date(
        calendar_event_data.start_date
    )

    if not check_start_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot got back in time (Make sure the date is valid)",
        )

    check_end_date = await calendar_event_service.check_calendar_date(
        calendar_event_data.end_date
    )

    if not check_end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="End date cannot got back in time (Make sure the date is valid)",
        )
