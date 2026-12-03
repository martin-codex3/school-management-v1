import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateAcademicYearSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    start_date: datetime
    end_date: datetime
    description: str
    status: str
    created_date: datetime
    updated_date: datetime


class AcademicYearResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    start_date: datetime
    end_date: datetime
    description: str
    status: str
    created_date: datetime
    updated_date: datetime
