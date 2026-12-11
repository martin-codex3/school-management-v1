import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateDepartmentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_name: str = Field(min_length=2, max_length=80)
    department_type: str = Field(min_length=2, max_length=80)
    department_description: str = Field(min_length=2, max_length=255)


class UpdateDepartmentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_name: str | None = Field(default=None, min_length=2, max_length=80)
    department_type: str | None = Field(default=None, min_length=2, max_length=80)
    department_description: str | None = Field(
        default=None, min_length=2, max_length=255
    )


# for the response
class DepartmentResponseSchema(BaseModel):
    id: uuid.UUID
    department_name: str
    department_type: str
    department_description: str
    created_date: datetime
    updated_date: datetime
