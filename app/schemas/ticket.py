
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.ticket import TicketPriority, TicketStatus


class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=200)

    description: str = Field(min_length=10)

    category: str = Field(min_length=2, max_length=100)

    employee_id: UUID

    priority: TicketPriority = TicketPriority.MEDIUM


class TicketRead(BaseModel):
    id: UUID
    title: str
    description: str
    category: str
    priority: TicketPriority
    status: TicketStatus
    employee_id: UUID
    assigned_team: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)