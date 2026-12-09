from pydantic import BaseModel, ConfigDict, Field


class CreateDepartmentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    department_name: str = Field(min_length=2, max_length=80)
    department_type: str = Field(min_length=2, max_length=80)
    department_description: str = Field(min_length=2, max_length=255)
