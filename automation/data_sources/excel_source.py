"""Excel (.xlsx) test data: one worksheet per dataset, first row = column names."""
from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook

from .base import DataSource, Record


class ExcelDataSource(DataSource):
    name = "excel"

    def __init__(self, path: Path):
        if not Path(path).exists():
            raise FileNotFoundError(f"Excel test data not found: {path}. Run scripts/seed_test_data.py")
        self.path = Path(path)
        self._cache: dict[str, list[Record]] = {}

    def get_all(self, dataset: str) -> list[Record]:
        if dataset not in self._cache:
            workbook = load_workbook(self.path, read_only=True, data_only=True)
            try:
                if dataset not in workbook.sheetnames:
                    raise KeyError(f"Worksheet '{dataset}' not found in {self.path.name}")
                rows = list(workbook[dataset].iter_rows(values_only=True))
            finally:
                workbook.close()
            headers = [str(h) for h in rows[0]]
            self._cache[dataset] = [
                {h: ("" if v is None else v) for h, v in zip(headers, row)}
                for row in rows[1:]
                if any(cell is not None for cell in row)
            ]
        return self._cache[dataset]
