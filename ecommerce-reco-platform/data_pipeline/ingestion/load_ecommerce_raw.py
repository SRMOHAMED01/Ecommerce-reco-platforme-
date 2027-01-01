"""Load the five Olist files into DuckDB's raw schema."""
from pathlib import Path

import duckdb

FILES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
}


def load_raw(raw_dir: Path, warehouse: Path) -> None:
    missing = [filename for filename in FILES.values() if not (raw_dir / filename).is_file()]
    if missing:
        raise FileNotFoundError(f"Missing Olist CSVs in {raw_dir}: {', '.join(missing)}")

    with duckdb.connect(str(warehouse)) as connection:
        connection.begin()
        connection.execute("CREATE SCHEMA IF NOT EXISTS raw")
        for table, filename in FILES.items():
            connection.execute(
                f"CREATE OR REPLACE TABLE raw.{table} AS "
                "SELECT * FROM read_csv(?, all_varchar = true)",
                [str(raw_dir / filename)],
            )
        connection.commit()
