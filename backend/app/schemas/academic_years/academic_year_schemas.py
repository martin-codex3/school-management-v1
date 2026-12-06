import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateAcademicYearSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str = Field(min_length=2, max_length=100)
    start_date: datetime
    end_date: datetime
    enrollment_starts_at: datetime
    enrollment_ends_at: datetime
    description: str = Field(min_length=10, max_length=100)
    status: str = Field(default="draft")


class UpdateAcademicYearSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str | None = Field(default=None, min_length=2, max_length=100)
    start_date: datetime | None = Field(default=None)
    end_date: datetime | None = Field(default=None)
    enrollment_starts_at: datetime | None = Field(default=None)
    enrollment_ends_at: datetime | None = Field(default=None)
    description: str | None = Field(default=None, min_length=10, max_length=100)
    status: str | None = Field(default="draft")


# for the associated academic year and terms
class AcademicYearTermsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    start_date: datetime
    end_date: datetime
    enrollment_starts_at: datetime
    enrollment_ends_at: datetime
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
    academic_terms: list[AcademicYearTermsResponse]


class AcademicYearResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    start_date: datetime
    end_date: datetime
    enrollment_starts_at: datetime
    enrollment_ends_at: datetime
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
