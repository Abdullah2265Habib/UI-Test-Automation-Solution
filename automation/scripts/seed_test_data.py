"""Write the canonical test data to data/test_data.xlsx and data/test_data.db.

Usage:  python scripts/seed_test_data.py            (Excel + SQLite)
        python scripts/seed_test_data.py --redis    (also load a real Redis at REDIS_URL)
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from openpyxl import Workbook  # noqa: E402
from openpyxl.styles import Font, PatternFill  # noqa: E402

from config import settings  # noqa: E402
from data_sources.seed import SEED_DATA  # noqa: E402


def write_excel(path: Path) -> None:
    workbook = Workbook()
    workbook.remove(workbook.active)
    for dataset, records in SEED_DATA.items():
        sheet = workbook.create_sheet(dataset)
        headers = list(records[0].keys())
        sheet.append(headers)
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F1F1E")
        for record in records:
            sheet.append([record.get(h, "") for h in headers])
        for column in sheet.columns:
            width = max(len(str(c.value or "")) for c in column)
            sheet.column_dimensions[column[0].column_letter].width = min(max(width + 2, 10), 60)
        sheet.freeze_panes = "A2"
    path.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(path)


def write_sqlite(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    try:
        for dataset, records in SEED_DATA.items():
            headers = list(records[0].keys())
            connection.execute(f"DROP TABLE IF EXISTS {dataset}")
            columns = ", ".join(f"{h} TEXT" + (" PRIMARY KEY" if h == "key" else "") for h in headers)
            connection.execute(f"CREATE TABLE {dataset} ({columns})")
            placeholders = ", ".join("?" for _ in headers)
            connection.executemany(
                f"INSERT INTO {dataset} ({', '.join(headers)}) VALUES ({placeholders})",
                [[str(r.get(h, "")) for h in headers] for r in records],
            )
        connection.commit()
    finally:
        connection.close()


def write_redis() -> None:
    from data_sources.redis_source import RedisDataSource, connect

    client, backend = connect(settings.REDIS_URL, "real")
    source = RedisDataSource(client, settings.REDIS_KEY_PREFIX, backend)
    for dataset, records in SEED_DATA.items():
        source.load(dataset, records)
    print(f"Loaded {len(SEED_DATA)} datasets into {backend}")


if __name__ == "__main__":
    write_excel(settings.EXCEL_PATH)
    print(f"Wrote {settings.EXCEL_PATH}")
    write_sqlite(settings.DB_PATH)
    print(f"Wrote {settings.DB_PATH}")
    if "--redis" in sys.argv:
        write_redis()
