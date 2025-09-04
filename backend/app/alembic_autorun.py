from sqlalchemy import inspect
from .db import engine
from .models import Base


def ensure_tables() -> None:
    inspector = inspect(engine)
    # Create all if not exists (simple bootstrap; can be replaced by Alembic migrations)
    if not inspector.get_table_names():
        Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    ensure_tables()

