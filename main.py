"""Main entrypoint to orchestrate the ETL process."""

from src.config.settings import (
    CRITICAL_COLUMNS,
    LOG_FILE_PATH,
    PROCESSED_CSV_PATH,
    RAW_CSV_PATH,
    REQUIRED_COLUMNS,
    SQLITE_DB_PATH,
    SQLITE_TABLE_NAME,
)
from src.etl.extract import extract_sales_data
from src.etl.load import load_sales_data
from src.etl.transform import transform_sales_data
from src.utils.logger import setup_logger
from src.utils.validators import validate_file_exists, validate_required_columns


def main() -> None:
    """Run extract, transform, and load steps for sales data."""
    logger = setup_logger(LOG_FILE_PATH)
    logger.info("Starting sales ETL pipeline.")

    try:
        validate_file_exists(RAW_CSV_PATH)
        raw_df = extract_sales_data(RAW_CSV_PATH)
        validate_required_columns(raw_df, REQUIRED_COLUMNS)

        clean_df = transform_sales_data(raw_df, critical_columns=CRITICAL_COLUMNS)
        load_sales_data(
            clean_df,
            csv_output_path=PROCESSED_CSV_PATH,
            sqlite_db_path=SQLITE_DB_PATH,
            sqlite_table_name=SQLITE_TABLE_NAME,
        )

        logger.info("Pipeline completed successfully.")
        logger.info("Rows processed: input=%s, output=%s", len(raw_df), len(clean_df))
        logger.info("CSV output saved to: %s", PROCESSED_CSV_PATH)
        logger.info("SQLite output saved to: %s (table: %s)", SQLITE_DB_PATH, SQLITE_TABLE_NAME)
    except Exception:
        logger.exception("Pipeline failed.")
        raise


if __name__ == "__main__":
    main()
