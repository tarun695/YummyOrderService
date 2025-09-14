"""Add dietary_restriction_id to Menu

Revision ID: 02e0f25b42eb
Revises: 906ed3169baf
Create Date: 2025-08-24 12:47:17.466627

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '02e0f25b42eb'
down_revision = '906ed3169baf'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('menu', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column(
                'dietary_restriction_id',
                sa.Integer(),
                sa.ForeignKey(
                    'dietary_restrictions.id', 
                    name='fk_menu_dietary_restriction'
                ),
                nullable=True
            )
        )



def downgrade():
    with op.batch_alter_table('menu', schema=None) as batch_op:
        batch_op.drop_column('dietary_restriction_id')

