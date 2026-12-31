from app.db.database import SessionLocal
from app.repositories import ticket_repository as repo


def check_repository():

    with SessionLocal() as db:

        try:
            # CREATE
            ticket = repo.create_ticket(
                db,
                title="Test login issue",
                description="Unable to access my account",
                priority="high",
            )

            ticket_id = ticket.id

            print("CREATED:", ticket_id, ticket.status)

            # Remove cached objects to test database retrieval
            db.expunge_all()

            # READ
            ticket = repo.get_ticket(db, ticket_id)

            assert ticket is not None

            print("RETRIEVED:", ticket.title)

            # REPLACE (PUT)
            ticket = repo.replace_ticket(
                db,
                ticket,
                title="Updated login issue",
                description="Updated login problem details",
                priority="medium",
                status="in_progress",
            )

            print("REPLACED:", ticket.title)

            # UPDATE STATUS (PATCH)
            ticket = repo.update_ticket_status(
                db,
                ticket,
                "resolved",
            )

            print("STATUS UPDATED:", ticket.status)

            # LIST
            tickets = repo.list_tickets(
                db,
                ticket_status="resolved",
            )

            assert any(t.id == ticket_id for t in tickets)

            print("LIST: Test ticket found")

            # DELETE
            repo.delete_ticket(db, ticket)

            assert repo.get_ticket(db, ticket_id) is None

            print("DELETED:", ticket_id)

        finally:
            db.rollback()

    print("All repository operations passed!")


if __name__ == "__main__":
    check_repository()