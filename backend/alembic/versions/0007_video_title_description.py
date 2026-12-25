"""add title and description to videos

Revision ID: 0007_video_title_description
Revises: 0006_video_view_count
"""

import sqlalchemy as sa
from alembic import op

revision = "0007_video_title_description"
down_revision = "0006_video_view_count"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("videos", sa.Column("title", sa.String(200), nullable=True))
    op.add_column(
        "videos", sa.Column("description", sa.Text(), nullable=True)
    )


def downgrade() -> None:
    op.drop_column("videos", "description")
    op.drop_column("videos", "title")
