"""Central configuration. Every value can be overridden with an environment variable."""
from __future__ import annotations

import os
from pathlib import Path

AUTOMATION_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = AUTOMATION_DIR.parent          # the NovaStore app (server.js, public/)
DATA_DIR = AUTOMATION_DIR / "data"
REPORTS_DIR = AUTOMATION_DIR / "reports"

# Application under test
BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
# Start `node server.js` automatically when nothing answers at BASE_URL
AUTO_START_SERVER = os.getenv("AUTO_START_SERVER", "1") == "1"

# Timeouts (milliseconds)
DEFAULT_TIMEOUT_MS = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))
NAVIGATION_TIMEOUT_MS = int(os.getenv("NAVIGATION_TIMEOUT_MS", "15000"))

# Test data sources
EXCEL_PATH = Path(os.getenv("EXCEL_PATH", DATA_DIR / "test_data.xlsx"))
DB_PATH = Path(os.getenv("DB_PATH", DATA_DIR / "test_data.db"))
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
# "auto": use a real Redis when REDIS_URL answers, else an in-memory fakeredis server.
# "real": require a real Redis. "fake": always use fakeredis.
REDIS_MODE = os.getenv("REDIS_MODE", "auto")
REDIS_KEY_PREFIX = os.getenv("REDIS_KEY_PREFIX", "novastore:test")
