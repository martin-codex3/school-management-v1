from pydantic import BaseModel, ConfigDict, Field


class CreateEducationalLevel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str = Field(min_length=3, max_length=50)
    category: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=255)
    status: str = Field(min_length=3, max_length=50)


class UpdateEducationalLevel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str | None = Field(default=None, min_length=3, max_length=50)
    category: str | None = Field(default=None, min_length=3)
    description: str | None = Field(default=None, min_length=3, max_length=255)
    status: str | None = Field(default=None, min_length=3, max_length=50)
