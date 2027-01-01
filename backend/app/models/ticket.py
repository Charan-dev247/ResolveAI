from sqlalchemy import (
    CheckConstraint,
    Identity,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship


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
    
    organization_id = Column(
         Integer,
         ForeignKey("organizations.id"),
        nullable=False,
        index=True
    )

    created_by_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    assigned_to_id = Column(
        Integer,
        ForeignKey("users.id"),
         nullable=True,
         index=True
    )

    organization = relationship(
        "Organization",
        back_populates="tickets"
    )

    created_by = relationship(
         "User",
        foreign_keys=[created_by_id],
        back_populates="created_tickets"
    )

    assigned_to = relationship(
         "User",
        foreign_keys=[assigned_to_id],
         back_populates="assigned_tickets"
    )