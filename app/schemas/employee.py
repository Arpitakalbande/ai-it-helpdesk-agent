
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    email: str = Field(
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        max_length=255
    )

    department: str = Field(min_length=2, max_length=100)


class EmployeeRead(BaseModel):
    id: UUID
    name: str
    email: str
    department: str
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)