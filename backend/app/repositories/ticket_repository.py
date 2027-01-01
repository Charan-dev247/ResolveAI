from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ticket import Ticket
from app.models.user import User
from app.core.tenant import TenantContext
from app.schemas.ticket import TicketCreate, TicketReplace
from app.db.database import SessionLocal


def create_ticket(
    db: Session,
    ticket_data: TicketCreate,
    context: TenantContext
) -> Ticket:

    ticket = Ticket(
        **ticket_data.model_dump(),
        organization_id=context.organization_id,
        created_by_id=context.user_id,
        assigned_to_id=None
    )

    db.add(ticket)
    db.flush()

    return ticket
def list_tickets(
    db: Session,
    context: TenantContext,
    ticket_status: str | None = None,
) -> list[Ticket]:

    statement = select(Ticket).where(
        Ticket.organization_id == context.organization_id
    )

    if ticket_status is not None:
        statement = statement.where(
            Ticket.status == ticket_status
        )

    statement = statement.order_by(Ticket.id)

    return list(db.scalars(statement).all())

def get_ticket(
    db: Session,
    ticket_id: int,
    context: TenantContext
) -> Ticket | None:

    statement = select(Ticket).where(
        Ticket.id == ticket_id,
        Ticket.organization_id == context.organization_id
    )

    return db.scalars(statement).one_or_none()

def replace_ticket(
    db: Session,
    ticket_id: int,
    ticket_data: TicketReplace,
    context: TenantContext
) -> Ticket | None:

    ticket = get_ticket(db, ticket_id, context)

    if ticket is None:
        return None

    ticket.title = ticket_data.title
    ticket.description = ticket_data.description
    ticket.priority = ticket_data.priority
    ticket.status = ticket_data.status

    db.flush()

    return ticket


def update_ticket_status(
    db: Session,
    ticket_id: int,
    status: str,
    context: TenantContext
) -> Ticket | None:

    ticket = get_ticket(
        db,
        ticket_id,
        context
    )

    if ticket is None:
        return None

    ticket.status = status

    db.flush()

    return ticket


def delete_ticket(
    db: Session,
    ticket_id: int,
    context: TenantContext
) -> bool:

    ticket = get_ticket(
        db,
        ticket_id,
        context
    )

    if ticket is None:
        return False

    db.delete(ticket)
    db.flush()

    return True

def get_user_in_organization(
    db: Session,
    user_id: int,
    context: TenantContext
) -> User | None:

    statement = select(User).where(
        User.id == user_id,
        User.organization_id == context.organization_id
    )

    return db.scalars(statement).one_or_none()

def assign_ticket(
    db: Session,
    ticket_id: int,
    assigned_to_id: int | None,
    context: TenantContext
) -> Ticket | None:

    ticket = get_ticket(
        db,
        ticket_id,
        context
    )

    if ticket is None:
        return None

    if assigned_to_id is not None:

        user = get_user_in_organization(
            db,
            assigned_to_id,
            context
        )

        if user is None:
            raise ValueError(
                "Assignee must belong to the same organization"
            )

    ticket.assigned_to_id = assigned_to_id

    db.flush()

    return ticket