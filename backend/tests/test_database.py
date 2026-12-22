from sqlalchemy import text

from app.config import settings
from app.database import engine


def test_connects_to_test_database() -> None:
    with engine.connect() as connection:
        current_db = connection.execute(text("SELECT current_database()")).scalar()

    assert current_db == settings.postgres_db
    assert current_db.endswith("_test")
