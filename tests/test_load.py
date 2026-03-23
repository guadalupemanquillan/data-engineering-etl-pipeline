"""Integration tests for ETL load step."""

import sqlite3
from pathlib import Path

import pandas as pd

from src.etl.load import load_sales_data


def _sample_clean_sales_df() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "order_id": 1,
                "customer_name": "Ana",
                "product": "Notebook",
                "quantity": 2.0,
                "price": 1200.0,
                "order_date": "2026-03-01",
                "country": "Argentina",
                "total_amount": 2400.0,
            },
            {
                "order_id": 2,
                "customer_name": "Juan",
                "product": "Mouse",
                "quantity": 1.0,
                "price": 25.0,
                "order_date": "2026-03-02",
                "country": "Argentina",
                "total_amount": 25.0,
            },
        ]
    )


def _run_load(tmp_path: Path) -> tuple[pd.DataFrame, Path, Path, str]:
    df = _sample_clean_sales_df()
    csv_output_path = tmp_path / "clean_sales_data.csv"
    sqlite_db_path = tmp_path / "test_sales.db"
    sqlite_table_name = "clean_sales"

    load_sales_data(
        df=df,
        csv_output_path=csv_output_path,
        sqlite_db_path=sqlite_db_path,
        sqlite_table_name=sqlite_table_name,
    )
    return df, csv_output_path, sqlite_db_path, sqlite_table_name


def test_sqlite_database_file_is_created(tmp_path: Path) -> None:
    _, _, sqlite_db_path, _ = _run_load(tmp_path)

    assert sqlite_db_path.exists()


def test_clean_sales_table_is_created(tmp_path: Path) -> None:
    _, _, sqlite_db_path, sqlite_table_name = _run_load(tmp_path)

    with sqlite3.connect(sqlite_db_path) as connection:
        cursor = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name = ?",
            (sqlite_table_name,),
        )
        row = cursor.fetchone()

    assert row is not None
    assert row[0] == sqlite_table_name


def test_rows_are_inserted_correctly_into_clean_sales(tmp_path: Path) -> None:
    input_df, _, sqlite_db_path, sqlite_table_name = _run_load(tmp_path)

    with sqlite3.connect(sqlite_db_path) as connection:
        output_df = pd.read_sql_query(f"SELECT * FROM {sqlite_table_name}", connection)

    assert len(output_df) == len(input_df)
