
from sqlalchemy.orm import Session

from app.core.tenant import TenantContext
from app.models.ticket import Ticket
from app.models.user import UserRole
from app.repositories import ticket_repository as repo
from app.schemas.ticket import (
    TicketCreate,
    TicketReplace,
    TicketStatusUpdate,
    TicketAssign,
)


class TicketNotFoundError(Exception):
    pass


class InvalidAssignmentError(Exception):
    pass


def create_ticket(
    db: Session,
    ticket_data: TicketCreate,
    context: TenantContext,
) -> Ticket:

    try:
        ticket = repo.create_ticket(
            db,
            ticket_data,
            context,
        )

        db.commit()

        return ticket

    except Exception:
        db.rollback()
        raise


def list_tickets(
    db: Session,
    context: TenantContext,
    ticket_status: str | None = None,
) -> list[Ticket]:

    return repo.list_tickets(
        db,
        context,
        ticket_status,
    )


def get_ticket(
    db: Session,
    ticket_id: int,
    context: TenantContext,
) -> Ticket:

    ticket = repo.get_ticket(
        db,
        ticket_id,
        context,
    )

    if ticket is None:
        raise TicketNotFoundError("Ticket not found")

    return ticket


def replace_ticket(
    db: Session,
    ticket_id: int,
    ticket_data: TicketReplace,
    context: TenantContext,
) -> Ticket:

    try:
        updated_ticket = repo.replace_ticket(
            db,
            ticket_id,
            ticket_data,
            context,
        )

        if updated_ticket is None:
            raise TicketNotFoundError("Ticket not found")

        db.commit()

        return updated_ticket

    except Exception:
        db.rollback()
        raise


def update_ticket_status(
    db: Session,
    ticket_id: int,
    ticket_data: TicketStatusUpdate,
    context: TenantContext,
) -> Ticket:

    try:
        updated_ticket = repo.update_ticket_status(
            db,
            ticket_id,
            ticket_data.status,
            context,
        )

        if updated_ticket is None:
            raise TicketNotFoundError("Ticket not found")

        db.commit()

        return updated_ticket

    except Exception:
        db.rollback()
        raise


def delete_ticket(
    db: Session,
    ticket_id: int,
    context: TenantContext,
) -> None:

    try:
        deleted = repo.delete_ticket(
            db,
            ticket_id,
            context,
        )

        if not deleted:
            raise TicketNotFoundError("Ticket not found")

        db.commit()

    except Exception:
        db.rollback()
        raise


def assign_ticket(
    db: Session,
    ticket_id: int,
    ticket_data: TicketAssign,
    context: TenantContext,
) -> Ticket:

    try:
        get_ticket(db, ticket_id, context)

        assigned_to_id = ticket_data.assigned_to_id

        if assigned_to_id is not None:

            user = repo.get_user_in_organization(
                db,
                assigned_to_id,
                context,
            )

            if user is None:
                raise InvalidAssignmentError(
                    "Assignee not found in this organization"
                )

            if not user.is_active:
                raise InvalidAssignmentError(
                    "Cannot assign ticket to an inactive user"
                )

            if user.role not in (
                UserRole.ADMIN,
                UserRole.AGENT,
            ):
                raise InvalidAssignmentError(
                    "Tickets can only be assigned to agents or admins"
                )

        ticket = repo.assign_ticket(
            db,
            ticket_id,
            assigned_to_id,
            context,
        )

        if ticket is None:
            raise TicketNotFoundError("Ticket not found")

        db.commit()

        return ticket

    except Exception:
        db.rollback()
        raise
