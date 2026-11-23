"""TestDataManager: one entry point for test data, whatever the source.

Steps ask for  manager.get("users", "standard", source="excel")  and never
care how the data is stored. Values come back as strings (Excel, SQLite and
Redis store types differently), and a scenario can stash values in
``manager.context`` to share them between steps.
"""
from __future__ import annotations

import logging
from typing import Any

from config import settings

from .base import DataSource, Record
from .db_source import DatabaseDataSource
from .excel_source import ExcelDataSource
from .redis_source import RedisDataSource, connect
from .seed import SEED_DATA

log = logging.getLogger(__name__)

SOURCES = ("excel", "database", "redis")


def _normalise(record: Record) -> dict[str, str]:
    out: dict[str, str] = {}
    for key, value in record.items():
        if isinstance(value, float) and value.is_integer():
            value = int(value)
        out[key] = "" if value is None else str(value)
    return out


class TestDataManager:
    __test__ = False  # stop pytest collecting this class as a test

    def __init__(self, default_source: str = "excel"):
        self.default_source = default_source
        self._sources: dict[str, DataSource] = {}
        self.context: dict[str, Any] = {}
        self.redis_backend = ""

    def source(self, name: str) -> DataSource:
        name = name.lower()
        if name not in SOURCES:
            raise ValueError(f"Unknown data source '{name}'. Use one of {SOURCES}")
        if name not in self._sources:
            if name == "excel":
                self._sources[name] = ExcelDataSource(settings.EXCEL_PATH)
            elif name == "database":
                self._sources[name] = DatabaseDataSource(settings.DB_PATH)
            else:
                client, backend = connect(settings.REDIS_URL, settings.REDIS_MODE)
                redis_source = RedisDataSource(client, settings.REDIS_KEY_PREFIX, backend)
                # Redis is an in-memory store: (re)load the canonical data at session start.
                for dataset, records in SEED_DATA.items():
                    redis_source.load(dataset, records)
                self.redis_backend = backend
                self._sources[name] = redis_source
            log.info("Opened %s data source", name)
        return self._sources[name]

    def get(self, dataset: str, key: str, source: str | None = None) -> dict[str, str]:
        src = source or self.default_source
        record = _normalise(self.source(src).get(dataset, key))
        log.info("Test data %s/%s from %s: %s", dataset, key, src, record)
        return record

    def get_all(self, dataset: str, source: str | None = None) -> list[dict[str, str]]:
        return [_normalise(r) for r in self.source(source or self.default_source).get_all(dataset)]

    def close(self) -> None:
        for src in self._sources.values():
            src.close()
        self._sources.clear()
