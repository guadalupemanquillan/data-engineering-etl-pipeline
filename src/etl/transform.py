"""Transformation layer for cleaning and enriching datasets."""

import pandas as pd


def transform_sales_data(
    df: pd.DataFrame,
    critical_columns: list[str],
) -> pd.DataFrame:
    """Clean and transform raw sales data into an analytics-ready dataset."""
    transformed = df.copy()

    transformed = transformed.drop_duplicates()
    transformed = transformed.dropna(subset=critical_columns)

    transformed["quantity"] = pd.to_numeric(transformed["quantity"], errors="coerce")
    transformed["price"] = pd.to_numeric(transformed["price"], errors="coerce")
    transformed = transformed.dropna(subset=["quantity", "price"])

    transformed["customer_name"] = transformed["customer_name"].astype(str).str.strip().str.title()
    transformed["country"] = transformed["country"].astype(str).str.strip().str.title()

    transformed["order_date"] = pd.to_datetime(transformed["order_date"], errors="coerce")
    transformed = transformed.dropna(subset=["order_date"])

    transformed["total_amount"] = transformed["quantity"] * transformed["price"]

    return transformed
