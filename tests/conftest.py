import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.models import Base
from app.tools import aggregate, insert, search


@pytest.fixture(autouse=True)
def temporary_database(tmp_path, monkeypatch):
    """Run each test against an isolated SQLite database."""
    database_url = f"sqlite:///{tmp_path / 'test.db'}"
    engine = create_engine(database_url, connect_args={"check_same_thread": False})
    testing_session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    Base.metadata.create_all(bind=engine)

    monkeypatch.setattr(search, "SessionLocal", testing_session_local)
    monkeypatch.setattr(insert, "SessionLocal", testing_session_local)
    monkeypatch.setattr(aggregate, "SessionLocal", testing_session_local)

    yield

    Base.metadata.drop_all(bind=engine)
    engine.dispose()
