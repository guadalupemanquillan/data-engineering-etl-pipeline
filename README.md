# Data Engineering ETL Project

Professional starter project for a sales ETL pipeline using Python and pandas.

## Project structure

```
data-engineer-project/
├── src/
│   ├── etl/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   └── load.py
│   ├── utils/
│   │   ├── logger.py
│   │   ├── file_handler.py
│   │   └── validators.py
│   └── config/
│       └── settings.py
├── data/
│   ├── raw/
│   │   └── sales_data.csv
│   └── processed/
│       ├── clean_sales_data.csv
│       └── sales.db
├── logs/
├── tests/
├── main.py
├── .env
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Pipeline behavior

1. Extract data from `data/raw/sales_data.csv`
2. Validate required columns
3. Remove duplicates
4. Handle missing values in critical fields
5. Convert numeric fields safely
6. Create `total_amount = quantity * price`
7. Standardize text fields
8. Convert `order_date` to datetime
9. Save cleaned data to `data/processed/clean_sales_data.csv`
10. Save cleaned data to SQLite at `data/processed/sales.db` in table `clean_sales`
11. Log process to console and `logs/pipeline.log`

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
RAW_CSV_PATH=data/raw/sales_data.csv
PROCESSED_CSV_PATH=data/processed/clean_sales_data.csv
SQLITE_DB_PATH=data/processed/sales.db
SQLITE_TABLE_NAME=clean_sales
LOG_FILE_PATH=logs/pipeline.log
```

If any variable is missing, the pipeline uses sensible defaults.

## Run

```bash
python main.py
```

## Run with Docker

Build and run the ETL pipeline container:

```bash
docker compose up --build
```

The container reads configuration from `.env` and runs `python main.py`.

Expected outputs after execution:

- `data/processed/clean_sales_data.csv`
- `data/processed/sales.db`
- `logs/pipeline.log`
