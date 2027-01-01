
"""add organizations users and ticket relationships

Revision ID: c4de3d0b26ec
Revises: 459fe389177f
Create Date: 2027-01-01 08:19:11.118231

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "c4de3d0b26ec"
down_revision: Union[str, Sequence[str], None] = "459fe389177f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    # 1. Create organizations table

    op.create_table(
        "organizations",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("slug", sa.String(length=100), nullable=False),
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug")
    )

    # 2. Create users table

    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("organization_id", sa.Integer(), nullable=False),
        sa.Column("full_name", sa.String(length=150), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("hashed_password", sa.String(length=255), nullable=False),
        sa.Column(
            "role",
            sa.Enum("admin", "agent", "customer", name="user_role"),
            nullable=False
        ),
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False
        ),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["organizations.id"]
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "organization_id",
            "email",
            name="uq_users_organization_email"
        )
    )

    op.create_index(
        op.f("ix_users_organization_id"),
        "users",
        ["organization_id"],
        unique=False
    )

    # 3. Add ticket columns as temporarily nullable

    op.add_column(
        "tickets",
        sa.Column("organization_id", sa.Integer(), nullable=True)
    )

    op.add_column(
        "tickets",
        sa.Column("created_by_id", sa.Integer(), nullable=True)
    )

    op.add_column(
        "tickets",
        sa.Column("assigned_to_id", sa.Integer(), nullable=True)
    )

    # 4. Get the migration's database connection

    connection = op.get_bind()

    # 5. Create a legacy organization

    organization_id = connection.execute(
        sa.text("""
            INSERT INTO organizations (name, slug)
            VALUES (:name, :slug)
            RETURNING id
        """),
        {
            "name": "Legacy Organization",
            "slug": "legacy-organization"
        }
    ).scalar_one()

    # 6. Create a disabled legacy user

    user_id = connection.execute(
        sa.text("""
            INSERT INTO users (
                organization_id,
                full_name,
                email,
                hashed_password,
                role,
                is_active
            )
            VALUES (
                :organization_id,
                :full_name,
                :email,
                :hashed_password,
                'customer',
                false
            )
            RETURNING id
        """),
        {
            "organization_id": organization_id,
            "full_name": "Legacy User",
            "email": "legacy@example.invalid",
            "hashed_password": "!DISABLED!"
        }
    ).scalar_one()

    # 7. Backfill existing tickets

    connection.execute(
        sa.text("""
            UPDATE tickets
            SET organization_id = :organization_id,
                created_by_id = :user_id
        """),
        {
            "organization_id": organization_id,
            "user_id": user_id
        }
    )

    # 8. Enforce NOT NULL constraints

    op.alter_column(
        "tickets",
        "organization_id",
        existing_type=sa.Integer(),
        nullable=False
    )

    op.alter_column(
        "tickets",
        "created_by_id",
        existing_type=sa.Integer(),
        nullable=False
    )

    # 9. Create indexes

    op.create_index(
        op.f("ix_tickets_assigned_to_id"),
        "tickets",
        ["assigned_to_id"],
        unique=False
    )

    op.create_index(
        op.f("ix_tickets_created_by_id"),
        "tickets",
        ["created_by_id"],
        unique=False
    )

    op.create_index(
        op.f("ix_tickets_organization_id"),
        "tickets",
        ["organization_id"],
        unique=False
    )

    # 10. Create named foreign key constraints

    op.create_foreign_key(
        "fk_tickets_assigned_to_id",
        "tickets",
        "users",
        ["assigned_to_id"],
        ["id"]
    )

    op.create_foreign_key(
        "fk_tickets_organization_id",
        "tickets",
        "organizations",
        ["organization_id"],
        ["id"]
    )

    op.create_foreign_key(
        "fk_tickets_created_by_id",
        "tickets",
        "users",
        ["created_by_id"],
        ["id"]
    )


def downgrade() -> None:

    # 1. Remove foreign key constraints

    op.drop_constraint(
        "fk_tickets_created_by_id",
        "tickets",
        type_="foreignkey"
    )

    op.drop_constraint(
        "fk_tickets_organization_id",
        "tickets",
        type_="foreignkey"
    )

    op.drop_constraint(
        "fk_tickets_assigned_to_id",
        "tickets",
        type_="foreignkey"
    )

    # 2. Remove indexes

    op.drop_index(
        op.f("ix_tickets_organization_id"),
        table_name="tickets"
    )

    op.drop_index(
        op.f("ix_tickets_created_by_id"),
        table_name="tickets"
    )

    op.drop_index(
        op.f("ix_tickets_assigned_to_id"),
        table_name="tickets"
    )

    # 3. Remove ticket columns

    op.drop_column("tickets", "assigned_to_id")
    op.drop_column("tickets", "created_by_id")
    op.drop_column("tickets", "organization_id")

    # 4. Remove users table

    op.drop_index(
        op.f("ix_users_organization_id"),
        table_name="users"
    )

    op.drop_table("users")

    # 5. Remove PostgreSQL enum type

    sa.Enum(
        "admin",
        "agent",
        "customer",
        name="user_role"
    ).drop(op.get_bind(), checkfirst=True)

    # 6. Remove organizations table

    op.drop_table("organizations")
