"""add marketplace id to product marketplace

Revision ID: 7e30ffcfc8dc
Revises: f00048995aed
Create Date: 2026-09-03 10:01:15.119374

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7e30ffcfc8dc'
down_revision = 'f00048995aed'
branch_labels = None
depends_on = None


def upgrade():
    naming_convention = {
        "fk":
            "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    }

    with op.batch_alter_table(
        "product_marketplaces",
        schema=None,
        naming_convention=naming_convention,
    ) as batch_op:

        batch_op.add_column(
            sa.Column(
                "marketplace_id",
                sa.Integer(),
                nullable=True,
            )
        )

        batch_op.create_foreign_key(
            "fk_product_marketplaces_marketplace_id_marketplaces",
            "marketplaces",
            ["marketplace_id"],
            ["id"],
        )


def downgrade():
    naming_convention = {
        "fk":
            "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    }

    with op.batch_alter_table(
        "product_marketplaces",
        schema=None,
        naming_convention=naming_convention,
    ) as batch_op:

        batch_op.drop_constraint(
            "fk_product_marketplaces_marketplace_id_marketplaces",
            type_="foreignkey",
        )

        batch_op.drop_column(
            "marketplace_id",
        )