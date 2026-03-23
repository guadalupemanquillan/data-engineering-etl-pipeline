"""Load layer for persisting transformed datasets."""

import sqlite3
from pathlib import Path

import pandas as pd

from src.utils.file_handler import write_csv_file


def load_sales_data(
    df: pd.DataFrame,
    csv_output_path: Path,
    sqlite_db_path: Path,
    sqlite_table_name: str,
) -> None:
    """Save transformed data to CSV and SQLite."""
    # Save CSV output
    write_csv_file(df=df, output_path=csv_output_path)

    # Save SQLite output
    sqlite_db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(sqlite_db_path) as connection:
        df.to_sql(name=sqlite_table_name, con=connection, if_exists="replace", index=False)


def load_sales_data_csv_only(df: pd.DataFrame, output_path: Path) -> None:
    """Backward-compatible helper for CSV-only loads."""
    write_csv_file(df=df, output_path=output_path)
