import uuid
from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateAcademicTermSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str = Field(min_length=2, max_length=100)
    sequence: str = Field(min_length=1, max_length=20)
    start_date: datetime
    end_date: datetime
    description: str = Field(min_length=10, max_length=100)
    status: str = Field(default="draft")
    created_date: datetime
    updated_date: datetime


class UpdateAcademicTermSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str | None = Field(default=None, min_length=2, max_length=100)
    sequence: str | None = Field(default=None, min_length=1, max_length=20)
    start_date: datetime | None
    end_date: datetime | None
    description: str | None = Field(default=None, min_length=10, max_length=100)
    status: str | None = Field(default="draft")
    created_date: datetime | None
    updated_date: datetime | None


class AcademicTermResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    sequence: str
    start_date: datetime
    end_date: datetime
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
