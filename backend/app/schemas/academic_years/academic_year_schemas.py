import uuid
from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateAcademicYearSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str = Field(min_length=2, max_length=100)
    start_date: datetime = Field(default=lambda: datetime.now(UTC))
    end_date: datetime = Field(default=lambda: datetime.now(UTC))
    enrollment_starts_at: datetime = Field(default=lambda: datetime.now(UTC))
    enrollment_ends_at: datetime = Field(default=lambda: datetime.now(UTC))
    description: str = Field(min_length=10, max_length=100)
    status: str = Field(default="draft")
    created_date: datetime = Field(default=lambda: datetime.now(UTC))
    updated_date: datetime = Field(default=lambda: datetime.now(UTC))


class UpdateAcademicYearSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str | None = Field(default=None, min_length=2, max_length=100)
    start_date: datetime | None = Field(default=lambda: datetime.now(UTC))
    end_date: datetime | None = Field(default=lambda: datetime.now(UTC))
    enrollment_starts_at: datetime | None = Field(default=lambda: datetime.now(UTC))
    enrollment_ends_at: datetime | None = Field(default=lambda: datetime.now(UTC))
    description: str | None = Field(default=None, min_length=10, max_length=100)
    status: str | None = Field(default="draft")
    created_date: datetime | None = Field(default=lambda: datetime.now(UTC))
    updated_date: datetime | None = Field(default=lambda: datetime.now(UTC))


class AcademicYearResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    start_date: datetime
    end_date: datetime
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
