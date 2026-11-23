"""Common interface every test-data source implements."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

Record = dict[str, Any]


class DataSource(ABC):
    """A provider of tabular test data, addressed by dataset name and record key.

    A dataset is a named table (for example "users" or "coupons").
    Every record has a ``key`` column that scenarios use to pick a row.
    """

    name: str = "base"

    @abstractmethod
    def get_all(self, dataset: str) -> list[Record]:
        """Return every record in a dataset."""

    def get(self, dataset: str, key: str) -> Record:
        """Return one record by its ``key`` column."""
        for record in self.get_all(dataset):
            if str(record.get("key")) == key:
                return record
        raise KeyError(f"No record '{key}' in dataset '{dataset}' of the {self.name} source")

    def close(self) -> None:  # pragma: no cover - optional hook
        """Release connections. Sources without resources ignore it."""
