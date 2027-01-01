import enum

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
    func,
    true,
)

from sqlalchemy.orm import relationship

from app.db.base import Base


class UserRole(str, enum.Enum):

    ADMIN = "admin"
    AGENT = "agent"
    CUSTOMER = "customer"


class User(Base):

    __tablename__ = "users"

    __table_args__ = (
        UniqueConstraint(
            "organization_id",
            "email",
            name="uq_users_organization_email"
        ),
    )

    id = Column(
        Integer,
        primary_key=True
    )

    organization_id = Column(
        Integer,
        ForeignKey("organizations.id"),
        nullable=False,
        index=True
    )

    full_name = Column(
        String(150),
        nullable=False
    )

    email = Column(
        String(255),
        nullable=False
    )

    hashed_password = Column(
        String(255),
        nullable=False
    )

    role = Column(
        Enum(
            UserRole,
            name="user_role",
            values_callable=lambda roles: [
                role.value for role in roles
            ]
        ),
        nullable=False,
        default=UserRole.CUSTOMER
    )

    is_active = Column(
        Boolean,
        nullable=False,
        server_default=true()
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    organization = relationship(
        "Organization",
        back_populates="users"
    )

    created_tickets = relationship(
    "Ticket",
    foreign_keys="Ticket.created_by_id",
    back_populates="created_by"
    )

    assigned_tickets = relationship(
    "Ticket",
    foreign_keys="Ticket.assigned_to_id",
    back_populates="assigned_to"
    )