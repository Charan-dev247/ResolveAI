
from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.tenant import TenantContext, get_tenant_context

from app.schemas.ticket import (
    TicketCreate,
    TicketResponse,
    TicketReplace,
    TicketStatusUpdate,
    TicketStatus,
    TicketAssign,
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
    context: TenantContext = Depends(get_tenant_context),
):
    return service.create_ticket(
        db,
        ticket_data,
        context,
    )


@router.get(
    "",
    response_model=list[TicketResponse],
)
def get_tickets(
    ticket_status: TicketStatus | None = None,
    db: Session = Depends(get_db),
    context: TenantContext = Depends(get_tenant_context),
):
    return service.list_tickets(
        db,
        context,
        ticket_status,
    )


@router.get(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
    context: TenantContext = Depends(get_tenant_context),
):
    return service.get_ticket(
        db,
        ticket_id,
        context,
    )


@router.put(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def replace_ticket(
    ticket_id: int,
    ticket_data: TicketReplace,
    db: Session = Depends(get_db),
    context: TenantContext = Depends(get_tenant_context),
):
    return service.replace_ticket(
        db,
        ticket_id,
        ticket_data,
        context,
    )


@router.patch(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def update_ticket_status(
    ticket_id: int,
    ticket_data: TicketStatusUpdate,
    db: Session = Depends(get_db),
    context: TenantContext = Depends(get_tenant_context),
):
    return service.update_ticket_status(
        db,
        ticket_id,
        ticket_data,
        context,
    )


@router.delete(
    "/{ticket_id}",
    status_code=204,
    response_class=Response,
)
def delete_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
    context: TenantContext = Depends(get_tenant_context),
):
    service.delete_ticket(
        db,
        ticket_id,
        context,
    )

    return Response(status_code=204)


@router.patch(
    "/{ticket_id}/assign",
    response_model=TicketResponse,
)
def assign_ticket(
    ticket_id: int,
    ticket_data: TicketAssign,
    db: Session = Depends(get_db),
    context: TenantContext = Depends(get_tenant_context),
):
    return service.assign_ticket(
        db,
        ticket_id,
        ticket_data,
        context,
    )
