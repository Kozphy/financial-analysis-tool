"""Shared pytest fixtures for backend tests."""

from __future__ import annotations

from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.app.core.config import get_settings
from backend.app.db import session as db_session
from backend.app.db.session import Base, get_db
from backend.app.main import app


@pytest.fixture()
def db_session_fixture(tmp_path: Path) -> Generator[Session, None, None]:
    db_path = tmp_path / "phase1.db"
    get_settings.cache_clear()
    engine = db_session.configure_engine(f"sqlite:///{db_path.as_posix()}")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    session = db_session.SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def client(tmp_path: Path) -> Generator[TestClient, None, None]:
    db_path = tmp_path / "phase1_api.db"
    upload_dir = tmp_path / "uploads"
    report_dir = tmp_path / "reports"
    upload_dir.mkdir()
    report_dir.mkdir()

    get_settings.cache_clear()
    settings = get_settings()
    settings.upload_storage_path = upload_dir
    settings.report_storage_path = report_dir
    engine = db_session.configure_engine(f"sqlite:///{db_path.as_posix()}")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    def _override_db() -> Generator[Session, None, None]:
        session = db_session.SessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = _override_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
