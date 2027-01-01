"""Read-only access to the warehouse published by the batch pipeline."""
import os
from pathlib import Path

import duckdb
from fastapi import HTTPException

DEFAULT_WAREHOUSE = Path(__file__).resolve().parents[2] / "warehouse" / "ecommerce.duckdb"


def query(sql: str, params: list | None = None) -> list[dict]:
    path = Path(os.getenv("WAREHOUSE_PATH", str(DEFAULT_WAREHOUSE)))
    try:
        with duckdb.connect(str(path), read_only=True) as connection:
            result = connection.execute(sql, params or [])
            columns = [column[0] for column in result.description]
            return [dict(zip(columns, row)) for row in result.fetchall()]
    except (duckdb.IOException, duckdb.CatalogException) as error:
        raise HTTPException(503, "Warehouse unavailable. Build it before using the API.") from error
