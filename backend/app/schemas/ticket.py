from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


Priority = Literal["low", "medium", "high"]

TicketStatus = Literal["open", "in_progress", "resolved"]


class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10, max_length=2000)
    priority: Priority = "medium"


class TicketResponse(TicketCreate):
   
    id: int
    status: TicketStatus = "open"
    organization_id: int
    created_by_id: int
    assigned_to_id: int | None = None
    
    model_config = ConfigDict(from_attributes=True)


class TicketReplace(TicketCreate):
    status: TicketStatus


class TicketStatusUpdate(BaseModel):
    status: TicketStatus
    
class TicketAssign(BaseModel):

    assigned_to_id: int | None = Field(
        ...,
        gt=0
    )