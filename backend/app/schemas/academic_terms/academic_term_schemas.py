import uuid
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateAcademicTermSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str = Field(min_length=2, max_length=100)
    start_date: date
    end_date: date
    description: str = Field(min_length=10, max_length=100)


class UpdateAcademicTermSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str | None = Field(default=None, min_length=2, max_length=100)
    sequence: str | None = Field(default=None, min_length=1, max_length=20)
    start_date: date | None = Field(default=None)
    end_date: date | None = Field(default=None)
    description: str | None = Field(default=None, min_length=10, max_length=100)
    status: str | None = Field(default="draft")


class AcademicTermResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    start_date: date
    end_date: date
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
