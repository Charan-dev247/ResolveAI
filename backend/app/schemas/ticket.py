from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


Priority = Literal["low", "medium", "high"]

TicketStatus = Literal["open", "in_progress", "resolved"]


class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10, max_length=2000)
    priority: Priority = "medium"


class TicketResponse(TicketCreate):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    status: TicketStatus = "open"


class TicketReplace(TicketCreate):
    status: TicketStatus


class TicketStatusUpdate(BaseModel):
    status: TicketStatus