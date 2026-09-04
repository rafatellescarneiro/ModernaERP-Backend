"""populate marketplace ids

Revision ID: a8477ec7a38e
Revises: 7e30ffcfc8dc
Create Date: 2026-09-03 10:11:08.158019

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'a8477ec7a38e'
down_revision = '7e30ffcfc8dc'
branch_labels = None
depends_on = None


def upgrade():
    connection = op.get_bind()

    product_marketplaces = connection.execute(
        sa.text(
            """
            SELECT
                id,
                marketplace
            FROM product_marketplaces
            WHERE marketplace_id IS NULL
            """
        )    
    ).fetchall()

    for product_marketplace in product_marketplaces:
        marketplace_name= (
            product_marketplace.marketplace
        )

        if not marketplace_name:
            continue

        marketplace = connection.execute(
            sa.text(
                """
                SELECT id
                FROM marketplaces
                WHERE lower(nome) = lower(:nome)
                LIMIT 1
                """
            ),
            {
                "nome": marketplace_name.strip(),
            }
        ).fetchone()

        if marketplace:
            connection.execute(
                sa.text(
                    """
                    UPDATE product_marketplaces
                    SET marketplace_id = :marketplace_id
                    WHERE id = :product_marketplace_id
                    """
                ),
                {
                    "marketplace_id":
                        marketplace.id,
                    "product_marketplace_id":
                        product_marketplace.id,
                }
            )




def downgrade():
    connection = op.get_bind()

    connection.execute(
        sa.text(
            """
            UPDATE product_marketplaces
            SET marketplace_id = NULL
            """
        )
    )
