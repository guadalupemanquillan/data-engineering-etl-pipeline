"""Reusable file I/O helpers for the ETL pipeline."""

from pathlib import Path

import pandas as pd


def read_csv_file(file_path: Path) -> pd.DataFrame:
    """Read a CSV file and return a pandas DataFrame."""
    return pd.read_csv(file_path)


def write_csv_file(df: pd.DataFrame, output_path: Path) -> None:
    """Write a DataFrame to CSV, creating parent directories if needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
