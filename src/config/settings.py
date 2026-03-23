"""Project-wide configuration settings."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


def _resolve_path(env_var: str, default_value: str) -> Path:
    """Return absolute path from env var, supporting relative values."""
    raw_value = os.getenv(env_var, default_value)
    path_value = Path(raw_value)
    if path_value.is_absolute():
        return path_value
    return BASE_DIR / path_value


RAW_CSV_PATH = _resolve_path("RAW_CSV_PATH", "data/raw/sales_data.csv")
PROCESSED_CSV_PATH = _resolve_path("PROCESSED_CSV_PATH", "data/processed/clean_sales_data.csv")
SQLITE_DB_PATH = _resolve_path("SQLITE_DB_PATH", "data/processed/sales.db")
SQLITE_TABLE_NAME = os.getenv("SQLITE_TABLE_NAME", "clean_sales")
LOG_FILE_PATH = _resolve_path("LOG_FILE_PATH", "logs/pipeline.log")

# Backward-compatible aliases for existing imports.
RAW_DATA_PATH = RAW_CSV_PATH
PROCESSED_DATA_PATH = PROCESSED_CSV_PATH

REQUIRED_COLUMNS = [
    "order_id",
    "customer_name",
    "product",
    "quantity",
    "price",
    "order_date",
    "country",
]

CRITICAL_COLUMNS = ["order_id", "customer_name", "quantity", "price", "order_date", "country"]
