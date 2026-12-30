"""Shorten the original Young lab card and move its setup to the lesson detail."""
from alembic import op
import sqlalchemy as sa

revision = "0008_young_lab_description"
down_revision = "0007_security_hardening"
branch_labels = None
depends_on = None

resource = sa.table(
    "community_resources",
    sa.column("id", sa.String),
    sa.column("description", sa.Text),
    sa.column("content_markdown", sa.Text),
)
old_description = 'Cấu hình sẵn khe $a = 1{,}0\\text{ mm}$, màn $D = 2{,}0\\text{ m}$ và nguồn đơn sắc $\\lambda = 650\\text{ nm}$ để học sinh đo khoảng vân $i = 1{,}30\\text{ mm}$ trực tiếp.'
short_description = 'Đo khoảng vân để suy ra bước sóng của ánh sáng đỏ.'
setup = 'Khe cách nhau $a = 1{,}0\\text{ mm}$, màn cách hai khe $D = 2{,}0\\text{ m}$. Dùng nguồn sáng đỏ có bước sóng chuẩn $\\lambda = 650\\text{ nm}$ để đối chiếu kết quả.' + "\n\n"

def upgrade() -> None:
    op.execute(
        resource.update()
        .where(resource.c.id == "comm-res-phys-11-lab-01", resource.c.description == old_description)
        .values(description=short_description, content_markdown=setup + sa.func.coalesce(resource.c.content_markdown, ""))
    )


def downgrade() -> None:
    op.execute(
        resource.update()
        .where(
            resource.c.id == "comm-res-phys-11-lab-01",
            resource.c.description == short_description,
            sa.func.substr(resource.c.content_markdown, 1, len(setup)) == setup,
        )
        .values(description=old_description, content_markdown=sa.func.substr(resource.c.content_markdown, len(setup) + 1))
    )
