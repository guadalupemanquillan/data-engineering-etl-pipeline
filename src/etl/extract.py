"""Extraction layer for reading source datasets."""

from pathlib import Path

import pandas as pd

from src.utils.file_handler import read_csv_file


def extract_sales_data(input_path: Path) -> pd.DataFrame:
    """Read raw sales data from a CSV file."""
    return read_csv_file(input_path)
