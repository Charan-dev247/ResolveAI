from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Integer,
    String,
    func,
    true,
)

from app.db.base import Base
from sqlalchemy.orm import relationship


class Organization(Base):

    __tablename__ = "organizations"

    id = Column(
        Integer,
        primary_key=True
    )

    name = Column(
        String(150),
        nullable=False
    )

    slug = Column(
        String(100),
        unique=True,
        nullable=False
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
    
    users = relationship(
    "User",
    back_populates="organization"
    )
    
    tickets = relationship(
    "Ticket",
    back_populates="organization"
    )
