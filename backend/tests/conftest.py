import os

os.environ["POSTGRES_DB"] = os.environ.get("TEST_POSTGRES_DB", "repairtrack_test")

from collections.abc import Iterator  # noqa: E402

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.config import settings  # noqa: E402
from app.database import Base, engine  # noqa: E402
from app.main import app  # noqa: E402

if not settings.postgres_db.endswith("_test"):
    raise RuntimeError("Tests must run against a database ending in '_test'")


@pytest.fixture(scope="session", autouse=True)
def create_tables() -> Iterator[None]:
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client
