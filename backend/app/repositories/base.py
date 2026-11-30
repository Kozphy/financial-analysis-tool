"""Repository helpers shared across persistence modules."""

from __future__ import annotations

from sqlalchemy.orm import Session


class BaseRepository:
    """Thin repository base that stores a SQLAlchemy session."""

    def __init__(self, db: Session) -> None:
        self.db = db
