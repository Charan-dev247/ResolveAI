from app.db.database import SessionLocal
from app.schemas.ticket import (
    TicketCreate,
    TicketReplace,
    TicketStatusUpdate,
)
from app.services import ticket_service as service


def check_service():

    ticket_id = None

    try:
        # CREATE AND COMMIT
        with SessionLocal() as db:

            ticket_data = TicketCreate(
                title="Service test ticket",
                description="Testing the service layer",
                priority="high",
            )

            ticket = service.create_ticket(db, ticket_data)

            ticket_id = ticket.id

            print("CREATED:", ticket_id)

        # READ FROM A NEW SESSION
        with SessionLocal() as db:

            ticket = service.get_ticket(db, ticket_id)

            print("PERSISTED:", ticket.title)

            # REPLACE
            replacement = TicketReplace(
                title="Updated service ticket",
                description="Testing replacement operation",
                priority="medium",
                status="in_progress",
            )

            ticket = service.replace_ticket(
                db, ticket_id, replacement
            )

            print("REPLACED:", ticket.title)

            # UPDATE STATUS
            status_data = TicketStatusUpdate(
                status="resolved"
            )

            ticket = service.update_ticket_status(
                db,
                ticket_id,
                status_data,
            )

            print("UPDATED:", ticket.status)

            # LIST
            tickets = service.list_tickets(db, "resolved")

            assert any(t.id == ticket_id for t in tickets)

            print("LIST: Test ticket found")

            # DELETE
            service.delete_ticket(db, ticket_id)

            print("DELETED:", ticket_id)

            # VERIFY NOT FOUND
            try:
                service.get_ticket(db, ticket_id)

            except service.TicketNotFoundError:
                print("NOT FOUND: Correctly handled")

            else:
                raise AssertionError("Ticket still exists")

    finally:
        # Clean up the test ticket if the test failed
        if ticket_id is not None:

            with SessionLocal() as db:

                try:
                    service.delete_ticket(db, ticket_id)

                except service.TicketNotFoundError:
                    pass

    print("All service operations passed!")


if __name__ == "__main__":
    check_service()