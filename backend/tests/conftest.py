"""Pytest configuration and common fixtures for backend tests.

These tests use the running Postgres from docker-compose (localhost:5432).
They create the schema tables if missing and truncate data between tests.
"""

from __future__ import annotations

import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.main import app
from backend.app.database import SessionLocal, engine, get_db as _get_db
from backend.app.models import Base


@pytest.fixture(scope="session", autouse=True)
def _ensure_db_schema() -> None:
    # Ensure tables exist for tests (run once per session)
    Base.metadata.create_all(bind=engine)


@pytest.fixture(autouse=True)
def _clean_db() -> Generator[None, None, None]:
    # Truncate all domain tables between tests and reset identities
    with engine.begin() as conn:
        conn.execute(
            text(
                "TRUNCATE TABLE transactions, accounts, categories RESTART IDENTITY CASCADE;"
            )
        )
    yield


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def client(db_session: Session) -> Generator[TestClient, None, None]:
    # Override dependency to use the test-scoped session
    def override_get_db() -> Generator[Session, None, None]:
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[_get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
