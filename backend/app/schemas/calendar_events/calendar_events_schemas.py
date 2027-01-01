import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class CreateCalendarEvent(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    selected_date: str = Field(min_length=1, max_length=100)
    event_type: str = Field(min_length=1, max_length=255)
    start_date: str = Field(min_length=1, max_length=100)
    end_date: str = Field(min_length=1, max_length=100)
    starting_time: str = Field(min_length=1, max_length=200)
    ending_time: str = Field(min_length=1, max_length=200)
    audience: str = Field(min_length=1)
    location: str = Field(min_length=5, max_length=10)
    description: str = Field(min_length=5, max_length=255)


class UpdateCalendarEvent(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    event_type: str | None = Field(default=None, min_length=1, max_length=255)
    start_date: str | None = Field(default=None)
    end_date: str | None = Field(default=None)
    starting_time: str | None = Field(default=None, min_length=1, max_length=200)
    ending_time: str | None = Field(default=None, min_length=1, max_length=200)
    audience: str | None = Field(default=None, min_length=1)
    location: str | None = Field(default=None, min_length=5, max_length=10)
    description: str | None = Field(default=None, min_length=5, max_length=255)


class CalendarEventResponse(BaseModel):
    id: uuid.UUID
    title: str
    event_type: str
    start_date: str
    end_date: str
    starting_time: str
    ending_time: str
    audience: str
    location: str
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
