import uuid
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.calendar_events.calendar_events_schemas import (
    CalendarEventResponse,
    CreateCalendarEvent,
)
from app.services.calendar_events.calendar_event_services import CalendarEventService
from app.services.user_service import CurrentUser

calendar_event_router = APIRouter()
calendar_event_service = CalendarEventService()


@calendar_event_router.post(
    "/{user_id}/new-calendar-event/{academic_year_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=CalendarEventResponse,
)
async def create_new_calendar_event(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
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
            detail="Event with that title already exists (Enter unique names for all the events)",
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

    # we will check if the start date and end dates are equal
    check_if_dates_are_equal = (
        await calendar_event_service.check_start_date_end_date_equal(
            calendar_event_data.start_date, calendar_event_data.end_date
        )
    )

    if check_if_dates_are_equal:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be equal to the end date",
        )

    # checking if the dates are equal
    check_date_ranges = await calendar_event_service.check_start_date_end_date_ranges(
        calendar_event_data.start_date, calendar_event_data.end_date
    )

    if check_date_ranges:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be greater than the end date",
        )

    # we will create the calendar event here
    new_calendar_event = await calendar_event_service.create_calendar_event(
        academic_year_id=academic_year_id,
        calendar_event_data=calendar_event_data,
        current_user=current_user,
        session=session,
    )

    return new_calendar_event


@calendar_event_router.get(
    "/{user_id}/all-calendar-events/{academic_year_id}/{selected_date}",
    response_model=list[CalendarEventResponse],
    status_code=status.HTTP_200_OK,
)
async def get_all_events(
    current_user: CurrentUser,
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    selected_date: date,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will fetch all the academic years"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    calendar_events = await calendar_event_service.get_all_calendar_events(
        academic_year_id=academic_year_id,
        current_user=current_user,
        session=session,
        selected_date=selected_date,
    )

    return calendar_events


@calendar_event_router.get(
    "/{user_id}/all-available-events",
    status_code=status,
    response_model=CalendarEventResponse,
)
async def get_all_unfilltered_events(
    user_id: uuid,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the events"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    all_events = await calendar_event_service.get_all_unfilltered_events(
        current_user=current_user, session=session
    )

    return all_events
