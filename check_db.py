"""Quick SQLite verification script for ETL output."""

import sqlite3
from pathlib import Path

import pandas as pd

from src.config.settings import SQLITE_DB_PATH, SQLITE_TABLE_NAME


def main() -> None:
    """Read and print rows from the clean_sales SQLite table."""
    db_path = Path(SQLITE_DB_PATH)
    if not db_path.exists():
        raise FileNotFoundError(f"SQLite database not found: {db_path}")

    with sqlite3.connect(db_path) as connection:
        query = f"SELECT * FROM {SQLITE_TABLE_NAME}"
        df = pd.read_sql_query(query, connection)

    print(f"Rows in {SQLITE_TABLE_NAME}: {len(df)}")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
