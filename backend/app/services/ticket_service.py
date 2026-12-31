from sqlalchemy.orm import Session

from app.models.ticket import Ticket
from app.repositories import ticket_repository as repo
from app.schemas.ticket import (
    TicketCreate,
    TicketReplace,
    TicketStatusUpdate,
)


class TicketNotFoundError(Exception):
    pass


def create_ticket(
    db: Session,
    ticket_data: TicketCreate,
) -> Ticket:

    try:
        ticket = repo.create_ticket(
            db,
            title=ticket_data.title,
            description=ticket_data.description,
            priority=ticket_data.priority,
        )

        db.commit()

        return ticket

    except Exception:
        db.rollback()
        raise


def list_tickets(
    db: Session,
    ticket_status: str | None = None,
) -> list[Ticket]:

    return repo.list_tickets(db, ticket_status)


def get_ticket(
    db: Session,
    ticket_id: int,
) -> Ticket:

    ticket = repo.get_ticket(db, ticket_id)

    if ticket is None:
        raise TicketNotFoundError("Ticket not found")

    return ticket


def replace_ticket(
    db: Session,
    ticket_id: int,
    ticket_data: TicketReplace,
) -> Ticket:

    try:
        ticket = get_ticket(db, ticket_id)

        updated_ticket = repo.replace_ticket(
            db,
            ticket,
            title=ticket_data.title,
            description=ticket_data.description,
            priority=ticket_data.priority,
            status=ticket_data.status,
        )

        db.commit()

        return updated_ticket

    except Exception:
        db.rollback()
        raise


def update_ticket_status(
    db: Session,
    ticket_id: int,
    ticket_data: TicketStatusUpdate,
) -> Ticket:

    try:
        ticket = get_ticket(db, ticket_id)

        updated_ticket = repo.update_ticket_status(
            db,
            ticket,
            ticket_data.status,
        )

        db.commit()

        return updated_ticket

    except Exception:
        db.rollback()
        raise


def delete_ticket(
    db: Session,
    ticket_id: int,
) -> None:

    try:
        ticket = get_ticket(db, ticket_id)

        repo.delete_ticket(db, ticket)

        db.commit()

    except Exception:
        db.rollback()
        raise