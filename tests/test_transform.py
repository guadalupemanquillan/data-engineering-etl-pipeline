"""Unit tests for ETL transform step."""

import pandas as pd
from pandas.api.types import is_datetime64_any_dtype

from src.etl.transform import transform_sales_data


def _critical_columns() -> list[str]:
    return ["order_id", "customer_name", "quantity", "price", "order_date", "country"]


def test_duplicate_removal() -> None:
    df = pd.DataFrame(
        [
            {
                "order_id": 1,
                "customer_name": "Ana",
                "product": "Notebook",
                "quantity": 2,
                "price": 1200,
                "order_date": "2026-03-01",
                "country": "Argentina",
            },
            {
                "order_id": 1,
                "customer_name": "Ana",
                "product": "Notebook",
                "quantity": 2,
                "price": 1200,
                "order_date": "2026-03-01",
                "country": "Argentina",
            },
        ]
    )

    result = transform_sales_data(df, critical_columns=_critical_columns())

    assert len(result) == 1


def test_missing_critical_values_are_removed() -> None:
    df = pd.DataFrame(
        [
            {
                "order_id": 1,
                "customer_name": "Ana",
                "product": "Notebook",
                "quantity": 2,
                "price": 1200,
                "order_date": "2026-03-01",
                "country": "Argentina",
            },
            {
                "order_id": 2,
                "customer_name": None,
                "product": "Mouse",
                "quantity": 1,
                "price": 25,
                "order_date": "2026-03-02",
                "country": "Argentina",
            },
        ]
    )

    result = transform_sales_data(df, critical_columns=_critical_columns())

    assert len(result) == 1
    assert result.iloc[0]["order_id"] == 1


def test_total_amount_column_is_created() -> None:
    df = pd.DataFrame(
        [
            {
                "order_id": 10,
                "customer_name": "Juan",
                "product": "Keyboard",
                "quantity": 3,
                "price": 50,
                "order_date": "2026-03-05",
                "country": "Chile",
            }
        ]
    )

    result = transform_sales_data(df, critical_columns=_critical_columns())

    assert "total_amount" in result.columns
    assert result.iloc[0]["total_amount"] == 150


def test_order_date_is_converted_to_datetime() -> None:
    df = pd.DataFrame(
        [
            {
                "order_id": 20,
                "customer_name": "Lucia",
                "product": "Monitor",
                "quantity": 1,
                "price": 300,
                "order_date": "2026-03-03",
                "country": "Argentina",
            }
        ]
    )

    result = transform_sales_data(df, critical_columns=_critical_columns())

    assert is_datetime64_any_dtype(result["order_date"])
