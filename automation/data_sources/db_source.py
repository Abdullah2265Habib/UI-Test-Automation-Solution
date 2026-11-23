"""Relational database test data (SQLite through Python's built-in sqlite3).

Each dataset is a table. Swapping to PostgreSQL or MySQL only needs a different
connection here; the scenarios and the TestDataManager stay the same.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

from .base import DataSource, Record

_SAFE_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


class DatabaseDataSource(DataSource):
    name = "database"

    def __init__(self, path: Path):
        if not Path(path).exists():
            raise FileNotFoundError(f"Database not found: {path}. Run scripts/seed_test_data.py")
        self.connection = sqlite3.connect(str(path))
        self.connection.row_factory = sqlite3.Row

    def get_all(self, dataset: str) -> list[Record]:
        if not _SAFE_NAME.match(dataset):
            raise ValueError(f"Invalid table name: {dataset!r}")
        cursor = self.connection.execute(f"SELECT * FROM {dataset} ORDER BY rowid")
        return [dict(row) for row in cursor.fetchall()]

    def get(self, dataset: str, key: str) -> Record:
        if not _SAFE_NAME.match(dataset):
            raise ValueError(f"Invalid table name: {dataset!r}")
        row = self.connection.execute(f"SELECT * FROM {dataset} WHERE key = ?", (key,)).fetchone()
        if row is None:
            raise KeyError(f"No record '{key}' in table '{dataset}'")
        return dict(row)

    def close(self) -> None:
        self.connection.close()
