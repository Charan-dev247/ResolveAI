from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ticket import Ticket


def create_ticket(
    db: Session,
    *,
    title: str,
    description: str,
    priority: str,
) -> Ticket:

    ticket = Ticket(
        title=title,
        description=description,
        priority=priority,
    )

    db.add(ticket)
    db.flush()

    return ticket


def list_tickets(
    db: Session,
    ticket_status: str | None = None,
) -> list[Ticket]:

    statement = select(Ticket)

    if ticket_status is not None:
        statement = statement.where(
            Ticket.status == ticket_status
        )

    statement = statement.order_by(Ticket.id)

    return list(db.scalars(statement).all())


def get_ticket(
    db: Session,
    ticket_id: int,
) -> Ticket | None:

    return db.get(Ticket, ticket_id)


def replace_ticket(
    db: Session,
    ticket: Ticket,
    *,
    title: str,
    description: str,
    priority: str,
    status: str,
) -> Ticket:

    ticket.title = title
    ticket.description = description
    ticket.priority = priority
    ticket.status = status

    db.flush()

    return ticket


def update_ticket_status(
    db: Session,
    ticket: Ticket,
    status: str,
) -> Ticket:

    ticket.status = status

    db.flush()

    return ticket


def delete_ticket(
    db: Session,
    ticket: Ticket,
) -> None:

    db.delete(ticket)
    db.flush()