"""Validation helpers for pipeline pre-checks."""

from pathlib import Path

import pandas as pd


def validate_file_exists(file_path: Path) -> None:
    """Validate that the input file exists."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")


def validate_required_columns(df: pd.DataFrame, required_columns: list[str]) -> None:
    """Validate that all required columns are present in the DataFrame."""
    missing = [column for column in required_columns if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
