from itertools import count

from fastapi import APIRouter, HTTPException, Response, status

from app.schemas.ticket import (
    TicketCreate,
    TicketResponse,
    TicketReplace,
    TicketStatusUpdate,
    TicketStatus
)


router = APIRouter(
    prefix="/api/v1/tickets",
    tags=["Tickets"]
)


tickets: dict[int, TicketResponse] = {}

ticket_ids = count(1)


@router.post(
    "",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED
)
def create_ticket(ticket: TicketCreate):

    ticket_id = next(ticket_ids)

    new_ticket = TicketResponse(
        id=ticket_id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status="open"
    )

    tickets[ticket_id] = new_ticket

    return new_ticket

@router.get("", response_model=list[TicketResponse])
def get_tickets(ticket_status: TicketStatus | None = None):

    if ticket_status is None:
        return list(tickets.values())

    return [
        ticket
        for ticket in tickets.values()
        if ticket.status == ticket_status
    ]
    
@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int):

    if ticket_id not in tickets:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    return tickets[ticket_id]

@router.put("/{ticket_id}", response_model=TicketResponse)
def replace_ticket(ticket_id: int, ticket: TicketReplace):

    if ticket_id not in tickets:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    updated_ticket = TicketResponse(
        id=ticket_id,
        **ticket.model_dump()
    )

    tickets[ticket_id] = updated_ticket

    return updated_ticket


@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket_status(
    ticket_id: int,
    update: TicketStatusUpdate
):

    if ticket_id not in tickets:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    existing_ticket = tickets[ticket_id]

    updated_ticket = existing_ticket.model_copy(
        update={"status": update.status}
    )

    tickets[ticket_id] = updated_ticket

    return updated_ticket

@router.delete(
    "/{ticket_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response
)
def delete_ticket(ticket_id: int):

    if ticket_id not in tickets:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    del tickets[ticket_id]

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )