import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.schemas.calendar_events.calendar_events_schemas import CreateCalendarEvent
from app.services.calendar_events.calendar_event_schemas import CalendarEventService
