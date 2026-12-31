from sqlalchemy import (
    CheckConstraint,
    Identity,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Ticket(Base):

    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(
        Integer,
        Identity(),
        primary_key=True,
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    priority: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        server_default="medium",
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default="open",
    )

    __table_args__ = (
        CheckConstraint(
            "char_length(title) BETWEEN 5 AND 100",
            name="ck_tickets_title_length",
        ),
        CheckConstraint(
            "char_length(description) BETWEEN 10 AND 2000",
            name="ck_tickets_description_length",
        ),
        CheckConstraint(
            "priority IN ('low', 'medium', 'high')",
            name="ck_tickets_priority",
        ),
        CheckConstraint(
            "status IN ('open', 'in_progress', 'resolved')",
            name="ck_tickets_status",
        ),
    )