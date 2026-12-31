from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.ticket import (
    TicketCreate,
    TicketResponse,
    TicketReplace,
    TicketStatusUpdate,
    TicketStatus,
)

from app.services import ticket_service as service


router = APIRouter(
    prefix="/api/v1/tickets",
    tags=["Tickets"],
)


@router.post(
    "",
    response_model=TicketResponse,
    status_code=201,
)
def create_ticket(
    ticket_data: TicketCreate,
    db: Session = Depends(get_db),
):
    return service.create_ticket(db, ticket_data)


@router.get(
    "",
    response_model=list[TicketResponse],
)
def get_tickets(
    ticket_status: TicketStatus | None = None,
    db: Session = Depends(get_db),
):
    return service.list_tickets(db, ticket_status)


@router.get(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
):
    return service.get_ticket(db, ticket_id)


@router.put(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def replace_ticket(
    ticket_id: int,
    ticket_data: TicketReplace,
    db: Session = Depends(get_db),
):
    return service.replace_ticket(
        db,
        ticket_id,
        ticket_data,
    )


@router.patch(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def update_ticket_status(
    ticket_id: int,
    ticket_data: TicketStatusUpdate,
    db: Session = Depends(get_db),
):
    return service.update_ticket_status(
        db,
        ticket_id,
        ticket_data,
    )


@router.delete(
    "/{ticket_id}",
    status_code=204,
    response_class=Response,
)
def delete_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
):
    service.delete_ticket(db, ticket_id)

    return Response(status_code=204)